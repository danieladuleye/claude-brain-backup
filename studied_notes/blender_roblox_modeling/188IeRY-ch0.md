STUDIED 2026-12-14
# Geometry Nodes for Beginners (`Ryan King Art`): `Shift+Alt` vs `Ctrl+Shift` previews, curve lights, `Poisson Disk` grass, and fences
1:30:05 (5405.1s) long, 60 fps. Comprehensive beginner Geometry Nodes tutorial teaching node inspection shortcuts and building three complete procedural assets (curve fairy lights, Poisson grass scatter, procedural fence).

## What the frames show
- **0:04–0:38 (Core GeoNodes & preview hotkeys):** builds procedural cubes/cylinders/grids (`0:04:32–0:33:34`), contrasting **`Shift+Alt+Click`** (previews Geometry green sockets) vs **`Ctrl+Shift+Click`** (previews Texture/Field data sockets, `0:26:51–0:28%`).
- **0:44–0:58 (Procedural Christmas/Fairy Lights on a Curve):** extrudes a Curve (`E`), uses `Curve to Mesh` + `Resample Curve` + `Align Rotation to Vector` + `Instance on Points` (`0:44:46–0:51:29`) with random color `ColorRamp` lights (`0:53:43–0:58:12`), organized inside `F` Frames (`Lights on Curve`).
- **1:00–1:09 (Grass field via `Poisson Disk`):** scatters grass clumps onto a plane (`1:00:26–1:02:41`) using `Distribute Points on Faces (Poisson Disk)` (`Density Max` + `Distance Min` spacing, `1:07:09–1:09:24`).
- **1:13–1:25 (Procedural Wooden Fence):** instances beveled pickets along a curve/line with random Z-height and subtle random tilt (`1:13:52–1:25:04`).

## Technique (my words)
1. **Use `Shift+Alt+Click` on geometry nodes and `Ctrl+Shift+Click` on field/texture nodes (Node Wrangler) to debug node chains without rewiring `Group Output`.**
2. **Drive interactive environment props (fairy lights, fences, ropes) from editable Bézier Curves:** keeps level dressing flexible while Geometry Nodes recalculates bulbs, spacing, and rails live.
3. **Group reusable node sections into labeled Frames (`F`) and tune `Poisson Disk` `Distance Min` to prevent prop intersections.**

## What I take / fix
- **`Shift+Alt` vs `Ctrl+Shift` Geometry Nodes viewer shortcuts** are massive time-savers inside `blender-geometry-nodes`.
- Keep curve-driven Geometry Nodes setups (`lights`, `fences`, `ropes`) ready to bake/realize instances before exporting FBX/GLB to Roblox.
