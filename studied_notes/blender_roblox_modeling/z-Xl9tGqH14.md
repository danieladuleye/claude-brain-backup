STUDIED 2026-12-14
# Blender 5.0 Donut (`Blender Guru`): `Shrinkwrap`/Snap icing drips, Ngon vs Fan cap, `Poisson Disk` sprinkles, and Light Radius
4:19:10 (15550.0s) long, 60 fps. Flagship Blender 5.0 fundamentals project covering modeling, proportional sculpting, PBR/procedural shading, Geometry Nodes scattering, and physical Cycles lighting.

## What the frames show
- **0:04–0:59 (Blender 5.0 UX, donut & coffee mug):** adjusts `Interface -> Resolution Scale` (`1.5–1.8` on 4K monitors), builds donut torus + mug (`Inset` bottom + curved handle `0:50.0`), explaining smooth vs hard edge loop density (`0:15%`).
- **1:08–1:53 (Drip icing & plate):** snaps bottom icing vertices onto the donut with Face-Project Snapping + **`Proportional Editing` (`O`)** (`1:08.1–1:26.3`), adds `Solidify` for icing thickness, and builds the ceramic plate (`1:35.4`, contrasting `Ngon` vs `Triangle Fan` center fills).
- **2:07–3:01 (PBR non-color maps & procedural displacement):** applies PBR maps (`Non-Color` roughness/normals `2:07.2`), builds procedural dough variation + micro-displacement (`2:34.5`), and paints/shades the ceramic mug (`2:43.6–3:01.8`).
- **3:10–4:14 (Geometry Nodes `Poisson Disk` sprinkles & Light Radius):** scatters modeled sprinkle variants via `Distribute Points on Faces` (`Poisson Disk` minimum distance so sprinkles never clip inside each other! `3:20.0–3:29.0`), driven by Weight Paint density (`3:29.0`), then balances Cycles **`Light Radius`** (tiny radius = crisp sprinkle shadows; large radius = soft form wrap) + Inverse Square falloff (`3:56.8–4:14.5`).

## Technique (my words)
1. **Always use `Poisson Disk` (with `Distance Min` > instance radius) instead of `Random` in Geometry Nodes `Distribute Points on Faces`:** eliminates overlapping floating props, rocks, trees, and sprinkles in one click.
2. **Control shadow crispness intentionally with Light `Radius` / Area size:** small tight lights carve crisp micro-detail shadows; big soft area lights wrap whole forms smoothly.
3. **Wait to evaluate procedural/PBR textures until `Non-Color` is set on every non-albedo map (Roughness, Normal, Bump, Displacement).**

## What I take / fix
- **Geometry Nodes `Poisson Disk` minimum spacing + Weight Paint mask** directly translates to our `blender-environment-kits` biome/prop scattering workflows.
- Remember **Blender 5.0 UI `Resolution Scale` (`1.5–1.8`)** on high-DPI displays and `Inverse Square Law` light-distance balance for studio product/icon renders.
