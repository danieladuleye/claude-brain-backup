STUDIED 2026-12-14
# Mixamo -> Blender (decimate & `NLA Strips` off) -> Roblox Studio custom rig import
2:34 long, 30 fps. Fast silent text tutorial showing the clean Blender FBX bridge settings between Mixamo and Roblox Studio.

## What the frames show
- **0:04.5–0:36.0 (Mixamo):** picks a Mixamo run/dance animation and downloads `.fbx` **`With Skin`** (`0:22.5`).
- **0:40.5–1:12.0 (Blender prep & FBX flags):** imports Mixamo `.fbx` into Blender, notes **"reduce the number of polygons to < 21k"** (Roblox MeshPart triangle limit) via Decimate if needed (`0:49.5`), then exports `.fbx` with:
  - `Object Types`: **`Armature` + `Mesh` ONLY** (deselect Camera/Light/Empty, `1:07.5`);
  - `Animation`: **uncheck `NLA Strips`** (`1:12.0`).
- **1:25.5–1:57.0 (Roblox Studio):** `Import 3D -> Custom` on the Blender-cleaned `.fbx` (`1:25.5`), selects the character in `Animation Editor`, clicks `... -> Import -> From FBX Animation` (`1:43.5`), and brings in additional raw Mixamo walk/run `.fbx` files directly (`1:48.0`) onto the imported rig!

## Technique (my words)
1. **Keep custom Mixamo character meshes under Roblox's 21k/10k triangle limits** in Blender before `Import 3D`, and export only `Armature + Mesh` with `NLA Strips` unchecked.
2. **Use Blender once for the base `With Skin` character rig**, then additional Mixamo `Without Skin` animations can import straight into Studio's Animation Editor (`From FBX Animation`).

## What I take / fix
- Useful shortcut: once the `With Skin` base rig is cleaned and imported via `Import 3D`, subsequent Mixamo `.fbx` clips don't all need a Blender round-trip unless root-motion (`LowerTorso` / `Root` XYZ) needs stripping.
