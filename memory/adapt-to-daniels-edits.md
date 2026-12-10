---
name: adapt-to-daniels-edits
description: "Unexplained changes in Edit mode during a build are Daniel's own, on purpose. Adapt scripts to them, don't undo them or treat them as bugs."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 463bd2dd-8812-41e5-8dbf-330b2f28fb0b
  modified: 2026-11-01T08:32:40.309Z
---

If something changes in Edit mode that I didn't do (a frame regrouped, a part moved, a value changed), Daniel did it to his liking. Adapt my scripts to the new structure and keep working. Never revert it or ask about it.

**Why:** said 2026-11-01 ("if u see any random changes in edit mode js know it was me ... u js adapt to my changes") right after he grouped `HUD.Cash` and `RatingRow` into a `Stats` frame and it stalled `HudClient`.

**How to apply:** re-read the live hierarchy before relying on an old path, especially after an infinite-yield warning. Related: [[be-the-captain]], [[card-shop-rework-handoff]].
