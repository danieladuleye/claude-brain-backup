STUDIED 2026-12-14
# 4-step procedural IK spider rig + terrain-normal AlignOrientation in Roblox Studio
6:45 long, 30 fps. Complete procedural multi-leg animation tutorial from model setup and RigEdit Lite to `IKControl` poles, raycast targets, and slope tilting.

## What the frames show
- **0:00–1:15 (model setup):** groups leg parts (`RightFrontUpperLeg`, `RightFrontLowerLeg`, etc.) inside a `Legs` folder, sets `CanCollide = false` on all leg parts, creates transparent `HumanoidRootPart` as `PrimaryPart`, adds `Humanoid` + `Animator`, and tunes `Humanoid.HipHeight` so the body floats at natural leg clearance.
- **1:21–2:35 (RigEdit Lite):** opens RigEdit Lite (`Step = 0.25`), connects `HumanoidRootPart -> Body`, `Body -> UpperLeg`, `UpperLeg -> LowerLeg`, and drags joint spheres to actual hip/knee hinges; tests bending in Animation Editor before moving on.
- **2:42–4:30 (`IKControl` + Targets + Raycast + Poles):**
  - adds one `IKControl` per leg under `Humanoid` and wires `ChainRoot` (UpperLeg), `EndEffector` (LowerLeg/Foot), and `Target` (matching part in `IKTargets`);
  - sets `IKTargets` and `RaycastParts` (`CanCollide = false`, `CanTouch = false`, `CanQuery = false`, `Massless = true`), welding `RaycastParts` to `HumanoidRootPart` directly above each leg (all rig parts **unanchored**);
  - adds `Pole` attachments onto `HumanoidRootPart` angled outward/upward (`4:07`) so knees always bend outward instead of collapsing inward.
- **4:34–5:55 (stepping loop):** assigns `ikControl.Pole = root.*_Pole`, builds `RaycastParams` excluding the model, hides helper parts (`Transparency = 1`), and calls `ProceduralModule:IkLegStep(target, rayPart, enemy.PrimaryPart, 2, 2, 1, 0.05, raycastParams)` per leg in alternating diagonal pairs with `task.wait(0.1)` stagger.
- **6:09–6:30 (the terrain-tilt secret):** adds an `Attachment` + `AlignOrientation` (`Mode = OneAttachment`, `MaxTorque = inf`) to `HumanoidRootPart`. On `RunService.Heartbeat`, raycasts down `-1000 * root.CFrame.UpVector` (`6:18–6:22`), computes `rotateToFloorCFrame = ProceduralModule:getRotationBetween(root.CFrame.UpVector, rayCast.Normal)`, combines yaw toward target (`math.atan2(dx, dz)`), and sets `alignOrientation.CFrame = floorOrientedCFrame.Rotation * CFrame.fromOrientation(0, horizontalAngle, 0)`.

## Technique (my words)
1. **Strict `IKControl` setup:** `ChainRoot` (hip) -> `EndEffector` (foot) -> `Target` (in `IKTargets` folder) + `Pole` Attachment on `HumanoidRootPart` to lock knee bend direction.
2. **All non-root helpers massless + no-query + welded:** `RaycastParts` and `IKTargets` must disable `CanCollide`, `CanTouch`, `CanQuery`, enable `Massless`, and be included in `RaycastParams.FilterDescendantsInstances` (`Exclude`).
3. **Slope alignment via `AlignOrientation`:** a single downward raycast + `getRotationBetween(UpVector, Normal)` blended with target yaw keeps multi-legged rigs planted naturally on hills instead of floating horizontally.

## What I take / fix
- **Always set `Pole` attachments on `IKControl`s** (`4:07`) — without poles, Roblox `IKControl` knees flip backward unpredictably when stepping over bumps.
- **The `AlignOrientation` + `getRotationBetween` slope snippet (`6:22`)** is directly reusable for quadruped pets and crawlers on uneven terrain.
