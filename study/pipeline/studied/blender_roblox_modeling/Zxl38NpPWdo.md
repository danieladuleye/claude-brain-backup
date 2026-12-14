STUDIED 2026-12-14
# Baking High-Poly Sculpt -> Low-Poly Normal Map (`Ryan King Art`): `32-bit Float`, `Selected to Active`, and `Extrusion`
13:39 (818.6s) long, 60 fps. Clear step-by-step Blender guide transferring sculpted facial creases/pores from a dense high-poly head onto a retopologized low-poly mesh via Cycles Normal Map baking.

## What the frames show
- **0:00–0:06 (UV priority + origin alignment):** contrasts sculpted vs retopologized head (`0:00.0–0:04:28.6`), marks face/ear/back seams keeping the hero face UV island huge while shrinking occluded underside islands (`0:06:42.9`), and snaps both meshes to world origin via **`Alt+G`**.
- **0:08–0:11 (`4K` `32-bit Float` `Non-Color` + `Selected to Active` + `Extrusion`):** creates a `4096x4096` **`32-bit Float`** image switched to **`Non-Color`** (`08:57.3`), sets Cycles **`Render Samples = 1`** (`11:11.6`), ticks **`Selected to Active`** (selecting High Poly first, `Shift`-selecting Low Poly last so Low Poly is active), and bumps **`Extrusion`** (`0.01 -> 0.02`, `11:11.6`) to eliminate ray-miss spots where the high-poly pokes outside the low-poly shell.
- **0:11–0:13 (Save & wire `Normal Map`):** saves baked PNG before pulling meshes apart (`11:11.6`) and connects `Image -> Normal Map node -> Principled BSDF.Normal`.

## Technique (my words)
1. **Always check ray-miss black/yellow islands after your first normal bake and nudge `Extrusion` up just enough to clear them (`0.01 -> 0.02`):** too little misses peaks; too much causes self-intersection rays across ears/lips.
2. **Scale hero UV islands (face/front) large and shrink underside/hidden caps:** gives texture pixels to what players actually look at.
3. **Enable `32-bit Float` while baking (or export clean 16-bit/8-bit PNG after) + `Samples = 1` + `Non-Color`:** avoids smooth-gradient normal banding while keeping Cycles bakes near-instant.

## What I take / fix
- **High-first -> `Shift`-Low-active -> `Selected to Active` -> tune `Extrusion` (`0.01–0.03`) -> `Non-Color` `Normal Map` node** is our standard high-to-low normal bake checklist (add an explicit **Cage** mesh when fingers/ears sit tightly together).
- For Roblox `SurfaceAppearance`, bake at `2K`/`4K` and export down to `1024x1024` (Roblox's max runtime texture size).
