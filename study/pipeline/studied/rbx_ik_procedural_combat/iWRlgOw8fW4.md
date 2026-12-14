STUDIED 2026-12-14
# Roblox `IKControl` & Animation Editor IK: `ChainRoot`, `Pole`, `Constraint` limits, and foot-plant raycasts
6:03 (362.9s) long, 60 fps. Complete walkthrough of Roblox's built-in `IKControl` instance properties, Animation Editor IK constraints (`HingeConstraint` / `BallSocketConstraint`), and a DevForum R15 foot-planting setup.

## What the frames show
- **0:00–2:51 (`IKControl` instance properties):** walks through Roblox's Inverse Kinematics docs (`0:00.0–0:36.0`), then places an `IKControl` under `HumanoidRootPart` (`ChainRoot = RightUpperArm`, `EndEffector = RightHand`, `Target = Part`) (`0:58.5–1:12.0`). Demonstrates `Type` (`LookAt` `1:39.0`, `Position` `1:48.0`, `Rotation`, `Transform`), a `Pole` attachment guiding elbow bend direction (`2:01.5–2:15.0`), `SmoothTime` (`0.5` vs `1.0` response lag), `Priority`, and `Weight` (`0.5` vs `1.0` blend over active animations, `2:28.5–2:51.0`).
- **3:04–5:06 (Animation Editor IK + constraint folder):** enables `IK` inside the Roblox Animation Editor (`3:04.5`), drags hands/feet while torso/knees solve automatically (`3:18.0–3:54.0`), and turns on `Model -> Show Constraint Details` (`4:07.5–4:30.0`) showing that Roblox builds `HingeConstraint` (knees/elbows) and `BallSocketConstraint` (shoulders/hips/wrists) inside a workspace folder whose angle limits (`UpperAngle = 0` etc.) directly cap IK bending (`4:43.5–5:06.0`).
- **5:19–6:00 (R15 raycast foot planting):** showcases `ddcoolest`'s `IKControl` Footplant prototype (`5:19.5–6:00.0`), firing raycasts from hip `Motor6D`s down to update `IKTarget1`/`IKTarget2` attachments (`5:33.0`) so feet adapt to raised blocks (`5:46.5`).

## Technique (my words)
1. **Use `Pole` attachments on every `IKControl` arm/leg chain:** prevents elbows and knees from flipping backward or twisting unpredictably as targets move.
2. **Blend `IKControl.Weight` (`0`–`1`) and `SmoothTime` (`~0.1–0.5s`) over keyframed animations:** lets procedural aiming, look-at, or foot planting layer smoothly atop existing walk/idle tracks.
3. **Edit the auto-generated `HingeConstraint` / `BallSocketConstraint` angles in Studio's Animation Editor IK mode:** lets you lock stiff wrists or prevent hyper-extending knees while posing.

## What I take / fix
- Always prefer native `IKControl` (`Type = Transform` or `Position`, `Pole` attachment, raycast-updated `Target` attachment) before writing a custom Lua FABRIK/2-bone solver on R15 rigs.
- Keep `SmoothTime` small (`~0.05–0.15s`) for crisp foot planting so feet don't lag behind fast sprints.
