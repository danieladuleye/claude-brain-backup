STUDIED 2026-12-14
# Stylized Wooden Shield in Blender (`Ryan King Art`): `Ucupaint` PBR layers, `Paint Mask`, `Bleed`, and `UVMap_Bake`
1:29:42 (5381.6s) long, 60 fps. Complete low-poly weapon/prop pipeline (`Ryan King Art`) modeling a Viking wooden shield + leather straps + iron boss, painting multi-channel stylized PBR in `Ucupaint`, and baking to a non-overlapping export UV map.

## What the frames show
- **0:00–0:27 (Shield + rear handle & leather strap):** models planked round shield, iron rim, domed central boss, and rear handle/strap (`Proportional Editing` `O` conforming strap to dome, `0:22:43–0:27:16`).
- **0:36–1:16 (`Ucupaint` `Color/Metal/Rough/Normal` + `Paint Mask`):** initializes `Quick Ucupaint Node Setup`, bumps brush **`Bleed = 6–8`** (`0:40:54`, warning default `2` leaves UV seam lines), activates **`Paint Mask`** from Edit Mode face selections (`L` wood vs metal rim) so brushstrokes stay cleanly masked (`0:50:00–0:54:32`), paints leather bump stitches smoothed with `Smear` (`0:53:43`), and adds **`4K` `32-bit Float`** metal edge scratches (`1:08:10–1:16:07`).
- **1:18–1:29 (`UVMap_Bake` for overlapping-to-unique baking):** deletes `Weighted Normal` before baking (`1:18:21`), creates a **second UV Map (`UVMap_Bake`)** with non-overlapping islands (`1:22:50`), and bakes combined front/back AO + wood/metal shading down (`1:25:04–1:29:33`).

## Technique (my words)
1. **Increase Texture Paint `Bleed` from `2` to `6–8` pixels and use Edit Mode `L` -> `Paint Mask`:** eliminates thin dark UV seam cracks and keeps wood grain/rust paint from spilling across metal bevel boundaries.
2. **Keep overlapping mirrored UVs while painting, then bake onto a second clean `UVMap_Bake` before export:** gives shared symmetry while authoring without causing double-darkened front/back AO collisions when baking.

## What I take / fix
- **Dual-UV workflow (`UVMap` overlapped for painting -> `UVMap_Bake` unique non-overlapping for final engine texture)** + **`Ucupaint` `Bleed=6–8` + `Paint Mask`** is essential for clean Roblox `SurfaceAppearance` weapon/shield exports.
- Remember to remove temporary display modifiers (`Weighted Normal` if baking raw tangents) or match tangent space cleanly when baking for engines.
