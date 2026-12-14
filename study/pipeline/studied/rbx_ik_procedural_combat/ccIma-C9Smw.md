STUDIED 2026-12-14
# Procedural robot lizard in Roblox: hover spring, `BallSocketConstraint` toggle, and stepping IK
4:16 (256.2s) long, 60 fps. Devlog breaking down a real-time procedurally animated 6-legged/armed robot lizard in Roblox that walks over uneven terrain and transitions into ragdoll when falling.

## What the frames show
- **0:00–1:07 (Suspension & upright stabilization):** replaces a primitive test model with an articulated robot lizard (`0:49.5`), connects joints with `BallSocketConstraint` (`0:58.5`, `LimitsEnabled`, `TwistLimitsEnabled`, `UpperAngle = 45`), and stabilizes the floating torso using a downward raycast spring (stronger upward force closer to ground, tapering off at max range so it doesn't bounce) plus horizontal damping and upright rotational torque.
- **1:16–2:15 (IK legs & ragdoll-vs-IK state switching):** shows hand-drawn stride/hover diagrams (`1:16.5`, `1:43.5`) and a 2-bone IK `Before/After` diagram (`2:01.5`). Reveals the exact Luau helper `setLegRagdollState(leg, enableRagdoll)` (`2:15.0`): toggles `segmentPart.Anchored = not enableRagdoll`, `joint.Enabled = enableRagdoll`, and `collisionBox.CanCollide = enableRagdoll` so physics/ball-sockets don't fight the IK solver (`1:25.5` shows exploded tangled limbs when joints aren't disabled during IK).
- **2:24–4:12 (Alternating step cycle & fall ragdoll):** offsets raycasts in the walk direction, updates foot targets only once stride distance passes a threshold with an upward arc lift before planting (`2:24.0–2:51.0`), steers toward a player-controlled target block (`3:00.0`), and triggers ragdoll when a downward upper-torso raycast hits nothing (`3:45.0–4:12.0`).

## Technique (my words)
1. **Disable `BallSocketConstraint` & `CanCollide` (and anchor/drive limbs) while IK runs, re-enable them for ragdoll (`setLegRagdollState`):** physics joints and procedural CFrame/IK solvers violently fight each other if left active at the same time.
2. **Taper downward suspension force by raycast distance + add upright torque + horizontal drag:** keeps multi-legged procedural rigs hovering smoothly without pogo-stick bouncing or sliding sideways.
3. **Only step a leg when target-to-current-foot distance exceeds a threshold, alternating gait pairs and arcing the foot up mid-stride:** eliminates foot skate across slopes.

## What I take / fix
- **Dual-mode procedural/ragdoll toggle (`joint.Enabled`, `CanCollide`, `Anchored`)** is a super clean pattern for procedural walkers, bosses, and fall-state transitions.
- Adding a brief upward Bézier/sine lift between old and new raycast foot targets turns robotic dragging into crisp stepping.
