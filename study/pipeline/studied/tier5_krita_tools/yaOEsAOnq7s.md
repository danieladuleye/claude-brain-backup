STUDIED 2026-12-14
# Blender Grease Pencil Stylized Frog Scene in 3 Minutes — `2:43, 30.00 fps, PolyPaint`

## What the frames show
- **00:10–01:10:** Builds a stylized frog-on-mossy-rock scene in Blender 4.x Grease Pencil: rough sketch -> `Sculpt Mode` clean line polish -> painted rock backdrop + flat frog colors via `Fill Tool`, then stacks **`Noise`** (organic line boil/wobble), **`Thickness`**, and **`Tint`** modifiers.
- **01:16–01:54:** Animates blinking eyes and throat breathing (`Auto Keyframe` + `Onion Skin`), then animates swaying background reeds in seconds using just **2 keyframes (`start/end`) + `Interpolate Sequence`** (explicitly notes interpolation only works when deforming the *same* strokes in `Edit/Sculpt Mode`, not freshly redrawn strokes).
- **02:04–02:26:** Finishes the look with a **Ghibli-style `Glow` + `Rim Light`** Grease Pencil visual effects stack, slight background `Blur`, and a slow 3D camera drift across the 2D planes.

## Technique (my words)
1. **Reserve `Interpolate Sequence` for Edit/Sculpt deformation:** Swaying grass, reeds, hair tips, and secondary cloth can be posed in 2 keys and auto-interpolated cleanly, provided every key modifies the original stroke geometry rather than redrawing new strokes.
2. **Handmade life from modifiers:** Even still or lightly animated Grease Pencil drawings get instant painterly warmth from subtle `Noise` + `Thickness` modifiers and `Sculpt Mode` corner smoothing.
3. **3D camera over layered 2D FX:** Combining GP `Glow` + `Rim Light` + background `Blur` with a gentle 3D camera parallax gives full studio-film polish from very few drawn frames.

## What I take / fix
- Never redraw strokes when intending to use Blender's `Interpolate Sequence`—duplicate frame and push points in `Edit/Sculpt Mode`.
- Layer subtle `Rim Light` + `Glow` GP Effects at the end of look-dev so backlighting hugs foreground silhouettes cleanly.
