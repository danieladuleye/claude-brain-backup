---
name: voxel-world
description: "Roblox Minecraft-style voxel world — full recipe: chunk streaming, noise terrain, exposure culling, gotchas"
metadata: 
  node_type: memory
  type: project
  originSessionId: 81300b28-3e16-4ce5-9ada-396f44e723b8
---

Built 2026-07-07 in a new place ("Place1"): Minecraft-style infinite voxel world. One server Script: `ServerScriptService.VoxelWorldGenerator`. Verified by playtest + teleport test.

**How it was made (recipe):**

1. **Grid & chunks**: blocks are 3-stud cubes on an integer grid (world pos = blockCoord × 3). Chunks = 16×16 columns, one `Model` per chunk named `Chunk_cx_cz` in `workspace.VoxelWorld` folder. Player's chunk = `floor(pos / (BLOCK*CHUNK))`.
2. **Heightmap, not 3D grid**: height per column from layered `math.noise` — continent (freq /160, amp 30) + hills (/45, amp 12) + detail (/14, amp 3), base 20; mountains by amplifying `max(0, continent-0.12)^2 * 260`. `math.noise` is deterministic → no chunk seams, chunks regenerate identically. Add non-integer offsets to the 3rd noise arg (seed channel) since noise returns 0 at integer lattice points.
3. **Exposure culling (the perf key)**: per column only create Parts from `min(h, minNeighborHeight+1)` up to `h` — buried blocks never exist. ~400 parts/chunk instead of thousands; ~32k parts total at render distance 4 (81 chunks), runs fine.
4. **Blocks**: pre-built template Parts (Anchored, Smooth surfaces), `:Clone()` per block. Materials: Grass/Ground/Slate/Sand/Snow/Wood/LeafyGrass + Glass water. Biome by surface height: ≤sea+1 sand, ≥46 stone, ≥58 snow, else grass; dirt 3 deep under grass.
5. **Water**: one stretched Part per submerged column (h+1..SEA_LEVEL=16), transparency 0.45, CanCollide false, CastShadow false. Decorative — no swimming (would need Terrain water).
6. **Trees**: per-chunk `Random.new(SEED*49632 + cx*3163 + cz*6047)` → deterministic regen; 1-in-60 grass columns; trunk 4–6 wood + 3×3×2 leaf shell + plus-shaped cap. Skip within 3 blocks of origin (SPAWN_CLEARING) — first test spawned the player inside a canopy.
7. **Streaming loop**: `task.spawn` while-true every 0.3s — compute wanted set (Chebyshev radius RENDER_DISTANCE=4 around each player), destroy chunks outside radius+1, build ≤3 nearest missing per cycle with `task.wait()` between. Build chunk (0,0) synchronously at script start before anything else so joiners have ground.
8. **Spawn**: Baseplate deleted, `StreamingEnabled=true` (edit-time), SpawnLocation invisible at y=200; on CharacterAdded pivot to `(0, (getHeight(0,0)+4)*BLOCK, 0)`.

Tunables at top of script: BLOCK, CHUNK, RENDER_DISTANCE, SEED, SEA_LEVEL, TREE_CHANCE, STONE/SNOW_HEIGHT.

Next steps discussed: block breaking/placing (raycast + RemoteEvent), caves, saving player edits.
