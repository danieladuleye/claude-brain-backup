STUDIED 2026-12-14

# Tahoma 2D 1.6 Animation Walkthrough: Flipbook Ref, Force Lines & Selective Area Coloring — `17:09, 24 fps, Tahoma 2D 1.6`

## What the frames show
- `00:34–04:34`: Sets up **Tahoma 2D 1.6** on a touch/Huion Canvas 24 Pro Gen 3 (`4K` preset): sets project path to cloud/external folder so updates don't wipe scenes (`00:34`), switches UI theme to `Neutral`, customizes Onion Skin (`red` before, `cerulean blue` after), enables touch gestures (2-finger tap undo, 3-finger redo), and tests new v1.6 **Brush Tips (`tall blurry`) + Tilt + Pressure Opacity**.
- `04:00–11:26`: Loads a live **backflip video** into the **`Flipbook`** docker (`Panels -> Flipbook -> Append Images`), strips UI chrome down to playback controls, draws a **single-line Force/Action pass** directly alongside the reference (`05:08–07:26`), then transforms that into a flipping Snowman on a `Raster Level`, using `Reframe -> 3s`, `Stop Marker`, and `Loop Frames` (`08:00–09:43`).
- `12:00–16:34`: Cleans up onto a **Smart Raster Level** (`square brush tip`, `Pressure OFF`, contrasting crisp `stretch` lines vs varied `squash` lines, `12:00`), paints with **`Paintbrush` (pressure ON, behind ink on the SAME layer!)** + `Fill Bucket` + live HSV swatch edits (`13:09–14:52`), erases stray fills cleanly via **`Eraser Mode -> Areas`** (leaving ink untouched!), unchecks draft layer Eye icon for render exclusion, fixes transparent black BG by dragging `Camera BG Alpha` to `255`, and renders GIF (`15:26–16:34`).

## Technique (my words)
1. **Load video reference straight into Tahoma's `Flipbook` docker and draw a 1-stroke Force Pass first:** Tracing simple directional compression/stretch lines next to scrubbing footage exposes the flip mechanics in seconds before drawing Snowman geometry.
2. **Same-layer `Smart Raster` Ink + `Paintbrush` Areas + `Eraser -> Areas`:** Keeps character cel cleanup and coloring inside a single level without flattening ink or risking ink accidental erasures.
3. **Use `Camera BG Alpha = 255` + explicit Render Eye toggle:** Prevents default transparent GIF exports from turning into black backgrounds or rendering rough layers.

## What I take / fix
- Contrast line variation purposefully during cleanup (`12:00`: crisp smooth line on stretched side vs heavy/textured contour on squashed compression side).
- Whenever moving between OpenToonz/Tahoma 2D installs, point Default Project Path out of program-specific folders (`OneDrive`/dedicated projects drive) right away.
