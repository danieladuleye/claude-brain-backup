STUDIED 2026-12-14
# Spanish Brainrot modeling Part 1 (`Casa Infonavit`): `Mirror + Clipping`, `Boolean` mouth, and `Cavity` view
22:07 (1327s) long, 60 fps. Part 1 of the Spanish Brainrot live tutorial series blocking out `Casa Infonavit`'s house body, Solidified roof, Boolean mouth cavity, extruded block tongue, pixel eyes, and 3-segment arms.

## What the frames show
- **0:00–7:16 (House body, roof & `Cavity` viewport setup):** builds house base with `Mirror + Clipping` (`0:27.3–1:49.0`), creates overhanging gabled roof from a mirrored bent `Plane` + `Solidify` modifier (`2:43.6–6:21.8`), and enables Viewport Shading **`Cavity`** (`6:21.8` overlay) so blocky voxel edges read clearly while modeling.
- **8:10–13:10 (`Boolean` carved mouth + `Ctrl+Click` extruded tongue):** sculpts a beveled smile cutter cube (`8:10.9–9:32.7`), cuts the mouth recess via **`Boolean (Difference)`** (`10:27.3–10:54.5`, switching solver to `Float/Fast` when `Exact` stalls), and extrudes a blocky curved tongue quickly using `Ctrl+Right-Click` (`Extrude to Cursor`, `11:49.0–12:43.6`).
- **13:10–21:49 (Pixel-stepped eyes, poly-budget check & limbs):** converts a wireframe `Plane` corner-merged to 1 vertex and traces stepped pixel eye silhouettes via `E -> X / Z` + `F` fill (`13:10.9–16:21.8`), warns that `Remesh (Blocks)` skyrockets triangles (`68 -> 1,000` on tongue, `31,000` on house — bad for games unless decimated/baked, `17:43.6`), and finishes mirrored 3-segment arms + 2-fingered block hands (`20:00.0–21:49.0`).

## Technique (my words)
1. **Enable Blender Viewport Shading -> `Cavity` when modeling blocky/stud characters:** sharpens edge readability without adding fake geometry or temporary bevels.
2. **Trace stepped pixel eyes/logos cleanly from 1 merged vertex using `E + X / Z` axis locks instead of heavy `Remesh (Blocks)`:** gives exact stepped-pixel silhouettes at ~1/30th the triangle count (`~68` tris vs `1,000+`).
3. **Never ship raw high-density `Remesh (Blocks)` meshes straight into a Roblox game without cleanup:** keep polygon budgets lean by modeling clean stepped boxes or baking/dissolving coplanar faces.

## What I take / fix
- **`Viewport Shading -> Cavity` + `Boolean` (`Float` fallback) + `E+X/Z` pixel-trace eyes** are immediately useful for clean low-poly Brainrot pets and props.
- Pairs directly with Part 2 (`Mufdu2Y4nQY.md`) for UV `Cube Projection` + `Ucupaint` stud baking.
