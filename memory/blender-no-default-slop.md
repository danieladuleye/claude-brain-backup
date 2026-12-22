---
name: blender-no-default-slop
description: Daniel's rule for Blender models - real texturing and shading, no flat default Principled colours, no bevel-everything, and iterate until it matches the tutorial
metadata:
  type: feedback
---
Daniel called the L08 well "AI slop" (2026-12-17) because it was flat Principled BSDF colours and bevels on every edge.

**Rule:** every model is properly textured and shaded, and matched to the tutorial through several iterations.

- **No flat Principled colours.**
  - Shade the way the tutorial does: texture painting, procedural textures, colour variation, AO/edge wear, gradients.
  - If the tutorial doesn't cover shading, find its follow-up part or another tutorial that does.
- **Don't bevel everything.** Bevel only what the tutorial bevels, at its value.
- **Iterate until it matches.** Compare renders against the tutorial several times and fix the biggest difference each round. One pass plus a C+ grade is not done.
- **Lighting and the view transform are part of the look.** Match them too.

**Why:** default-Blender looks read as generic AI output, and Daniel wants polished, accurate game assets.

**How to apply:** before calling any lesson done, check that it has real materials (not just a Base Color), that bevels follow the tutorial, and that it went through at least three compare-and-fix rounds against its refs. Related: [[ui-track-direction]].

**More from Daniel (2026-12-17):**
- On every iteration, tear down hard why the model is bad, then fix it, and keep iterating.
- Learn every Blender technique a tutorial mentions, even in passing.
- **Keep everything in ONE .blend file** (`blender_basics/lessons.blend`), with one collection per lesson, named and organised. Don't make a separate file per lesson. Each lesson's script builds into its own collection in that shared file.
