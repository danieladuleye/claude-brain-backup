STUDIED 2026-12-14

# Krita 5.1 Frame-by-Frame & Motion Tween Tutorial — `25:38, 30 fps, Krita 5.1`

## What the frames show
- `00:51–03:25`: Sets up `Window -> Workspace -> Animation` (Timeline, Onion Skins, Animation Curves) and warns to animate on a **transparent paint layer**, not the solid white background layer, so onion skins show through. Shows customizing prev/next frame keys (`,` / `.`).
- `04:16–12:49`: Walks through pose-to-pose head turn (`red` extreme keys -> `blue` breakdown dipping head slightly + closed eyes in an **arc** instead of linear 50% slide, `05:58–07:41`), adding **anticipation** (`10:15` tilted back) + **overshoot** (`11:57` exaggerated past target) + **delayed hair settle** (`11:06`), softening pops with extra anticipation inbetweens, disabling `Drop Frames` when inspecting true timing, and converting `1s -> 2s` cleanly via **`Hold Frames -> Insert Multiple Hold Frames = 1`** (`12:49`).
- `13:40–22:13`: Demonstrates **Motion Tweening** for music-synced puppet parts (`14:31–22:13` separated Ink + Fill inside a `Ctrl+G` folder per part): imports `.wav` audio (`note`: Krita 5.1 audio scrubbing is broken, so drops temporary beat dots on a `"beats"` layer), attaches a **`Transform Mask`** (`layer` itself only curves opacity; `Transform Mask` unlocks `X/Y`, `Scale`, `Rotation`!), edits **`Animation Curves`** with Bezier easing handles (`19:39–21:21` isolating `Rotation Z` & viewing whole curve), and configures `FFmpeg.exe` -> `Render Animation -> MPEG-4` (`23:04–24:46`).

## Technique (my words)
1. **Use `Transform Mask` for motion tweens, never bare paint layers:** Bare layers in Krita only keyframe opacity; attaching a `Transform Mask` unlocks curve-editable translation, rotation, and scale (`Animation Curves`).
2. **Convert `1s` timing tests directly to `2s` with `Insert Multiple Hold Frames`:** Block keys/breakdowns adjacent first, then expand the whole selection uniformly by `1` hold frame.
3. **Never animate on the solid white background + color-code your dopesheet:** Always keep a transparent paint layer for onion skins, mark extremes Red and arc-dipping breakdowns Blue, and leave a separate `"beats"` visual tick layer whenever audio scrubbing is broken.

## What I take / fix
- Always put character head/limbs in `Ink + Fill` group folders and attach a `Transform Mask` before touching Krita's Animation Curves docker.
- Point Krita's `Render Animation` once to `ffmpeg.exe` (`MPEG-4` w/ `Include Audio` checked) and turn off `Drop Frames` whenever verifying whether a jitter is bad spacing or preview playback skip.
