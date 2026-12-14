STUDIED 2026-12-14
# Modeling Roblox TDS-style characters in Blender: `.obj` reference trace, `Mirror`, and plane-traced head
5:41 (341s) long, 60 fps. Fast-paced Blender guide to building Tower Defense Simulator-style Roblox characters cleanly by exporting an R6/R15 reference rig from Studio and re-tracing it with clean Blender geometry.

## What the frames show
- **0:27–1:49 (Studio `.obj` ref -> Blender keyboard trace):** combines an R6 block rig with an R15 rounded head (`1-stud` snapping, baseplate deleted, positioned at `0,0,0`), exports `.obj` (`0:54.5`), and **traces brand-new cubes/cylinders on top** (`1:49.0–2:16.3`, `Ctrl+B` bevels, `Shade Smooth` + `Auto Smooth`) because raw Studio `.obj` exports have messy split-face topology.
- **2:43–3:38 (Limb & torso armor modeling):** hides unfocused parts (`H`), deletes one arm, sets `Origin -> 3D Cursor` for `Mirror`, adds loop cuts, and builds armor plates with **`Extrude Along Normals`**, **`I` (Inset)**, **`K` (Knife)**, and **`Mirror + Clipping`** on the torso (`2:43.6–3:38.1`).
- **4:05–5:27 (Tracing rounded heads/masks from a `Plane`):** starts from a Plane in Top View (`Numpad 7`, `4:05.4`), traces half the head/helmet profile, mirrors + `F` fills gaps, extrudes up into a dome/mask (`4:32.7`), punches eye holes by deleting faces + `Ctrl+Shift+B` vertex-beveling corners (`5:00.0`), tweaks with `Proportional Editing`, and adds a **`Solidify`** modifier (`5:27.2` finished TDS-style knight/trooper showcase).

## Technique (my words)
1. **Never model directly onto an exported Roblox Studio `.obj` mesh — use it strictly as a scale/silhouette guide:** Studio `.obj` exports create triangulated/disconnected geometry; tracing clean primitives over it takes ~20 seconds and makes `Loop Cut`, `Bevel`, and `Mirror` work flawlessly.
2. **Build helmets, masks, and rounded Roblox heads from a `Numpad 7` traced `Plane` + `Extrude` + `Solidify` + `Ctrl+Shift+B` eye-hole vertex bevels:** produces crisp low-poly armor curves cleanly without fighting cylinder pole pinching.
3. **Keep `Clipping` enabled when mirroring split Torsos/Heads:** prevents center seams from splitting apart or overlapping.

## What I take / fix
- **Export R6+R15 head reference at `(0,0,0)` -> trace fresh primitives in Blender -> model limbs via `Origin to 3D Cursor` + `Mirror` + `Extrude Along Normals` + `Solidify` masks** is a great fast workflow for stylized Roblox NPCs/enemies.
