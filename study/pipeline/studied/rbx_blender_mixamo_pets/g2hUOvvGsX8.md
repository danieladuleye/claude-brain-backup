STUDIED 2026-12-14
# Preparing custom Blender Roblox characters for Mixamo auto-rigging (tight joints, leg gap, embed textures)
4:35 long, 30 fps. Part 1 of a custom Mixamo course focusing on the Blender prep details that prevent Mixamo auto-rigging failures on blocky Roblox rigs.

## What the frames show
- **0:27–1:03 (Blender model prep):** starts with a custom-textured UV-mapped Roblox character (`0:27`). Gives two crucial Mixamo geometry rules:
  1. **Keep arms close/connected near the torso and legs tight to the pelvis** so Mixamo's voxelizer doesn't drop limbs;
  2. **Leave a clear gap between left and right legs** (`0:45–0:54`) so Mixamo doesn't weld inner thighs together during auto-skinning.
- **1:12.0 (Blender FBX export):** `Selected Objects = ON`, `Object Types = Mesh` only, **`Path Mode = Copy` + Embed Textures icon ON** so Mixamo displays the character texture.
- **1:34.5–2:37.5 (Mixamo pin placement & finger count):** uploads `.fbx`, places Chin/Wrists/Elbows/Knees/Groin markers, selects **`No Fingers`** (`1:52.5`) for blocky Roblox hands, and tests animations right inside Mixamo before downloading (`Idle` **`With Skin`**, `Walk` **`Without Skin`**, `2:19.5`).
- **2:55–4:34.5 (Studio import):** `Import 3D` (`Idle.fbx`, `Rig Type = Custom`, `3:09`), scales down and zeroes ground position, then opens `Clip Editor -> Import -> From FBX Animation` to bring in `Idle.fbx` and `Walking.fbx` (`3:36–4:34.5`).

## Technique (my words)
1. **Model spacing for Mixamo auto-rigging:** limbs close enough to torso sockets to register as connected, yet enough horizontal thigh gap so legs skin cleanly without cross-bleeding.
2. **Choose `No Fingers` in Mixamo** for blocky/mitten hands so Mixamo doesn't invent phantom finger bones that distort hand cubes.
3. **One `With Skin` download (Idle) + `Without Skin` for all remaining clips** keeps `.fbx` payloads tiny and avoids duplicating meshes.

## What I take / fix
- **Thigh gap + `No Fingers` + `Path Mode: Copy` (Embed)** prevents 90% of Mixamo auto-rigging artifacts on stylized blocky characters.
