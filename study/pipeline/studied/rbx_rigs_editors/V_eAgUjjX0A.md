STUDIED 2026-12-14
# Smoothing sharp turns in Moon Animator with `M` (Before vs After flip demo)
0:17 long, 30 fps. Micro-tutorial demonstrating Moon Animator's `M` smoothing key on a 3-keyframe backflip.

## What the frames show
- **0:00–0:02.5:** shows a stiff 3-keyframe jump/backflip where the character moves in straight, sharp-cornered segments.
- **0:03.0–0:06.0:** opens Moon Animator, selects the **middle keyframe** (`0:03.5`), and presses **`M`** (`0:05.0`, `"And Click M"`), which automatically inserts/adjusts intermediate smoothing keys around the midpoint.
- **0:07.0–0:11.0:** plays back the smoothed flip (**`"Now all the sharp turns are removed"`**); note at `0:09.5` says you can select both keyframes and press `M` again for extra smoothness.
- **0:11.5–0:16.5 (`Before` vs `After`):** side-by-side split showing the rigid angular `Before` flip vs the round, continuous arc of the `After` flip.

## Technique (my words)
1. **Select middle keyframe(s) -> press `M` in Moon Animator:** removes jerky linear V-turns between 3 keyframes in one keystroke (can be repeated 2–3x for camera paths or aerial flips).

## What I take / fix
- **`M` smoothing works on rig limbs/CFrame just like cameras**, turning blocky 3-key flips and leaps into continuous arcs in seconds.
