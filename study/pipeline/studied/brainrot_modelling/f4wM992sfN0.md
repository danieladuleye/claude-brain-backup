STUDIED 2026-12-14
# Making Brainrots in Blender -> Roblox Studio: locked 3D ref planes, blocky limbs, and `SurfaceAppearance`/Studs
6:58 (418s) long, 60 fps. Fast beginner walkthrough generating a Brainrot character concept in ChatGPT, blocking it out in Blender, exporting FBX, and coloring/stud-texturing it in Studio.

## What the frames show
- **0:00–2:16 (Concept + locked dual reference images):** iterates a Brainrot concept image in ChatGPT (`0:27.3`), drags reference PNGs into Blender (`1:49.0`), toggles `Show in Perspective` + duplicates/rotates `90°` for side view (`2:16.3`), and locks them in the Outliner (`Selectability` filter toggle off) so refs don't get grabbed accidentally.
- **2:43–5:27 (Cube blockout -> limbs -> details):** models torso cube first (`2:43.6–3:38.1`), adds cylindrical/bent limbs (`4:05.4–4:32.7`), and drops facial/accessory details last (`5:00.0–5:27.2`).
- **5:54–6:49 (FBX Export -> Studio `Import 3D` + Studs + `DoubleSided`):** selects all parts and scales up before FBX export (`5:54.5`, keeping meshes properly named per part), imports via Studio `Import 3D` (`6:21.8`), assigns colors/Stud materials (`6:49.0`), and toggles `DoubleSided` if flipped normals appear.

## Technique (my words)
1. **Turn on Outliner Selectability (`Filter -> Selectable` arrow icon) and lock Reference Images immediately:** prevents dragging or scaling your turnaround refs while grabbing vertices.
2. **Separate sub-meshes (`body`, `arms`, `legs`, `eyes`, `accessories`) with clean names before FBX export:** imports cleanly into Roblox Studio as separately colorable/material-swappable `MeshPart`s without needing UV paint first.

## What I take / fix
- Quick sanity reminders: lock Outliner selectability on reference images, **never rely on `DoubleSided = true` to hide bad normals in production** (fix face orientation in Blender `Shift+N` instead — `DoubleSided` doubles render cost and causes bad lighting).
