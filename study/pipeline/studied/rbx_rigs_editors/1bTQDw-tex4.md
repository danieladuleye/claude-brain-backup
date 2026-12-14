STUDIED 2026-12-14
# Rigging a custom character model in Roblox Studio with RigEdit Lite
2:45 long, 30 fps. Walks step-by-step through grouping a custom block character, adding `HumanoidRootPart`, and wiring Motor6D joints in `RigEdit Lite`.

## What the frames show
- **0:00–0:20:** starts with a blocky noob-like character whose torso was initially one part.
- **0:25–1:05:** splits the torso into **`LowerTorso`** and **`UpperTorso`**, then duplicates the torso volume to create **`HumanoidRootPart`** (remember to set `Transparency = 1`, `CanCollide = false`).
- **1:20–1:40:** opens **RigEdit Lite**, holds `Ctrl` to multi-select `HumanoidRootPart` then `LowerTorso`, and clicks **Create Joints** (root -> lower torso).
- **1:45–2:20:** repeats in strict hierarchy order:
  - `LowerTorso` -> `UpperTorso`
  - `UpperTorso` -> `Head`, `LeftArm`, `RightArm`
  - `LowerTorso` -> `LeftLeg`, `RightLeg`
  - `Head` -> `LeftEye`, `RightEye`, `Mouth` (so facial parts follow head rotation without floating).
- **2:25–2:40:** sets the Model's `PrimaryPart = HumanoidRootPart` in Properties and verifies all joint pivot dots sit cleanly at shoulder/hip/neck hinges.

## Technique (my words)
1. **Never animate on a single torso if you want twist/bend:** split into `LowerTorso` + `UpperTorso` and wrap both inside a transparent `HumanoidRootPart`.
2. **Parent-first `Ctrl` multi-select in RigEdit Lite:** always select the parent part first, then `Ctrl`-click child parts, then hit `Create Joints` — keeps the Motor6D `Part0` -> `Part1` direction clean.
3. **Set `PrimaryPart = HumanoidRootPart`** before exporting or scripting the rig.

## What I take / fix
- Even for simple blocky rigs or pets, parenting sub-details (`Eyes`, `Mouth`, `Ears`) directly to `Head` via RigEdit joints keeps them locked cleanly without needing extra WeldConstraints.
