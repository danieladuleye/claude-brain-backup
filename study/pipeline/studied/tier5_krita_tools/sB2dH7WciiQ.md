STUDIED 2026-12-14
# Blender Grease Pencil 2D Bird Flight Loop — `27:39, 29.97 fps, Jonathan Lam / Envato Tuts+`

## What the frames show
- **02:45–07:22:** Starts a Blender `2D Animation` scene from `4` bird-flight reference sketches (`Object Mode -> Shift+A -> Image -> Reference`, placed at **`Y = 2m`** so the reference plane never clips Grease Pencil strokes, **`Opacity = 0.5`**). Tunes `Pen / Ink Pen` stroke smoothing (`Smooth = 2, Iterations = 3, Subdivision = 3`).
- **08:17–11:58:** Creates `Blue #00D0F8`, `Yellow #F9D024`, and `Black` GP materials (`Ctrl+Space` fullscreen, `T` hide sidebar), draws `Head / Body / Fills` layers, then spawns a **second GP object (`Wings and Tail`)** using materials with **BOTH `Stroke` AND `Fill` enabled** (`11:58`) so feathers draw as solid filled silhouettes in a single stroke pass. Pushes `Wing Back` and `Tail` back **`+0.01m` along `Y`** (`12:54`) for crisp depth sorting.
- **13:49–19:21:** Swaps references `02/03/04` every 4 frames (`1, 5, 9, 13 -> Ctrl+C/V loop to 17`), then animates the `Head and Body` GP object in `Object Mode` via `Action Editor`—fixes smooth interpolation drifting ahead of stepped wings by **pasting duplicate held keyframes 1 frame before each flap beat** (holds on `4s` matching wing timing!).
- **20:16–26:43:** Adds halfway `2`-frame wing inbetweens to smooth the loop from `4s` down to `2s`.

## Technique (my words)
1. **Separate moving parts into distinct GP objects + tiny Y offsets:** Keep static/bobbing torso in one GP object (`Object Mode` transform bob) and flapping appendages in another, offsetting back layers by `+0.01m` on `Y` to eliminate z-fighting/layer-order bugs.
2. **One-pass Stroke+Fill silhouette drawing:** Enabling both `Stroke` and `Fill` on wing/tail materials draws clean flat shapes immediately without post-fill bucket cleanup.
3. **Sync Object Mode bobbing to stepped 2D drawings:** If the body slides smoothly on linear/Bezier curves while wings step on `4s`, double-key each hold (`frame N` and `N+3`) or switch interpolation to Constant so body weight pops on the exact flap frame.

## What I take / fix
- Always offset 2D reference images behind the GP canvas (`Y = 2m`) in Blender—leaving them at `Y = 0` causes stroke clipping and flickering during `Draw Mode`.
- Use `Action Editor` duplicate-hold keys whenever mixing Object-transform motion with stepped Grease Pencil frame swaps.
