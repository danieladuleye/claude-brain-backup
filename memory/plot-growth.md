---
name: plot-growth
description: "Split a Slime: plots are now permanently 1.25x bigger (authored edit, 2026-08-15). Runtime capacity-driven growth was built and SCRAPPED -- do not rebuild it."
metadata: 
  node_type: memory
  type: project
  originSessionId: e17e4887-4232-4191-bb74-6d22f810d0be
  modified: 2026-08-15T22:34:13.860Z
---

## WHAT SHIPPED: plots are 1.25x bigger, permanently

An **authored edit-mode change**, no runtime code. Every plot Model was `ScaleTo`'d to a true 1.25x geometric increase. See [[split-slimes]], [[split-slimes-handoff]].

- **`Model:ScaleTo` is ABSOLUTE, not relative.** The plots were already authored at `Model.Scale` **1.1307**, so `ScaleTo(1.25)` only grew them 1.106x. A true 1.25x needed **`ScaleTo(1.4134)`** = `1.1307 * 1.25`. Always derive from the current scale, never pass the multiplier.
- Pad **90.7 x 106.7 -> 113.4 x 133.4**. Uniform scale means proportions are exact: deck/pad width ratio 1.0000, podium local-Z fraction 1.4637 vs 1.4635 authored.
- **Fits ~380 slimes** at the minimum spacing SplitService enforces, up from ~240. The authored cap of 275 went from **114% packed (impossible) to 72% (dense but workable)**. `CapacityHardCap` is still 600 = 158%, which remains a balance call for Eriol.
- **5 decor models had to move** (`MapAccents.GapCluster1/2/5/6` Rock and Bush): pushed radially outward from the map centre until clear. Everything else fitted. Clearances after: plot-to-plot 5.5 studs, plot-to-decor 0.
- **Loading-screen camera markers were re-framed** -- their offsets are absolute studs, so they had to be scaled by 1.25 too or the shot sits too close.

**Headroom if more is ever wanted:** neighbouring plots allow up to **1.60x**; decor is the only other limit, and the count of models needing to move climbs fast (1.25x = 5 models, 1.30x = 11, 1.35x = 19, 1.40x = 27).

**Why this beat the runtime version:** a uniform authored scale has no physics, no caches to invalidate, and no proportion mismatch. Everything that reads geometry at runtime picks it up for free -- `SlimeQuery.podiumZone` derives from the podium's bounding box, `AutomationController` measures the Auto buttons' housing from real parts, and every clamp reads `pad.Size` live.

## SCRAPPED: capacity-driven runtime growth (`PlotSizeService`)

Built then **abandoned at Eriol's call**; module deleted and off the boot list. **Do not rebuild without asking.** It kept producing visual breakage, and every failure is worth remembering:

- **Plots are ROTATED** (six facing the ring centre, yaw 0/60/120/180/-120/-60). All maths must go through `pad.CFrame:PointToObjectSpace`; world axes are right on Plot4 and wrong on the other five.
- **`RaidGoal` is the deck**, not just the objective -- a Rust slab exactly the pad's width that the podium and stall stand on. Miss it and it stops spanning the yard.
- **Rebuilt positions must carry HEIGHT.** From (localX, depth) alone everything lands on the anchor plane: the stall's pivot sits +5.51 studs up, so it sank into the deck.
- **THE MERCHANT RIG IS THE TRAP.** `Food.Rig` has an anchored HumanoidRootPart but **8 unanchored parts, a Humanoid, and CanCollide on Torso and Head**. A tweened move republishes the pivot ~60 times over 0.9s and physics runs between every one -- the Humanoid slides, catches on its own stall, and walks off. ONE `PivotTo` is fine; sixty are not. Anchor the loose parts for the duration and restore their flags after.
- **Grow wide, not long** was the shape answer: uniform growth turned the yard into a corridor and, swept against all 1345 world parts, did not even fit past ~1.2x depth.
