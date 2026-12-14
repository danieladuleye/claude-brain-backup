STUDIED 2026-12-14
# Roblox `IKControl` deep-dive: `Type`, `Weight = 0.999`, hidden `Pole`, `Priority`, and network-throttled LookAt
59:03 long, 30 fps. Exhaustive Studio + Luau guide covering every `IKControl` property, a two-hand steering wheel rig, and a bandwidth-optimized camera `LookAt` system.

## What the frames show
- **0:00–15:30 (`IKControl` properties & hidden `Pole`):** demonstrates `ChainRoot` -> `EndEffector` traversal down the Motor6D tree (`UpperTorso -> UpperArm -> LowerArm -> Hand`). Compares `Type`: `Transform` (full CFrame), `Rotation`, `Position`, and `LookAt`. Demos `Offset`, `Weight` (blend %), `SmoothTime` (lag in seconds), plus two Studio-hidden properties exposed via Luau: `EndEffectorOffset` and **`Pole`** (an Attachment/BasePart controlling elbow/knee bend direction).
- **15:58–32:00 (2-hand steering wheel):** hinges a steering wheel `Handle` to a `VehicleSeat` (`Servo` HingeConstraint driven by `Seat.SteerFloat * 45`), puts `LeftAttachment` + `RightAttachment` on the wheel rim, creates two server-side `IKControl`s (`Type = Transform`, `Enabled = false`), and enables/targets them on `Humanoid.Seated` (`active == true`).
- **34:30–59:03 (Camera `LookAt` + netcode + bugs):**
  - **Dot-product + time + trailing-debounce throttle (`34:30–42:00`):** client checks `camera.CFrame.LookVector:Dot(lastSent) > 0.999` and `dt > 0.1s` (scheduling one final trailing update after `0.1s - dt` if the player stops turning mid-cooldown!), cutting `CurrentCamera` network traffic from ~1.8 KB/s down to ~0.26–0.4 KB/s. Sets `LocalPlayer:SetAttribute("LookVector", ...)` immediately for butter-smooth local rendering while server replicates throttled attribute updates to peers!
  - **Weight `0.999` vs `1.0` trick (`54:00`):** `LookAt` with `Weight = 1.0` forces the torso to contort backward unnaturally when looking behind; **`Weight = 0.999`** makes the rig gracefully give up and look forward past its natural limit!
  - **`Priority` ordering (`55:50`):** hands on the steering wheel slipped off when head/torso `LookAt` rotated until **hand `IKControl.Priority` was set to `1`** (higher than torso `0`) so torso solves first, then hands solve onto the wheel.
  - **2 engine bug workarounds (`50:30`):** add a `task.wait()` before parenting head `IKControl` (prevents rare floating-head glitch) and destroy `IKControl` on `Humanoid.Died` (prevents neck-joint break crash).

## Technique (my words)
1. **Use `Weight = 0.999` on `LookAt` IK:** prevents grotesque 180° spine twisting when targets go behind the character.
2. **Use `Priority` to layer multi-IK rigs:** torso/spine `IKControl` at `Priority = 0`, hands/feet at `Priority = 1` so limb targets solve *after* torso twist.
3. **Hybrid local-attribute + trailing-debounced RemoteEvent:** smooth 60/120fps head tracking locally without spamming `FireServer` every frame.

## What I take / fix
- **`Weight = 0.999` + `Priority` layering + `Humanoid.Died` cleanup** are essential production rules for Roblox `IKControl`.
- **Trailing debounce on camera/aim remotes** (send immediately if cooldown elapsed, otherwise schedule one final send) prevents stale aim angles without flooding bandwidth.
