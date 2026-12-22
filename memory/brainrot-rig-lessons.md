---
name: brainrot-rig-lessons
description: Approved way to rig/animate traced brainrots (2026-12-17) and the issues Daniel flagged that must never recur
metadata:
  type: feedback
---

Daniel APPROVED Tatatatasahur (kettle), Chimpanzinibananini (chimp top on banana), Ballerinacappuccina (cup-headed ballerina) on 2026-12-17. Method: `pack_traces/brbuild.py` + one hand-written spec per character in `pack_traces/brainrots/<Code>.py` (hand bones at measured joints, OWNER rules per whole island, LEGS/CUTS for knees, creative walk_sig + acted idle keys/idle_fx). Legless body plans use build_rig (LEGS={}).

Issues he flagged — check every character for these before showing:
- **Feet must visibly lift** in the walk (use `lift_legs`, check a SIDE/low view). Ice-skating feet = bad.
- **Whole foot moves as one**: shoe + sole must stay together. `fix_paws` (auto in brbuild) moves shin islands near the paw top onto the paw. Check a LOW close view of the feet in walk.
- **Overlapping plates (banana peels, skirts, petals, hair layers) only get small rotations** (≤ ~7°), neighbours moving together; big swings open gaps and look like parts coming off.
- Seam metric = per touching island pair, closest contact; keep < 0.05. Shoulders/hips: put the bone head at the ring where the limb meets the body or the limb detaches.
- Always render idle + walk strips at 3/4 AND low/side view and actually look at feet, hands and overlapping layers.

**Why:** the generic auto-rig (one bone per island, random wiggles) was called trash — parts flying everywhere. **How to apply:** every remaining brainrot one by one with this method; see [[cross-check-before-doing]].

## Cyclists / feet on pedals (Daniel flagged 2026-12-17)
- Feet must ride the pedals in sync: brlib `pedal_legs` 2-bone IK + an ANKLE bone (KNEES shin->foot) that keeps the long pack foot level. Without the ankle the foot tilts with the shin and the toes swing a big arc ("pedals faster than legs").
- Sole sits ON TOP of the pedal (foot_up = ankle height + pedal half-height), never clipping through it. Check side view.
- Fliers: `hover` key in WALK/IDLE (brlib hover_root) instead of ground lock, or banks bob the whole plane.
- PENDING (Daniel 2026-12-17, parked): the Chicleteira riders' soles still sit on the UNDERSIDE of the pedal blocks (a plate shows on top of the foot). Look at the pedal mesh close-up first, find its real top face, then pin the sole there. Don't guess from bbox max-y.
- Raised arms: once an arm is pitched past horizontal, the roll sign that moves the hand INWARD flips (R: -roll, L: +roll). Always check hand-to-face/hat poses from the front.
