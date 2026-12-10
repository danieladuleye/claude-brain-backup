---
name: animation-quality-gate
description: "R6/rig animations must be hand-keyed from key poses against a real reference and reviewed as playback; sine-wave procedural anims were rejected as \"trash\" (2026-12-10)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e392b986-a88f-4781-92a7-e35ea23a36a7
  modified: 2026-12-10T16:19:16.040Z
---

Daniel called my first R6 idle/walk/run/jump (procedural sine formulas, checked only by foot-contact numbers and one side-view strip) "worse than a child could make" and "not intentional".

**Why:** I skipped the reference study again and my "error scan" only measured ground contact, not whether it looks good. The walk tutorials say: key poses first (contact, down, passing, up), then in-betweens. R6 walks fake the knee lift by moving the leg up at passing, not just rotating it. Use linear easing for realistic motion and pull the default Roblox R6 anims as a measurable reference.

**How to apply:**
- Before animating any rig, pull a reference (for R6, the default Roblox animations) and write down its poses and timing.
- Key the poses by hand.
- Render a playback video and compare it side by side with the reference before showing Daniel.
- Numbers like foot contact are a floor, not a pass.

See [[study-before-building]], [[pack-pet-design-rules]].
