# Blender for game assets (2026-12-30)

## Pipeline (props/characters)
1. Blockout primitives at real scale (1 BU = 1 m; Roblox: 1 stud = 0.28 m, export scale 0.01 FBX or set unit scale). Check silhouette from game camera distance first.
2. Model: mid-poly (bevel + Weighted Normal, no bake) for stylized/Roblox; high-to-low (sculpt/subD -> retopo -> bake) for PBR realism.
3. Retopo: quads where it deforms; loops around eyes/mouth/joints (3 loops at elbows/knees); triangles fine on rigid props. Non-deforming props may skip retopo if budget allows.
4. UVs: mark seams on hard edges/hidden areas; uniform texel density (e.g. 512 px/m mobile, 1024 px/m PC hero); 4-8 px padding per 1k; straighten shells; overlap mirrored parts only if no unique detail.
5. Bake (Cycles): normal, AO, curvature, ID. Use cage or extrusion+max ray distance; split hard edges at UV seams; name high/low pairs `_high/_low`; triangulate low before bake to lock tangent basis.
6. Texture: Substance/Blender paint; Roblox SurfaceAppearance = ColorMap, NormalMap (OpenGL, Y+), MetalnessMap, RoughnessMap, max 1024².
7. Export: apply scale/rotation, origin at base/pivot, -Z forward/Y up as engine wants, FBX/glTF; run QA (normals, non-manifold, n-gons, duplicate verts).

## Numbers
- Roblox MeshPart max 20k tris (aim 500-5k props, 2-10k characters). Mobile prop 300-3k tris.
- Cylinder segments: 8 small, 12-16 medium, 24-32 hero closeups.
- LODs: ~50% per step (LOD0 100%, LOD1 50%, LOD2 25%).
- Rigging: 4 bone influences/vertex max for most engines; normalize weights; Roblox R15 uses 15 parts, skinned meshes allow bones.

## Rigging tips
- Rigify for humanoids; keep deform bones separate from control bones (DEF- prefix exported only).
- Bone roll consistent; pole targets for IK legs/arms; check weights with extreme poses (squat, arms up).

## Links
- https://studio.blender.org/training/game-asset-creation/ - free Blender Studio course, modeling to export (~5h).
- https://superhivemarket.com/products/game-asset-workflow-complete-blender-guide - Creative Shrimp full game asset course (paid).
- https://www.strayspark.studio/blog/blender-to-game-engine-pipeline-2026 - 2026 pipeline incl. AI mesh cleanup, LODs.
- https://www.meshy.ai/tutorials/3d-modeling-for-games - 9-step game modeling overview, baking cage tips.
- https://cgcookie.com/posts/beginner-s-overview-of-3d-game-asset-creation - beginner overview of game asset creation.
- https://www.csm.ai/academy/retopology-and-baking-textures - retopo + baking primer.
- https://docs.blender.org/manual/en/latest/ - official manual (Rigify, baking, modifiers).
- https://create.roblox.com/docs/art/modeling - Roblox mesh specs and export requirements.
