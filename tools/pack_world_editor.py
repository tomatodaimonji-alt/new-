#!/usr/bin/env python3
"""Losslessly pack/unpack World Workshop updater HTML; standard library only."""
from pathlib import Path
import argparse, base64, hashlib, re, zlib

LIMIT=12*1024*1024
START="<script>\nwindow.pineStartup.start(async()=>{'use strict';\n"
HEADER='<script data-workshop-release="1"'
ASSET_TAG='<script id="workshop-release-assets" type="application/octet-stream">\n'
CORE_TAG='<script id="workshop-release-core" type="application/octet-stream">\n'
STOP='\n</script>\n'
END='\n</script><!-- workshop-release:end -->\n'
BIND="const __workshopReleaseAudio=(()=>{\n const node=document.getElementById('workshop-release-assets');\n const items=node.textContent.trim().split('\\n');node.remove();return items;\n})();\n"
ASSET=re.compile(r"""'(~[0-9A-Za-z!#$%&()*+\-;"=:?@^_`{|}~]{1000,})'""")
REF=re.compile(r"__workshopReleaseAudio\[(\d+)\]")

def pack(html):
    if ASSET_TAG in html or html.count(START)!=1 or REF.search(html):
        raise ValueError("Expected uncompressed canonical World Workshop HTML.")
    if not html.lstrip().lower().startswith('<!doctype html'):
        raise ValueError("Missing HTML doctype.")
    a=html.index(START)
    b=html.index('</script>',a)
    original=html[a+len('<script>\n'):b]
    assets=[]
    def take(m):
        assets.append(m[1])
        return f'__workshopReleaseAudio[{len(assets)-1}]'
    core=ASSET.sub(take,original)
    if not assets:
        raise ValueError("Missing offline audio data.")
    split="window.pineStartup.start(async()=>{'use strict';\n"
    core=core.replace(split,split+BIND,1)
    assert core.count(BIND)==1
    raw=core.encode()
    payload=base64.b64encode(zlib.compress(raw,9)).decode()
    inflater=re.search(r"(/\* pako 1\.0\.11 \(inflate only\).*?return module\.exports\.inflate;\}\)\(\);)", original, re.S)
    if inflater is None:
        raise ValueError("Bundled pako inflater not found.")
    if '</script' in inflater[0].lower():
        raise ValueError("Inflater contains invalid HTML text.")
    digest=hashlib.sha256(html.encode()).hexdigest()
    bootstrap="""(()=>{
 try{
  const packed=document.getElementById('workshop-release-core');
  const bytes=Uint8Array.from(atob(packed.textContent.trim()),c=>c.charCodeAt(0));
  packed.remove();
  const raw=poiInflateAudio(bytes);
  if(raw.length!==CORE_SIZE)throw new Error('Workshop release data size mismatch');
  const source=new TextDecoder('utf-8',{fatal:true}).decode(raw);
  const script=document.createElement('script');
  if(document.currentScript.nonce)script.nonce=document.currentScript.nonce;
  script.textContent=source+'\\n//# sourceURL=world-editor.js';
  document.currentScript.after(script);
  script.remove();
 }catch(error){window.pineStartup.fail(error);}
})();""".replace('CORE_SIZE',str(len(raw)))
    revision=re.search(r"editorVersion:'(v\d+)'",original)
    if revision is None:
        raise ValueError("Missing release version.")
    # Keep the version searchable in the HTML itself, independent of the game payload.
    tags=(f'<!-- workshop-release:start sha256={digest} editorVersion:\'{revision[1]}\' -->\n'
        +ASSET_TAG+'\n'.join(assets)+STOP
        +CORE_TAG+payload+STOP
        +HEADER+'>\n'+inflater[0]+'\n'+bootstrap+END)
    output=html[:a]+tags+html[b+len('</script>'):]
    if len(output.encode())>=LIMIT:
        raise ValueError(f"Packed release exceeds the Android updater cap: {len(output.encode())} bytes")
    if unpack(output)!=html:
        raise ValueError("Lossless packing round trip failed.")
    return output

def unpack(html):
    if html.count(ASSET_TAG)!=1 or html.count(CORE_TAG)!=1:
        raise ValueError("No recognized Workshop release bank.")
    start=re.search(r'<!-- workshop-release:start sha256=([a-f0-9]{64}) editorVersion:\'v\d+\' -->\n',html)
    if not start:
        raise ValueError("No pack checksum.")
    a=html.index(ASSET_TAG,start.end())+len(ASSET_TAG)
    c=html.index(CORE_TAG,a)+len(CORE_TAG)
    assets=html[a:html.index(STOP,a)].split('\n')
    code=zlib.decompress(base64.b64decode(html[c:html.index(STOP,c)],validate=True)).decode()
    if code.count(BIND)!=1:
        raise ValueError("Invalid packed source.")
    code=REF.sub(lambda m: "'"+assets[int(m[1])]+"'",code.replace(BIND,'',1))
    end=html.index(END,c)+len(END)
    output=html[:start.start()]+'<script>\n'+code+'</script>'+html[end:]
    if hashlib.sha256(output.encode()).hexdigest()!=start[1]:
        raise ValueError("Workshop release checksum mismatch.")
    return output

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('operation',choices=('pack','unpack'));p.add_argument('input',type=Path);p.add_argument('output',type=Path)
    o=p.parse_args()
    result=(pack if o.operation=='pack' else unpack)(o.input.read_bytes().decode())
    o.output.write_bytes(result.encode())
