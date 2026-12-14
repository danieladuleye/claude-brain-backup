STUDIED 2026-12-14
# Using the IK Rig Plugin in Roblox Studio for Blender-like R6 inverse kinematics
1:01 long, 30 fps. Quick-start clip showing how to install and convert an R6 avatar into an IK-controllable rig inside Moon Animator using the `IK Rig` Studio plugin.

## What the frames show
- **0:00–0:18:** previews an R6 character posed with Blender-like IK handles, then searches Toolbox -> Plugins for **`IK Rig Plugin`** (`by @gggoqr2`, `0:13.5–0:18.0`) and installs it.
- **0:27.0–0:36.0 (`Insert Rig -> Insert IK Rig`):** clicks `Plugins -> Insert Rig -> Insert IK Rig` (`0:27.0`), spawns the color-coded `FRONT/F/L/R` R6 rig with **`IK Active` target rings/boxes** (`0:31.5`), and shows how dragging the foot/hand target boxes inside Moon Animator bends limbs automatically with **IK pole guides** (`0:36.0`).
- **0:45.0–0:54.0 (`IK-ify` custom avatars):** notes `Insert Rig` by UserId can be buggy (`0:52.0`), so instead spawn your avatar with a standard Character Loader, select it, and click **`IK-ify Selected Rig`** (`0:51.5–0:54.0`) to attach the IK target handles to any custom R6 character.

## Technique (my words)
1. **Use `IK Rig Plugin -> IK-ify Selected Rig`** on an already-spawned R6 character instead of the plugin's broken UserId spawner — gives Moon Animator Blender-style foot/hand IK pinning without leaving Studio.

## What I take / fix
- **`IK-ify Selected Rig` (`0:51.5`)** is a handy Moon Animator workflow helper whenever you want planted R6 feet in Studio without round-tripping to Blender.
