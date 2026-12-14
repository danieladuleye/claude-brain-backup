STUDIED 2026-12-14
# R15 `IKControl` scripting + Studio Animation Editor `Enable IK` posing + custom wrist attachments
10:28 long, 30 fps. Beginner-friendly guide showing both runtime scripted `IKControl` (with a workspace Attachment target) and Studio Animation Editor's built-in `Enable IK` mode.

## What the frames show
- **0:00–5:51 (runtime `IKControl` script on R15):** spawns an `R15 Block Rig`, inserts an `Animator` under `Humanoid` (notes IK fails without `Animator`!), and scripts `Instance.new("IKControl")` (`2:15`–`4:48`):
  - `Type = Enum.IKControlType.Position`
  - `EndEffector = character:FindFirstChild("LeftHand", true)`
  - `ChainRoot = character:FindFirstChild("LeftUpperArm", true)`
  - `Target = workspace.Baseplate.Attachment`
  - `Parent = character:FindFirstChild("Humanoid")`
  Clicks `Run` (`5:33–7:21`) and drags the Attachment around to watch the arm follow dynamically (notes **Rthro rigs deform cleanest** with IK).
- **7:43–9:40 (Animation Editor `Enable IK`):** opens Studio Animation Editor -> clicks **`IK` -> `Enable IK`**, clicks each limb toggle in the IK panel to activate pinning, poses arms, and demonstrates **foot pinning on a tilted/sloped Baseplate** (`8:42–9:00` — legs bend naturally to match angled terrain instead of clipping through). Also warns about an editor IK glitch on certain hand drags where deleting/re-spawning the dummy resets it.
- **9:58.5 (custom R15 rig fix):** shows inside `RightHand` that custom rigs **must include `RightWristRigAttachment` / `LeftWristRigAttachment`** at the wrist joint for Studio IK to solve.

## Technique (my words)
1. **Runtime `IKControl` requires `Animator` under `Humanoid`** and works cleanly with `Attachment` targets (not just Parts).
2. **Use Studio Animation Editor `Enable IK` when posing characters on slopes/ramps** so planted feet bend knees naturally against angled geometry.
3. **Custom R15 meshes need `*WristRigAttachment`** at the forearm-hand seam for IK chains to bind.

## What I take / fix
- **Keep `Animator` present on any runtime `IKControl` dummy** (`5:10`), or the solver won't tick.
- **Check for `Left/RightWristRigAttachment` (`9:58.5`)** if Studio's Animation Editor `IK` button grey-outs on a custom rig.
