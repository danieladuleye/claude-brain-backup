STUDIED 2026-12-14
# Anime R6 character modeling in Blender (Part 1): Sasuke vest, zipper, `V`-split sleeves/pants, and Curve-Array rope belt
55:14 (3314s) long, 60 fps. In-depth Roblox Tower-Defense anime character outfit modeling walkthrough in Blender 4.2 built cleanly around a custom-fixed R6 rig.

## What the frames show
- **0:00–11:21 (Clean R6 base & open-collar vest):** starts from a finished Sasuke reference (`0:00.0`) and custom-cleaned R6 base (`1:49.0`), builds sleeves via `Mark Sharp` + **`V` (Rip)** + scale (`5:27.2–7:16.3`), gives cloth thickness via **`Alt+E -> Extrude Faces Along Normals`** after `Ctrl+A` Scale (`9:05.4–11:21.8`), and carves the open V-neck with `Mirror + Clipping`, `Shift+E` crease, and `K` knife.
- **13:09–28:10 (Pants, socks/sandals & front zipper):** models a tiny beveled + solidified front zipper pull (`26:21.8`), builds flared pants + `Bridge Edge Loops`, extrudes sock cuff depth (`Alt+E`) deleting hidden interior faces (`18:38.1–20:27.2`), and adds stepped cloth folds via **`Mark Sharp` on the bottom fold edge + scaling the upper loop down/out** (`28:10.9–31:49.0`).
- **34:05–55:00 (Procedural Orochimaru rope belt + kimono folds):** creates 1 twisted 8-sided cylinder segment -> `Ctrl+A All Transforms` -> **`Array` + `Curve` (Path)** modifiers (`34:05.4–37:43.6`) wrapping torso + hanging knot loops cleanly (`39:32.7–49:05.4`), keeping identical UVs across every rope segment so texturing 1 segment textures the entire rope, plus asymmetrical beveled/creased kimono tail folds (`50:54.5–55:00.0`).

## Technique (my words)
1. **`Array` + `Curve` on a single twisted 8-sided segment = instant UV-shared anime ropes, belts, and chains:** saves hours of hand-modeling knots while automatically transferring painted outline/shading from 1 segment onto the whole rope.
2. **Use `Mark Sharp` + opposing loop slide/scale (plus occasional `Shift+E` crease) instead of brute-force Subsurf everywhere:** gives crisp Roblox Tower-Defense cloth folds at low polygon budgets (`<3–4k` tris) without shading artifacts.
3. **Delete occluded inner sock/collar faces and `Ctrl+A Apply Scale` before `Alt+E` thickness extrusions:** prevents inverted/uneven shell thickness and wasted tris.

## What I take / fix
- **`8-sided twisted segment -> Array -> Curve`** is a huge time-saver for stylized ropes, belts, vines, and straps in Blender.
- Notice `V` (Rip Edge) + scale + `Bridge Edge Loops` cleanly builds loose sleeves and pants flares directly off an R6 limb silhouette.
