# D-rank iron and bone weapon foley proposals
Single baked cues: physical air recordings + material-specific recorded contacts; dry club and pipe contacts, with no wet layer. The first four versions use a picked string; the fifth reuses the wood bow. All underlying recordings are CC0. No external playback URLs or fresh recording permissions are needed.

- [LEGIT Audio, Fire Staff Sound Effects](https://opengameart.org/content/fire-staff-sound-effects), CC0. Takes 11, 15, 16, 18, 20, cropped air movement, filtered and repitched.
- [Kenney, RPG Audio](https://kenney.nl/assets/rpg-audio), CC0. `cloth1/2/3`, `drawKnife1/2`, `knifeSlice/2`, `bookPlace1/2/3`, `chop`, `metalLatch`, `metalPot1/2/3`; cropped, repitched, and filtered.
- [Breaking Rock by themightyglider](https://opengameart.org/content/breaking-rock), using [SoundCollectah's source recording](https://freesound.org/people/SoundCollectah/sounds/109360/), CC0. `rock_break.ogg`, cropped and filtered.
- [Moving Boulder by themightyglider](https://opengameart.org/content/moving-boulder), CC0. `boulder_drop.ogg`, derived from [IDLauncher](https://freesound.org/people/IDLauncher/sounds/513236/) / [magnuswaker](https://freesound.org/people/magnuswaker/sounds/522099/) recordings as documented by the pack. Cropped and filtered.
- [Meta Open Sound Nylon Guitar 1.0.0](https://github.com/facebookincubator/Meta-open-sound/releases/tag/meta-nylon-guitar-v1.0.0), CC0 1.0 Universal. Ogg archive `Vel02Pick_D3_01`, repitched and gated for the bowstring.

## Previews
Each slot has swing or bow release at +0.18 seconds, contact at +0.87 seconds. There is no narration. Iron: sword 0:00, spear 0:02, axe 0:04, pipe 0:06. Bone: sword 0:00, spear 0:02, knife 0:04, club 0:06, bow 0:08.

## Integration
`pcm24/` has identical PCM in raw s16le and WAV wrappers: mono signed PCM16 at 24,000 Hz. Use the raw data for existing recorded foley. Individual cues have limited peak and slight gaps are not required in game. Recommended .94 play gain on existing SE bus to start. Preserve player/companion contact timings and defeat cue; route projectile release and impact separately (no swing at attack prep). No underlying source-file download needed.

## Revision 2
Metal now uses longer, audible recorded metal-pot ring tails and additional
recorded knife-on-sheath transients. Bone adds staggered dry cracks and a
little short scrape to the lighter foley. Added Kenney `drawKnife3.ogg`,
`creak1.ogg`, and `creak2.ogg` from the same CC0 RPG Audio set.

## Revision 3
Uses the same licensed source recordings. Iron flex motion is designed by
time-varying playback of real metal and sheath recordings, followed by a
short release; these are not unedited recordings of bending a weapon.
Short staggered independent cuts, creaks, and cracks make the bone edge
catch. The club keeps double blunt contacts; the bow keeps a single
dominant point impact of shorter length. In-game each cue is one hit.

## Revision 4
Replaces the revision-3 iron time-warp tail with closely spaced metallic
attacks: recorded Kenney metal clicks/latches and different struck pots,
with a shorter natural ring. Bone retains the staggered dry catches
from revision 3, adding lower-edged recorded chopping and knife slices
to sword, spear, and knife, and a subtle single point layer on arrows.
Club sound unchanged. All assets drawn from the same documented CC0 bank.

## Revision 5
The iron impacts and pipe swing use no pot samples. For the game-style
blade ring, a recorded Kenney metal click excites a short, inharmonic
steel model, mixed over separate dull impacts. This is designed foley,
not a recording of swords clashing. The axe and pipe have stronger body
and a less bright ring. The bone spear and arrow use the same chopping
and slice sources as the sword; the club adds a lower blunt contact.
The bone bow preview uses the shipped wood bow's unchanged draw release
sequence, rendered offline from v687, with the new bone hit at contact.
For final integration, use the shared wood bow release path (same live
timing and gain) rather than adding a second sample or release; the
common bow draw path already applies. Bone sword and knife are unchanged.

## Revision 6
Bone effects and the four iron swings remain byte-identical to revision 5.
For sword, spear and axe, use only the wet cut portion of the bone sword
source edit with the short steel sustain shorn of its initial metal tick.
Axe has a longer and more present sustain over an extra low impact.
Iron pipe is strictly blunt recorded body plus metal sustain, with no wet
layer. Bow draw and release stay shared with wood bow at integration.

## Revision 7
Restores the actual 104 ms onward tail of the approved R5 bone-sword
contact on iron sword, spear and axe, and briefly lowers the steel sustain
under that final accent. The iron pipe, all bone assets and all swings are
byte-identical to R6. Source recordings and permissions are unchanged.
