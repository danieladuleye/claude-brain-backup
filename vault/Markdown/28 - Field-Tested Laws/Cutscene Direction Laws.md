---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (cutscene-direction-laws)
---

# Cutscene Direction Laws

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

Built a seven-move block cutscene (2026-08-31, "Place1") entirely client-side. What
the build actually taught, in order of how much time each one cost:

**A cutscene camera orbits all the way around, so the sun cannot be your key light.**
First pass used ClockTime 17.4 with Ambient (22,26,40). The wide shots looked great and
then one stage came back as a *literally black frame* - the camera had swung to the
unlit side of the geometry. Nothing was broken. Fix: high sun + generous ambient
(ClockTime 14.4, Ambient 84,92,118, OutdoorAmbient 112,122,152). Flat and
angle-independent beats pretty-from-one-angle. Check every stage from its own angle
before blaming the code.

**One motion system for every stage: goal + exponential smoothing.**
Each cube carries `cf`, `goal`, `speed`; every frame `cf = cf:Lerp(goal, 1 - math.exp(-speed*dt))`.
Frame-rate independent, and stages only ever *set goals* - so transitions between
completely different formations blend for free with no tweening code. Stagger with a
per-cube `delay` gate. High speed reads as a slam, low speed as a magnet.

**Free-flying debris needs drag or it leaves the frame.**
Ballistic velocity alone put the burst 300 studs out and it read as scattered specks.
Adding `vel *= (1 - 1.15*dt)` bounds travel at roughly `v0/k`, which makes the blast
radius something you can actually dial in. Tune to your camera distance, not to what
feels physical.

**Never put a Neon cube inside a glyph.** Accent cubes falling inside the letters of the
word bloomed over the shapes and made it unreadable. Accents belong on the chrome (the
rails, the frame), never on the content - same rule as [[UI Design Principles]].

**Ring tunnels: gap size, not ring count.** 12 cubes at radius 24 reads as scatter; 18 at
radius 25 reads as a ring you fly through. Keep the gap between 4-stud cubes under
~9 studs (circumference / count).

**Verifying a 45s timeline over MCP needs a stage-jump hook.** Round trips are slower
than the stages, so a linear run is unwatchable - you get one random frame. Add a
temporary `_G.CutsceneJump(n)` plus a hold flag that blocks stage advancement, inspect
each move, then strip both. Watch out: the hook returns early if the cutscene has not
started yet, and jumping when the timeline already ended silently does nothing - check
the return value, don't assume.

Handoff back to the player follows the law in `loading-screen-port`: fade to black
*across* the `CameraType = Custom` restore, because the engine snaps to its own zoom.
Two RenderStepped waits, then fade up, and the snap is invisible.

