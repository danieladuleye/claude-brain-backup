STUDIED 2026-12-14
# Intro to Adobe Animate 2021 Part 1: Interface, Onion Skin & Bouncing Ball — `18:07, 60.00 fps, TipTut`

## What the frames show
- **01:48.7–02:24.9:** Opens the target cactus/character jump project and creates a `1080x1080 @ 24 fps` document using **ActionScript 3** (`explaining HTML5 Canvas disables animation filters and key settings`).
- **03:01.2–09:39.7:** Tours the stage (`Clip Content` toggle, `Rotation` tool), demonstrates the `Asset Warp Tool` (puppet pins deforming a shape), compares `Fluid Brush` vs Classic Brush and warns about **toggling `Object Drawing Mode` OFF (`06:38.5`)** so strokes remain mergeable rather than locked boxes. Imports the sketch into `Library`, converts it to a `Symbol` (`F8`) to lower `Color Effects -> Alpha`, and sets up `sketch / rough / clean` layers.
- **11:28.4–16:54.4:** Animates a bouncing-ball torso rough **on `2s`** (`F7` blank keys + Onion Skin red/green ghosts): lowest squash (`Q` transform) -> highest hang -> stretch inbetween -> easing keys near apex/contact. Catches himself animating the first half *upward* by mistake and fixes it instantly via **`Right-click frames -> Reverse Frames` (`09:39.7`)**, then `Alt+drags` frame 1 to the end and trims the duplicate hold inside the `Loop` bracket (`16:54.4`) for a seamless bounce.

## Technique (my words)
1. **Pick `ActionScript 3` for animated video projects:** Even when exporting video/MP4 rather than Flash, choosing ActionScript 3 unlocks Animate's full filter and Symbol color-effect feature set (`HTML5 Canvas` hides them).
2. **`Reverse Frames` saves directional oopsies + `Symbol Alpha` dims sketches:** Turn any static reference PNG into a Graphic Symbol so `Color Effects -> Alpha` fades it cleanly, and remember `Reverse Frames` flips a whole rising curve into a falling gravity arc in one click.
3. **Avoid accidental `Object Mode` clutter while sketching:** Keep `Object Drawing` off during rough linework so intersecting brush strokes merge naturally and erase/fill smoothly with Paint Bucket.

## What I take / fix
- Always trim the final loop-closing duplicate frame (`Alt+drag` frame 1 as alignment guide -> animate easing into it -> delete duplicate frame 1 at end) so bouncing cycles don't stutter with a 4-frame pause at the seam.
- Remember `,` and `.` step frame-by-frame cleanly when checking arcs and `2s` spacing.
