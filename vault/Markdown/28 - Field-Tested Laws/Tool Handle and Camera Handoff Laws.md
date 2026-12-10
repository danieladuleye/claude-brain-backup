---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (slime-defense-rng, loading-screen-port)
---

# Tool Handle and Camera Handoff Laws

General laws pulled out of per-game notes on 2026-11-01. Measured in Roll a Slime Army and Split a Slime, and not re-tested on import.

## The Handle law

A Tool's Handle is not a pivot or a marker. It is the part the hand closes around, so `Handle.CFrame` must sit inside the hilt of its own geometry.

- **The engine's grip:** it builds one Motor6D `RightGrip` with `C0 = RightGripAttachment.CFrame` and `C1 = Tool.Grip`. With Grip's position at zero, the Handle's origin lands in the palm.
- **Where each thing goes:** place the Handle at the grip point, and let Grip carry the pose, never a position correction.
- **Why breakage is silent:** tool parts joined by `WeldConstraint` capture their offset when the constraint becomes active at runtime, not in edit mode. A Handle moved away from its blade still looks fine in the editor, then the blade welds itself far from the hand on equip. Nothing warns.
- **Real case:** resetting 36 sword Handles to local origin left 33 of them 185 to 280 studs from their own blades.
- **Diagnostic:** take the maximum distance from the Handle to any other BasePart in the tool. Healthy was 2 to 4 studs (blade length). Above about 8 means detached.

Related: `Humanoid:EquipTool()` may fail when `EvaluateStateMachine` is disabled; attach the tool manually with a controlled weld in that case. See law 63 in [[Ultimate Success Formula]].

## The animated grip law (verified in a playtest, Ruin Christmas, 2026-11-14)

On Roblox's grip, a third-person animation can only move the arm. The weapon stays square to it, so an axe blade can face backwards with no fix in the animation. This is the standard workaround, the one the DevForum tool-animation tutorials use:

- **Swap the joint on the server.** At spawn, make a Motor6D on the Right Arm with Part1 left empty, so the Animator knows the joint from the start. When Roblox adds `RightGrip` on equip, set the motor's `Part1 = Handle` and `C1 = Tool.Grip`, then destroy the weld (deferred). On unequip, set `Part1 = nil`.
- **Measured:** the server and the owning client both end up with only the motor.
- **Key a `Handle` pose under `Right Arm`** in the KeyframeSequence. The Animator matches joints by part names, so the motor's own name doesn't matter.
- **Use your own fixed C0** (an R6 hand at (0, -0.7, 0) with `Angles(-90°, 0, 0)`), not the weld's, so the build-time maths and the game agree. Slides along the handle are a translation inside the Handle pose.
- **Author keys as fist position, weapon direction and face, then solve the arm.** An R6 arm is one rigid block, so the fist reaches about 1.3 studs from the shoulder pivot. Keep fists out of the chest (z > -0.85 in torso space is inside it). Two-handed holds on R6 only reach in front of the chest centre, so carry two-handers across the chest.
- **Pitch for others:** send the camera pitch to the server, put it on a character attribute, and have every other client turn the Neck and, while a tool is held, both shoulder C0s about the torso X axis. Both shoulders share that line, so a two-handed weapon stays in both fists.

Sources: DevForum "How to animate tools (the easiest and best way) (for melees)" (1654589) and "How to animate Tool Parts" (359484). Project code: Ruin Christmas weapon place, `ClaudeWeaponsServer.Grip` and `ClaudeWeapons.ThirdPerson`.

## The camera handoff law

Roblox's default camera does not resume from where a scripted camera stopped. It starts at its own zoom radius of 12.5 studs, so a scripted camera ending 6 studs from the subject snaps about 6.5 studs backward when `CameraType` flips to Custom. Easing beforehand doesn't help.

1. **Match the distance.** Land on `clamp(12.5, player.CameraMinZoomDistance, player.CameraMaxZoomDistance)` from the subject.
2. **Look direction carries over.** The default camera seeds its yaw and pitch from the camera's current CFrame.
3. **Write pose, Focus and FOV before flipping `CameraType`.** Later writes land on a camera the engine already owns and get overwritten next frame. A stale `camera.Focus` is a second, subtler jump.
4. **Kill spring lag before the handover.** Ease the spring output onto the exact target over the last 0.45s or so, and fade out roll and wobble with it.

Alternative: fade to black across the restore. See [[Cutscene Direction Laws]].

Related: [[Rig Seating and Animation Laws]], [[Roblox Development Golden Rules]].
