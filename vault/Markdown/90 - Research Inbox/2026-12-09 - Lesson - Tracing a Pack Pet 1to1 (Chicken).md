---
tags: [blender, pets, low-poly, reverse-engineering, lesson-review]
status: active
date: 2026-12-09
---

# Tracing a cartoon pet 1:1 (Animalchicken1 from the Roblox animal pack)

Files: `C:\Users\Eriol\Videos\brainrot_reverse_engineer\brainrot_study.blend` (objects `Animalchicken1` = original, `CK_Traced` = mine), build script `scratchpad\chicken_v2.py`, comparison sheets `Videos\Brainrot Modelling Tutorials\chicken_trace\angles\p1..p4_sheet_*.png`.

## Method that worked
1. Render the original orthographic front/back/side/top at a known scale (200 px = 1 m), trace each part from those.
2. Overlay my trace on the original (original in wireframe) in front and side ortho.
3. **Measure**, not eyeball: distance from every original vertex to my surface and back (BVH nearest). Fix the worst spots, repeat.
4. **Render 6 angles side by side** (high front, 3/4 front, high side, 3/4 back, from below, low front). Front-only checks hide wrong feet, gaps and missing layers.
5. Read the original's own pieces in any area that still differs (it is 140 separate face planes).

Result: mean error 0.029 -> 0.0016, max 0.24 -> 0.014 over 6 passes.

## How these cute pack pets are actually built (things I got wrong first)
- **Body = two overlapping shells**: an inner chamfered profile (narrower, sticks out front/back/top/bottom) and an outer profile 0.07 smaller but wider (sticks out at the sides). The overlap makes the stepped "trim" edge. Not one slab.
- **Parts are sunk into each other**: beak, eye whites, pupils, legs and tail all start well inside the head/body. Rigging-safe: no gaps when a part rotates.
- **Wing = wedge touching the body**: thin sharp top edge, thick bottom, chamfered outline, inner face flush on the body (X 0.58). A gap here breaks once rigged.
- **Feet = centre toe + two side toes splayed in a V + back bar**, not a flat T.
- **Wattle = hexagonal prism** reaching from under the beak to below the head, not a hanging plate.
- **Chamfers** on 2 body corners (back-top, front-bottom), the same chamfer on the wing and the side shell.
- **Texture**: 256 px atlas of flat tone per face (whites with slight warm/cool shifts, darker undersides, flat orange/red). No painted detail.
