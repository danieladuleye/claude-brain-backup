STUDIED 2026-12-14
# Complete Adobe Animate 2020 Landscape & Bird Scene (+ AE Finish) — `173:21, 60.00 fps, TipTut`

## What the frames show
- **00:00–05:46.7:** Opens with the finished colorful sunset river/cabin/trees/bird loop (`2560x1440, 24 fps` project inside `Adobe Animate 2020`), imports the line sketch onto a locked bottom layer, and builds a custom palette in Swatches.
- **11:33.4–52:00.3:** Uses the new `Fluid Brush` (`Shift+B`, custom mapped to `B`, with `H` rotate + `Spacebar` pan) to animate boiling concentric sun/sky Graphic symbols (`f8`, looping 4 frames on `2s`), builds the ocean ripple layer (`Shape Tween` converted & cleared on every 2nd frame for tactile chop, `unchecking Include Hidden Layers` in Publish Settings so guide layers don't render), and animates a bobbing sailboat inside its own Symbol with an animated wavy bottom `Mask` plus a `Classic Tween` drift.
- **57:47–109:47.3:** Drops the sketch symbol to top with reduced `Color Effects -> Alpha`, builds static/animated hills, drifting clouds, cabin (`Paint Selection` + `Paint Behind` brush modes), river glints, and swaying foreground trees (`Bone Tool` / subtle motion).
- **121:20.7–161:47.6:** Animates the hero bird landing on a branch, squashing (`the faster the movement, the bigger the squash and stretch`, shifting weight forward into the belly with rooted feet, `151:58–153:07`), snapping head around with beak overshoot (`140:22–141:19`), and flapping away while keeping an isolated `bird reference` color/scale guide inside the symbol (`145:16`).
- **167:34.3–173:13:** Exports `SWF` into **After Effects** so layers arrive separated cleanly; applies **`Posterize Time (12)`** on an adjustment layer (`166:29`) so tweened trees match the `12 fps` hand-drawn bird on `2s`, adds per-layer **`Roughen Edges`** (`12` sky, `8` ocean, `4` boat/trees/bird, scaled to `101%` to hide rough canvas-edge gaps), and finishes with `10%` monochrome noise.

## Technique (my words)
1. **Graphic Symbols as looping pre-comps:** Isolate self-contained cycles (sun boil, ocean waves, bobbing boat, landing bird) inside `Graphic` symbols (`previewable with Enter`, unlike `Movie Clip`), keeping the main scene timeline uncluttered.
2. **Fluid Brush modes (`Paint Selection` & `Paint Behind`) + locked `Outline` guides:** Lock reference/guide layers in `Outline` mode and switch `Fluid Brush` to `Paint Selection` for crisp interior shading or `Paint Behind` to layer legs/beaks cleanly under the torso in one frame.
3. **Unify `24 fps` tweens + `12 fps` hand-drawn via After Effects `Posterize Time`:** Don't force frame-by-frame stepped keys onto every camera/tree tween inside Animate—export `SWF` layers to AE and drop a `12 fps` `Posterize Time` adjustment layer over the whole comp, plus light `Roughen Edges` (`4–12`) to break vector perfection.

## What I take / fix
- Turn OFF `Include Hidden Layers` in Adobe Animate Publish Settings immediately on new files—hidden guide layers still export in `SWF`/video by default.
- Turn OFF `Create Object` mode when hand-drawing mergeable fills, and bump AE layer scale to `101%` whenever `Roughen Edges` nibbles the viewport edge.
