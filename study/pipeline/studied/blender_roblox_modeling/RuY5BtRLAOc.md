STUDIED 2026-12-14
# Game-ready realistic tree in Blender (`Grant Abbitt`): `Skin` skeleton, `Voxel Remesh`, `Multires` bark bake, and alpha leaf cards
40:58 (2458.2s) long, 30 fps. Full hero-prop environment pipeline turning a single vertex into a baked low-poly trunk with `freepbr.com` sculpted bark and instanced foliage leaf cards.

## What the frames show
- **0:00–0:04 (`Skin` modifier branch skeleton):** merges default Cube to `1 vertex` (`M -> At Center`), extrudes oak trunk/forks (`E`), adds `Skin` modifier (`Ctrl+A` scales per-vertex trunk/twig thickness in X-Ray mode, fixing interior overlaps by nudging/scaling), plus `Subdivision Surface (1)` (`0:02.2`), applying top-down (`Skin` then `Subsurf`).
- **0:06–0:17 (`Voxel Remesh` + `Snake Hook` roots + `Multires` bark brushes):** remeshes (`0.05–0.06` voxel size, `Ctrl+R`, `0:06.7`), pulls out ground roots with **`Snake Hook`** (`Ctrl+R` re-remeshing whenever faces stretch, `0:08.9`), builds/retopos low-poly base (`0:11.1`), adds `Multires` (`Linear`), and stamps `freepbr.com` `bark1`/`mature_oak` heightmaps using `Anchor` stroke (`0:13.4–0:15.6`).
- **0:20–0:40 (`Bake from Multires` + Box-projected albedo + Alpha leaf cards):** marks branch seams + unwraps (`0:20.1–0:22.3`), bakes Normals (`2048`, `Non-Color`, `0:24.6`) and Displacement/AO (`0:29.1–0:33.5`), blends `Box`-projected PBR bark (`0:31.3`), and layers low-poly alpha-textured leaf twig cards over canopy (`0:35.8–0:40.2`).

## Technique (my words)
1. **`1-vertex E extrude -> Skin modifier (Ctrl+A radius) -> Subsurf (1) -> Voxel Remesh`:** builds organic branching tree skeletons cleanly in ~2 minutes without fighting lofted cylinders or broken forks.
2. **Use `Snake Hook` + periodic `Ctrl+R` Voxel Remesh for flared tree roots:** pulls natural gripping root tendrils cleanly and keeps quad density even.
3. **Combine `Multires` normal/displacement baking on the trunk with lightweight alpha-card leaf clusters:** preserves crisp bark close-ups while keeping foliage triangle counts tiny for real-time engines.

## What I take / fix
- **Skin + `Ctrl+A` radius + Voxel Remesh** is also great for stylized Roblox horns, claws, tentacles, and branching coral/trees.
- Remember **alpha leaf cards require single-sided clean UVs and `AlphaClip` / transparency sorting checks** in Roblox Studio (`SurfaceAppearance` `Transparency` / `DoubleSided` trade-off).
