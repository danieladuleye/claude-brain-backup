STUDIED 2026-12-14
# Roblox R6 clothing sleeves in Blender: `Alt+S` inflate, `Mark Sharp` folds, and painterly creases
8:13 (493s) long, 30 fps. Beginner-friendly Blender workflow for sculpting stylized R6 clothing sleeves on a block rig, sharpening fold creases, and texture-painting painterly highlights/shadows.

## What the frames show
- **0:00–1:21 (R6 rig sleeve blockout & `Origin to 3D Cursor`):** starts with an R6 rig (`0:00.0`), duplicates/separates an arm sleeve (`0:27.3–0:54.5`), sets `Origin -> Origin to 3D Cursor` at world center for `Mirror` modifier symmetry, and uses **`Alt+S`** (Shrink/Fatten along normals) rather than `S` to inflate the sleeve cleanly off the arm (`1:21.8`).
- **1:49–3:10 (Folds, wrinkles & `Mark Sharp` + `Weighted Normal`):** adds 3 horizontal loop cuts (`1:49.0`), pulls fold ridges out/in with `Alt+S` (`2:16.3`), selects fold inner crease edges + sleeve rim -> **`Mark Sharp`** (`2:43.6–3:10.9`), and pairs it with **`Weighted Normal` (`Keep Sharp` checked)** + `Auto Smooth` so hard crease lines pop cleanly.
- **3:38–8:10 (`UV Unwrap` & painterly grayscale fold pass):** unwraps UVs (`3:38.1`), fills flat base grey, blocks shadow bands under folds (`4:05.4–5:00.0`), color-picks lighter grey to paint crisp highlight rims just above/before fold creases (`5:54.5–7:16.3`), adds a soft low-strength dark ambient brush pass to mimic drawn shading (`7:43.6`), and mirrors both sleeves (`8:10.9`).

## Technique (my words)
1. **Use `Alt+S` (Shrink/Fatten) instead of `S` (Scale) for clothing thickness and folds:** pushes faces uniformly along surface normals around cylindrical/blocky limbs instead of pinching toward the object origin.
2. **Combine `Mark Sharp` on crease valleys & cuff rims with `Weighted Normal` (`Keep Sharp`) + `Auto Smooth`:** gives stylized clothing crisp readable fold silhouettes even at low poly counts.
3. **Paint a light rim strip directly above each dark fold shadow:** sells overlapping cloth thickness immediately in Roblox texture-paint styles without normal maps.

## What I take / fix
- **Fast stylized garment stack:** `Mirror` (from 3D Cursor origin) -> `Alt+S` ease & folds -> `Mark Sharp` on fold valleys/cuffs -> `Weighted Normal (Keep Sharp)`.
- Even for quick prototypes, always **UV Unwrap before Texture Painting** so strokes don't stretch or miss islands.
