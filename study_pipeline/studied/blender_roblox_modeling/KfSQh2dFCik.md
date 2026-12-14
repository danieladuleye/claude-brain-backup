STUDIED 2026-12-14
# 10 Blender essentials for beginners: `Apply Transforms`, `Array`+`Mirror`, `Camera to View`, and low-sample Cycles
9:44 (583.6s) long, 60 fps. Practical beginner-friendly tour (`Brad Colbow`) of the 10 everyday Blender habits that eliminate skewed bevels, awkward camera framing, and multi-minute test renders.

## What the frames show
- **0:00–2:14 (`Apply Transforms` + `Loop Cut` + "Lumber" asset kit):** demonstrates broken skewed bevels on scaled cubes fixed via `Apply Scale/Transforms` + `Set Origin to Geometry`, `Ctrl+R` loop cutting, and building a reusable kitbash library ("make some lumber", `2:14.3`) appended across scenes.
- **4:28–6:42 (`Array`+`Mirror`, axis-locked `R`, `Inset`+`Extrude`, simple shaders):** stacks `Array` + `Mirror (Object)` for 4 car tires, locks every rotation to `X/Y/Z`, pairs `I` Inset + `E` Extrude (`06:42.9` town scene), and shades via Principled base color + metallic/roughness sliders before UV painting.
- **8:57 (`Camera to View` & Cycles render cap):** toggles **`N -> View -> Camera to View`** (`8:57.3`) to steer active camera directly in viewport navigation, and lowers Cycles `Max Samples` from `4096` to `10–100` (`+ Denoise`) for fast drafts.

## Technique (my words)
1. **Always `Ctrl+A` Apply Scale/Transforms before `Ctrl+B` Bevel or `Inset`:** non-uniform object scale stretches bevel widths unevenly along X/Y/Z.
2. **Never orbit-rotate blindly in 3D view (`R` alone):** press `R -> X/Y/Z` (or use ortho views) so props stay flush.
3. **Use `Camera to View` (and uncheck immediately after!) + low Cycles samples (`16–64 + Denoiser`) for rapid lookdev.**

## What I take / fix
- **Starter "Lumber" `.blend` kit** (reusable planks, trims, windows, pillars appended per project) speeds up stylized Roblox blockouts dramatically.
- Always **uncheck `Camera to View`** right after framing so accidental viewport drags don't ruin your shot.
