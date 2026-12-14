STUDIED 2026-12-14
# CG Fast Track Part 3: Outliner collections, Geometry Nodes rock/lightning FX, layered lighting, and Mixamo render
1:49:56 (6595.8s) long, 30 fps. Environment, lighting, FX, and character integration finale (`CG Fast Track`) placing a modeled fantasy sword into a rocky cave scene and rendering a full animated shot.

## What the frames show
- **0:04–0:22 (Outliner & Parent-Child rig):** organizes the scene into 5 top-level collections (`Sword`, `Background`, `Volumetrics`, `FX`, `Rendering`, `0:13.5`) with un-nested reference collections, parents sub-parts cleanly under the sword root (`0:04.5`), and saves incrementally (`Save Incremental`) before render previews.
- **0:27–0:36 (Geometry Nodes rock scatter):** scatters environment boulders via `Distribute Points on Faces` + `Instance on Points` with randomized rotation/scale (`0:27.2`), keeping foreground triangular hero silhouette (`0:15%` framing step).
- **0:45–1:08 (Layered lighting, HDRI & Compositor):** layers scene lighting one pass at a time (`Flat -> Rim Light -> Cube Volumetrics rays -> Key Light -> HDRI Z-rotation -> Exterior light`, `0:45.4–0:55.9`), verifies viewport-eye vs render-camera parity (`0:55%`), and grades with Curves/Glare in `Compositing` (`1:08.1`).
- **1:21–1:45 (Geometry Nodes `Lazy Lightning` & Mixamo hero):** wires a `Curve to Mesh` lightning kit with animated `Distribute Seed` / `Flicker Speed` keyframes (`1:21.8–1:30.9`), brings in a Mixamo animation (`1:35.4–1:45.2`), and renders out an MP4 sequence (`1:49:42`).

## Technique (my words)
1. **Build scene lighting in isolated passes (Rim -> Volumetrics -> Key -> HDRI Fill -> Exterior) instead of dropping 5 lights at once:** lets you judge what every single light contributes to silhouette and depth.
2. **Enforce strict Outliner collections (`Hero`, `Background`, `Volumetrics`, `FX`, `Rendering`) and check Viewport Eye vs Render Camera toggles:** stops phantom hidden helper meshes from ruining final F12 renders.
3. **Hit `File -> Save Incremental` right before heavy Cycles/Volumetrics renders:** protects against GPU/compositor crashes mid-lookdev.

## What I take / fix
- **Pass-by-pass lighting + 5-collection Outliner template** works great for Blender showcase renders and Roblox game thumbnails/icons.
- **Geometry Nodes `Distribute Points -> Instance on Points`** with random Z-rotation/scale is the cleanest procedural scatter baseline for rocks, foliage, and environment dressing.
