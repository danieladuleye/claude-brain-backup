STUDIED 2026-12-14
# Complete Brainrot character pipeline (3,862 tris): `Remesh (Blocks)` -> `Decimate (Planar)` -> `Substance Painter`
2:36:31 (9390.9s) long, 60 fps. Full production pipeline in Blender 4.5 + Substance Painter turning a 2D nutcracker Brainrot reference into a game-ready Roblox asset (`3,600–3,862` tris, `<10k` budget, single `1024` base-color map).

## What the frames show
- **0:00–0:53 (Smooth base modeling over locked ref):** shows finished `3,862`-tri nutcracker beside an R6 rig (`0:00.0`), locks the reference image in Outliner (`Selectability`), checks scale (`0.165m`), enables `Viewport Shading -> Cavity`, and blocks smooth primitives (`0:21.8–0:53.3`).
- **0:59–1:25 (Orthogonal `Remesh -> Blocks` + `Decimate (Planar)`):** runs **`Remesh -> Blocks`** (`Subdivision 3–5`, keeping arms straight horizontal/vertical *before* remeshing so voxel grids stay aligned, then rotating limbs after applying, `1:04.3–1:20.2`), deletes occluded interior faces (`13.6k -> 10.8k`), applies **`Decimate -> Planar`** across the `90°` voxel steps (`10.8k -> 3,236` tris), and eliminates N-gons via **`Ctrl+T` (`Triangulate`) + `Alt+J` (`Tris to Quads`)** (`1:25.5`).
- **1:31–2:36 (Sharp-edge UVs & Substance Painter `Base Color` + `Overlay` studs):** joins into animatable chunks (`Head`, `Torso`, `Arms`, `Legs`) sharing 1 material, runs `Select -> Sharp Edges -> Mark Seam -> Unwrap (Conformal)` checking blue `Area` stretch + `Pack Islands` (`0.001–0.003` margin, `1:31.2`), exports FBX (`Scale = 0.01`), bakes AO (`1024`, `dilation = 2`), masks color zones (`Polygon Fill` + `Symmetry`, `1:42.1–1:53.1`), places a Photoshop alpha face decal (`Repeat: None`), adds a `Position` gradient (`2:20.0`), overlays a tileable **stud texture (`Overlay` blend)** (`2:25.2`), exports `Base Color` PNG (`1024x1024`), re-links in Blender Shading, and imports into Studio (`2:36.2`).

## Technique (my words)
1. **`Remesh (Blocks)` -> delete interior hidden faces -> `Decimate (Planar)` -> `Ctrl+T` + `Alt+J` = clean ~3.5k-tri voxel characters:** solves the biggest Brainrot trap (raw `Remesh (Blocks)` meshes explode past `13k–31k` tris; `Planar` collapses flat coplanar voxel grids while `Triangulate -> Tris to Quads` removes all engine-breaking N-gons).
2. **Always run `Remesh (Blocks)` while limbs are axis-aligned (`0°`/`90°`), then rotate into A-pose afterward:** angled limbs create jagged diagonal voxel stair-stepping.
3. **One shared material + `Select Sharp Edges -> Mark Seam` -> `Overlay` stud map in Substance:** packs the entire character onto a single `1024x1024` Base Color map (`FBX Scale = 0.01` for Roblox) instead of dozens of per-part draw calls.

## What I take / fix
- **Best Brainrot optimization pipeline in the whole library (`Subsurf/Blockout -> axis-aligned Remesh(Blocks) -> Planar Decimate -> Ctrl+T / Alt+J -> Sharp-Edge Unwrap -> single 1024 Base Color + Overlay studs`).**
- Keep `FBX Export Scale = 0.01` written in bold for Blender-to-Studio imports, and separate `Head`/`Torso`/`Arms`/`Legs` when rigging or animating, or weld/merge for static UGC (`<4,000` tris).
