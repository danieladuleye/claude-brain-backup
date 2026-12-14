STUDIED 2026-12-14
# Mixamo character & camera stack in Roblox: `Ctrl+J` mesh merge, `AnimationResizer` scale fix, and smooth cam
20:05 long, 30 fps. Full end-to-end breakdown of running a Mixamo humanoid (`Y Bot`) as a `StarterCharacter` with `AnimationResizer`, custom `Animate`, over-the-shoulder camera, FOV 45, and footsteps.

## What the frames show
- **0:00–3:49 (Mixamo downloads):** downloads `Y Bot` `.fbx` (`With Skin`) plus Idle, Run (`In Place` checked!), and Jump animations **`Without Skin`**.
- **3:49–4:34 (Blender single-mesh merge):** imports `Y Bot` `.fbx` — notices it has 2 separate mesh parts (`Surface` + `Joints`), selects both, and merges them with **`Ctrl+J`** before re-exporting `.fbx` (note: merging multiple textured parts requires texture baking if you keep textures).
- **5:15–7:21 (`StarterCharacter` + `WeldConstraint`):** `Import 3D` in Studio -> deletes `InitialPoses` and `AnimationController` -> scales against a Roblox rig -> adds `Humanoid` + `Animator` + invisible `HumanoidRootPart` (copies `Mesh.Position`, `CanCollide = false`, `WeldConstraint` `Part0 = HumanoidRootPart`, `Part1 = Mesh`).
- **8:01–11:46 (FBX animations + `AnimationResizer` plugin fix):** imports Idle (`Idle`), Run (`Movement`), Jump via `From FBX Animation` -> notices the Mixamo animations explode/hover because the character was scaled down! Opens **Animation Resizer** plugin (`11:46`), copies `Model.Scale` (`0.2x`), clicks `Apply Scale` on every saved `KeyframeSequence` in `ServerStorage`, and **publishes the resized copies** (the ones with the scale suffix) so feet match the ground (`12:22` before vs `13:03` after!).
- **14:15–15:31 (`Animate` + `HipHeight = 3`):** copies live `Animate` LocalScript from Workspace test character into `StarterCharacter`, pastes resized IDs, renames model `StarterCharacter` in `StarterPlayer`, and tunes `Humanoid.HipHeight = 3` (`14:15`–`15:15`).
- **16:12–19:57 ("Unreal-style" camera & polish):** adds Camera Offset (`Vector3.new(3, 0, 0)` over-the-shoulder), **`FOV = 45`**, 8x8 white dot cursor in `StarterGui`, smooth camera damper, subtle motion blur (`30`), realistic footsteps sound script, and cinematic black bars.

## Technique (my words)
1. **`AnimationResizer` is mandatory whenever you scale an imported `Import 3D` rig:** Mixamo FBX animations bake root/bone translations at 1.0x scale; running `AnimationResizer` with `Model.Scale` rescales every `Pose.CFrame` to match your shrunken character.
2. **Merge multi-mesh Mixamo bodies with `Ctrl+J` in Blender** if you want a clean single-`MeshPart` rig before `Import 3D`.
3. **Over-the-shoulder `(3, 0, 0)` offset + `FOV 45` + smooth camera** instantly shifts a game out of default Roblox look.

## What I take / fix
- **The `AnimationResizer` fix (`11:46`)** solves why scaled-down Blender/Mixamo characters teleport upward on jump/run clips.
- Remember to **test and record `HipHeight` while standing in Workspace, then re-enter it after stopping Play** (`15:15`).
