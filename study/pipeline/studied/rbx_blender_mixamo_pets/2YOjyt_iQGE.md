STUDIED 2026-12-14
# Importing Mixamo animations into Roblox Studio via Blender + `Fix_Lower_Torso.lua`
12:00 long, 30 fps. Silent screen-capture walkthrough of the `nitingit7/Mixamo_To_Roblox_Studio` workflow (Blender 2.79 rig bridge + Studio `LowerTorso` Y-offset fix script).

## What the frames show
- **0:00–1:30 (setup & Mixamo export):** walks through the `Mixamo_To_Roblox_Studio` GitHub repo (`BaseModel.obj`, `Roblox Blender Add-on Rig Exporter`, `Fix_Lower_Torso.lua`). Uploads the Roblox `BaseModel.obj` character to Mixamo, selects a dance animation, and downloads `.fbx`.
- **2:24–5:45 (Blender rig bridge):** installs the Roblox Blender Rig Exporter/Animation Importer add-on in Blender, imports the Roblox rig, maps/imports the Mixamo `.fbx` onto it (`Import FBX` / `Map keyframes`), and clicks **`Export animation`** (`5:55.5`) which bakes the keyframes to the system clipboard (`480 keyframes`).
- **6:04–7:25 (Studio import & bug):** opens Studio, runs the Roblox Blender Rig Exporter plugin -> `Import animation`, pastes from clipboard into the R15 rig, and previews (`7:25` — the character floats/tilts weirdly off the ground because of Mixamo's `LowerTorso` vertical offset).
- **8:37–11:55 (`Fix_Lower_Torso.lua` script):** copies the repo's `Fix_Lower_Torso.lua` snippet (`9:40.5`) and runs it in Studio on the `KeyframeSequence` in Workspace:
  - loops through `keyframeSequence:GetKeyframes()` -> `:GetDescendants()`, finds every `Pose` named `"LowerTorso"`, and replaces `pose.CFrame` keeping `(cframe.Position.X, 0, cframe.Position.Z)` (zeroing out `Position.Y`) while preserving orientation;
  - after running, the R15 character stays planted cleanly on the grass instead of levitating/sinking (`10:25–11:55`).

## Technique (my words)
1. **Mixamo -> Roblox R15 `LowerTorso` Y-offset bug:** Mixamo drives hip height via `LowerTorso` translation in meters/studs differently than Roblox's `Humanoid.HipHeight`, causing imported dances to hover or clip underground.
2. **Fix in Luau directly on the `KeyframeSequence`:** iterate all `Pose` descendants named `"LowerTorso"` and clamp `Position.Y = 0` (preserving X/Z and rotation) before publishing to Roblox.

## What I take / fix
- **Zeroing `LowerTorso.CFrame` Y-offset on imported `KeyframeSequence`s** is a quick 10-line Luau fix whenever Mixamo/Blender R15 imports float or sink into the floor.
