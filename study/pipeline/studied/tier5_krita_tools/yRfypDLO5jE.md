STUDIED 2026-12-14
# Krita Animation Crash Course: Smears, Lineless Color & Export — `9:45, 24.00 fps, Krita`

## What the frames show
- **00:19–02:16:** Compares `1920x1080` YouTube vs `1080x1920` TikTok canvases; recommends opening **`Settings -> Dockers -> Animation + Timeline`** manually instead of switching full workspaces (and `Right-click toolbar -> File` if Undo/Redo disappear); sets up `100` frames at `25 fps` (`4s`) on a transparent paint layer above the BG.
- **02:16–05:31:** Animates a bouncing **Skull** (`squash -> stretch -> Keyframe/Breakdown/Inbetween` arc dots at `03:54`), demonstrates **Smear Frames** on an orbiting colored ball (`04:52.6`, noting the exact same smear technique punches up whipping head-turn faces), and compares **Lineless Coloring** directly over roughs vs traditional Line + Fill (`05:12–05:31`).
- **05:51–09:25:** Shows drag-and-drop BG placement (hide BG layer for transparent PNG export), audio import (`speaker` icon), **`File -> Import Animation Frames -> Add Images`** for PNG-converted rotoscope clips, exporting PNG Sequences into free editors (`DaVinci Resolve Free` / `HitFilm Express` -> `YouTube Deliver`, `07:28–08:27`), or direct MP4 via `ffmpeg` (`Render As -> ... -> Baseline` profile for broad playback compatibility, `09:25`).

## Technique (my words)
1. **Toggle Animation + Timeline dockers instead of resetting workspaces:** Keeps your preferred painting brushes, layers, and toolbars intact while adding full timeline controls.
2. **Use smear silhouettes for fast head turns too:** Orbiting-ball smear arcs work identically for snapping a character's face across 1–2 frames without muddy tweening.
3. **MP4 `Baseline` profile safeguard:** When rendering straight to MP4 via `ffmpeg` in Krita, switching encoding profile to `Baseline` prevents black/broken playback on mobile/social apps.

## What I take / fix
- Always keep `Render Animation` pointed at a clean PNG Sequence backup when testing long scenes so a video-codec hiccup never loses rendered frames.
- Test lineless paint-over directly atop rough key sketches on stylized effects/creatures to cut cleanup time in half.
