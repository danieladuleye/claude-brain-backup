STUDIED 2026-12-14
# Quadruped pet workflow: Sketchfab sheep -> Blender Rigify -> Roblox `SurfaceAppearance` + ground-raycast patrol
10:44 long, 30 fps. Complete quadruped animal pipeline from Sketchfab glTF import to Blender `Basic Quadruped` Rigify, Studio `SurfaceAppearance` texturing, walk keying, and terrain-hugging Luau waypoint patrol.

## What the frames show
- **0:00–2:06 (Sketchfab -> Blender):** installs the Sketchfab Blender plugin, imports a sheep via URL, saves the `.gltf` textures locally for Studio later, and clears particles/keyframes/cameras/lights.
- **2:28–3:13 (Rigify `Basic Quadruped`):** enables built-in `Rigify` add-on -> `Shift+A -> Armature -> Rigify Metarigs -> Basic.Quadruped` -> enables X-Ray + **`X-Axis Mirror`** (`Edit Mode`), aligns spine/head/4-leg bones strictly *inside* the sheep mesh (`2:28`), then selects Mesh -> Shift-select Rig -> `Ctrl+P -> With Automatic Weights` (`3:13`).
- **3:36–4:21 (FBX export & Studio import):** exports `.fbx` with **`Path Mode = Copy`**, **`Selected Objects` = `Armature` + `Mesh`**, **`Scale = 0.1` + `Apply Transform`**, and **`Add Leaf Bones` unchecked** (`3:58`). In Studio `Import 3D`, unchecks stray `Icosphere` objects (`4:21`).
- **4:43–5:28 (`SurfaceAppearance` fix):** imported sheep looks plain white because FBX missed PBR textures — extracts the `.gltf` textures folder, adds a **`SurfaceAppearance`** under the sheep `Mesh`, and assigns `*_baseColor.png` to **`ColorMap`** (warns not to put it in Normal/Metalness).
- **6:13–7:43 (quadruped walk cycle):** adds `AnimationController -> Animator`, opens Studio Animation Editor (`Add All Body`), sets 60 frames: `0` (front-right + back-left up), `15` (all opposite swap), `30` (copied), `60` (loop back to `0`), plus subtle head bob at `30`, and publishes.
- **8:46–10:25 (waypoint + ground-raycast script):** places 3 anchored invisible `Waypoint1..3` parts and runs a loop with `getGroundHeight(position)` (`9:27–9:45`, raycasts straight down from `position.Y + 10000` excluding `[model]`, returns `result.Position.Y + wolfHeight`) so the sheep smoothly climbs hills/mountains between waypoints while looping its walk track (`speed = 6`, animation speed scaled `20 / 60`).

## Technique (my words)
1. **Rigify `Basic.Quadruped` + `X-Axis Mirror` + `Scale 0.1` + `Apply Transform`:** fastest way to bone and skin any 4-legged animal mesh for Roblox without writing a custom armature from scratch.
2. **Keep extracted `.gltf` textures for `SurfaceAppearance.ColorMap`:** whenever FBX strips materials, `SurfaceAppearance` restores PBR maps cleanly in Studio.
3. **Terrain-raycast patrol (`getGroundHeight`):** raycasting down from `Y + 10000` with `RaycastFilterType.Exclude` lets `AnimationController` pets follow uneven terrain without needing `Humanoid` physics.

## What I take / fix
- **`Basic.Quadruped` + `X-Axis Mirror` + `Automatic Weights`** is a great shortcut for non-blocky animal models.
- **Check `getGroundHeight` + waypoint loop (`9:45`)** — lightweight alternative to `Humanoid:MoveTo` for ambient roaming pets/wildlife.
