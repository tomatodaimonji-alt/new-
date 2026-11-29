# World Workshop Android release packing

`world-editor.html` is the actual single-file entry point fetched by the
existing Android updater. The updater rejects files above 12 MiB. This
packaging does not need a new APK, remote assets, a service worker, or eval.

Use Python 3 (no packages required):

```sh
python tools/pack_world_editor.py unpack world-editor.html world-editor-source.html
# Make game changes in the unpacked source. Increment the in-game version.
python tools/pack_world_editor.py pack world-editor-source.html world-editor.html
```

Commit the packed `world-editor.html`; do not put the unpacked working copy
in the update payload. The packer checks the full UTF-8 byte count and verifies
the canonical source using a SHA-256 round trip before emitting the output.

The HTML shell remains readable and boots the original game behind its normal
loading screen. The inline game script is losslessly DEFLATE-compressed, and
already-packed audio literals are stored once in a separate inline bank.
Nothing is re-encoded or fetched: the existing audio loader still receives
the identical sound data, including off the network. Unpacking restores the
entire original file, including comments, scripts, and every asset literal.

Before pushing a release, compare the byte count to 12,582,912 and test
`world-editor.html` itself on the app's origin, not only the unpacked source.
