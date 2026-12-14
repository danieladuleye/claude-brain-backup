STUDIED 2026-12-14
# Adobe Animate 2020 Part 1: Sky, Ocean, Shape Tweens & Bobbing Boat — `55:29, 60.00 fps, TipTut`

## What the frames show
- **01:50.9–11:05.7:** Creates a `2560x1440 @ 24 fps` vector stage, imports the landscape sketch onto a locked bottom layer, builds a floating palette folder in Swatches, and switches from Classic Brush (`B`) to **`Fluid Brush` (`Shift+B`)** for tapered organic curves.
- **12:56.6–29:35.2:** Paints the concentric sunset Sun + sky arches (`#A` -> `#E`), converting each color ring into its own **`Graphic Symbol` (`F8`)** containing a 4-frame `2s` boiling edge loop plus an underlying `Sky Base` rectangle (`2560x1440` at `x0, y0`) for seamless canvas fill; drops the sketch symbol on top at low Alpha (`Color Effects -> Alpha`).
- **31:26.1–40:40.9:** Adds the Ocean layer: paints shimmering top wave edge frames (`4` looped keys duplicated across timeline with `Alt+drag`), tests a **smooth `Shape Tween` wave ripple (`35:08`)**, then converts it to keyframes (`Convert to Keyframes`) and deletes every odd key (`Shift+F6 -> Remove Shape Tween`, `36:59`) so the ripple deliberately steps on `2s` to match the hand-drawn sky! Crucially catches an export pitfall (`39:52`): unchecking **`Include Hidden Layers` in Publish Settings** prevents hidden outline guide layers from showing up in `SWF`/final renders.
- **42:31.8–53:37.5:** Builds a **Sailboat Symbol** on separated layers (`Boat Base` + `Mast` shaded cleanly via **`Paint Selection`** mode + `Sails`), animates a gentle up/down rocking loop (`f6` + `Q` transform easing), hides the submerged hull with an animated wavy **`Mask`** layer above `Boat Base`, and drifts the boat slowly across the horizon using a main-timeline **`Classic Tween`** (`53:37.5`).

## Technique (my words)
1. **Bake `Shape Tweens` down to `2s`:** Let Animate interpolate tricky morphing water ripples between 2 shapes, then `Convert to Keyframes -> clear odd keys -> Remove Tween` to instantly inherit gritty `12 fps` hand-drawn texture without redrawing 24 frames.
2. **Mask-cut waterlines instead of redrawing submerged hulls:** Keep the full boat intact on `Boat Base` so rocking rotation stays natural, and let an animated shape `Mask` trim the bottom edge dynamically against the waves.
3. **`Paint Selection` for razor-sharp cel shading:** Select the boat fill first, switch `Fluid Brush` to `Paint Selection`, and paint darker interior hull shadows right up to the edges with zero spillover.

## What I take / fix
- Always uncheck `Include Hidden Layers` in Publish Settings before relying on hidden guide/sketch layers inside Symbols.
- When drawing overlapping symbols on one layer, use `Ctrl+Down Arrow` (Animate's Send Backward, *not* After Effects' `Ctrl+[`) or isolate each tweened symbol on its own layer.
