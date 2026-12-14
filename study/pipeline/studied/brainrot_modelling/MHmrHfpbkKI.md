STUDIED 2026-12-14
# Brainrot blocky models in Blender: `Subdivision Surface` + `Remesh (Block)` voxel shortcut
2:43 (163s) long, 60 fps. Rapid Blender workflow for turning any 2D Italian Brainrot character reference into a chunky pixel/block-stylized 3D Roblox model using `Remesh -> Block`.

## What the frames show
- **0:00–0:54 (Reference prep):** grabs a reference image (`0:54.5`, coffee cup character with dual swords) and drops it into orthographic Blender view via `Shift+A -> Image -> Reference`.
- **1:21–1:49 (Silhouette -> `Remesh -> Block`):** spawns a `Cube`, adds `Subdivision Surface (Level 3)`, adjusts vertices in `Vertex Select` + loop cuts to match the cup silhouette (`1:21.8`), and then switches back to Object Mode to add **`Remesh` modifier (`Block` mode)** (`1:49.0`) to automatically quantize the smooth cup into crisp stepped voxel blocks.
- **1:49–2:16 (Cube-stacked limbs & subdivided pixel eyes):** builds legs, arms, shoes, and swords by stacking/scaling simple cubes (beveling + block-remeshing sword hilts), and creates crisp pixelated eyes by subdividing a `Plane` multiple times (`2:16.3`), selecting eye-shape faces, extruding (`E`), and separating (`P`) to color independently.

## Technique (my words)
1. **Shape smooth silhouette first (`Subsurf` + simple vertex pulls), then hit it with `Remesh -> Block`:** way faster than hand-placing 200 tiny voxel cubes for curved silhouettes like coffee cups, bananas, or rounded brainrot heads.
2. **Keep limbs/accessories as stacked cubes with optional `Remesh (Block)` on curved hilts:** matches the chunky *Steal a Brainrot* voxel silhouette without manual grid snapping.

## What I take / fix
- **`Subsurf -> shape -> Remesh (Block)`** is a great 30-second generator for voxel/Minecraft-adjacent Brainrot silhouettes; apply and decimate/dissolve interior coplanar faces before exporting to Roblox so triangle counts stay sane!
