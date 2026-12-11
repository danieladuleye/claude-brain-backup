---
name: hand-drawn-means-mouse
description: "When Daniel says \"hand drawn\" in Krita he means drawing stroke by stroke with the mouse via computer use, not generating shapes with code"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 735b06db-6000-4ff6-acf2-51c567473960
  modified: 2026-12-11T00:08:27.305Z
---

"Hand drawn" = take control of the screen and draw progressively with the mouse in Krita (left_mouse_down, mouse_move, left_mouse_up per stroke), frame by frame, with the reference open for proportions. Code-generated ink_stroke/draw_shapes output counts as "maths" and gets rejected.

**Why:** 2026-12-10. Every code-built drawing (stickmen, sorcerer, hands) was called trash; he said "not everything can be done with math".

**How to apply:**
- Krita setup: new doc, view fit, map canvas to screen coords from a screenshot, and set the brush with user_tool_state.
- Per frame: animation_set twice plus a blank keyframe, then one computer_batch of strokes.
- Construction goes on its own layer.
- First result (stick_walk_run_skid): "good job" but "doesn't feel real". It needs more in-between frames, 24fps, a bigger figure and a gradual walk-to-run build-up.

Related: [[animation-quality-gate]], [[learning-backlog]].
