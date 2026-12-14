STUDIED 2026-12-14
# Roblox VFX flipbook guide: `2x2`/`4x4`/`8x8` playback modes, `LightEmission`, and grid fixes
5:55 (354.5s) long, 60 fps. Practical guide to Roblox `ParticleEmitter` flipbook sprite sheets — how layouts/modes work, how to upload them, and how to fix the 4 most common rendering bugs.

## What the frames show
- **0:00–2:10 (Flipbook basics & showcase):** shows VFX showcase pads (`0:00.0–1:57.0`), explaining left-to-right grid progression over particle `Lifetime` across `2x2`, `4x4`, and `8x8` sheets, and `FlipbookMode` options (`Loop`, `OneShot`, `PingPong`, `Random`) plus `FlipbookStartRandom`.
- **2:24–4:12 (Sourcing & uploading):** links community flipbook packs/tutorials (`2:33.0–3:13.5`) and walks through uploading a PNG/JPEG sprite sheet via `ParticleEmitter.Texture -> Add Image` (`3:36.0–3:49.5`), setting `FlipbookLayout = Grid4x4`, `OneShot`, and shortening `Lifetime` (`3:58.5–4:12.0`).
- **4:25–5:37 (Fixing 4 common flipbook bugs):** compares broken pads side-by-side (`4:25.5–5:37.5`):
  1. Cropped quarter-frame -> mismatch between sheet grid (`2x2`) and `FlipbookLayout` (`8x8`).
  2. Misaligned slices -> wrong `4x4` layout selection.
  3. Solid black square background -> set **`LightEmission = 1`** (`4:48.0–5:01.5`, additive blending drops pure black).
  4. Diagonal triangle/overlapping artifacts (`5:24.0–5:37.5`) -> non-uniform grid or non-1:1 aspect ratio sheet breaking cell slicing.

## Technique (my words)
1. **Set `LightEmission = 1` when an additive flipbook renders with a black square box:** forces additive blending in Roblox so black pixels turn transparent (or author real alpha PNGs when dark/smoke particles need `LightEmission = 0`).
2. **Verify square `1:1` sheet proportions and exact cell alignment (`2x2`/`4x4`/`8x8`) before upload:** uneven cell spacing or non-square dimensions cause diagonal UV clipping triangles across particles.
3. **Pair `OneShot` with short `Lifetime` for slash/impact bursts; use `Loop` + `FlipbookStartRandom` for continuous fire/smoke.**

## What I take / fix
- Quick 4-point diagnostic checklist whenever a Roblox flipbook looks broken (`FlipbookLayout` mismatch, `LightEmission = 1` for black BG, non-1:1/unaligned grid, wrong `OneShot` lifetime).
- Keep flipbook master PNGs strictly square (`1024x1024` for `4x4`, zero padding) so Roblox never introduces UV triangle artifacts.
