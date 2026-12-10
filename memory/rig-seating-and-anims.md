---
name: rig-seating-and-anims
description: "Three silent rig killers — bounding-box seating floats any rig carrying a prop, a GC'd Animation makes tracks play at weight 0 forever, and an R15-authored Tool.Grip lands 106 deg wrong on an R6 NPC"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 6762b646-4f54-411f-905e-df97489d1d73
  modified: 2026-08-14T13:18:47.873Z
---

Both of these fail **silently** — no error, the thing just looks wrong.

## 1. Never seat a rig by its bounding box

The archer in [[stop-the-robbers]] carried a bow that hung **0.78 studs below its feet**. Bounding-box seating rested the bow tip on the ground and left the archer visibly hovering.

Measure the **body**, not the box: walk the descendants and skip any part inside a child `Model`, `Accessory`, or `Tool` (props and hats are not feet). Fall back to the box only if nothing recognisable is found.

Put it in ONE shared module (`Modules.Footing.BottomOffset`) and point every seating call site at it — server placement, the client ghost, and the raid renderer had three copies and could disagree about the same unit's height.

## 2. Hold the Animation instance FOREVER

Straight out of Steal's `AnimConfig`, and it explains "some rigs have no animations":

> A fresh unparented `Animation` per rig gets collected at whatever moment Lua feels like. A track whose Animation dies before its content finishes streaming plays **forever at WeightCurrent 0** — `IsPlaying` true, contributing nothing.

Fix: one **module-level cached carrier per animation name**, shared by every rig, never destroyed. A dozen instances cost nothing.

**And preload every clip at boot.** Looping locomotion survives a cold play because it gets re-asserted; a **one-shot like the death collapse never gets a second Play to recover with**. That is why `KnockedOut` appeared to "not work" — no second chance.

## 3. A Tool.Grip is authored for ONE rig type — R15 grips land 106° wrong on R6

Giving an R6 NPC a Tool the player carries. Roblox builds the grip as one Motor6D:
`Part0 = arm · Part1 = Handle · C0 = arm's RightGripAttachment.CFrame · C1 = Tool.Grip`.
Copy those four lines and nothing else — but **C0 is not the same on both rigs**:

```
R15 RightHand.RightGripAttachment = (0, -0.150, 0) · Rx(-90°)
R6  Right Arm.RightGripAttachment = (0, -0.833, 0) · identity
```

Players are R15, so `Tool.Grip` is authored against a frame carrying that quarter-turn. Hang it off an R6 arm using that arm's own attachment and the missing rotation shows up as the weapon lying across the fist. Fix: **R6 attachment's POSITION with the R15 attachment's ROTATION** —
`C0 = CFrame.new(att.Position) * CFrame.Angles(-math.pi/2, 0, 0)`. Measured 106.5° → 0.0°.
Steal's hand-authored `Hammerman.HammerJoint` C0 carries this exact `Rx(-90°)` — independent corroboration.

**Never scale the weapon to an "arm ratio"** — that desyncs Grip's offset from the handle it was authored against. `Model:GetScale()` reports scaling *applied*, not absolute size, so it is the wrong number anyway.

### The testing trap that cost 4 attempts
I judged the grip on a rig with **no animation playing**, so the arm hung in its default pose and I kept "fixing" offsets. `HammerIdle` poses the arm completely differently. **Always play the idle clip before judging a grip.** And compare in the HAND'S frame (`hand.CFrame:ToObjectSpace(handle.CFrame)`), which is rig-type independent, rather than world space.

Pick the weapon by how it *sits*, not by name: the Sledgehammer (4.50 studs) overshot the body at every angle; the player's Hammer (3.03) sat clean in the same pose.

## Priorities (R6, AnimationController rigs)
`Idle/BowIdle = Core` · `Walk/Run/ZombieWalk = Movement` · `Punch/BowShoot = Action` · `Hurt* = Action2` · `KnockedOut = Action4`.
A collapse at the same priority as the punches means the body keeps throwing hooks while it falls over.

Also: **stop the action clip when the action ends.** A punch clip outlives the punch — kill the target and the fist keeps swinging while the body walks to the next one, which reads exactly like punching thin air from across the pad (measured: still swinging 8.5 studs away).

## Related
Root-only anchoring still applies — anchoring every part freezes the Motor6D chain and gives a dead T-pose. See [[stop-the-robbers]].
