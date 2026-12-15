---
name: pet-rebuild-rejected-2026-12-15
description: Daniel called the 2026-12-15 fennec/platypus rebuilds and walk/idle redo "ass" - I skipped the mandatory study procedure again
metadata:
  type: feedback
---

On 2026-12-15 I replaced Antigravity's templated pet walks/idles (gaitlib, walk_fix folder) and rebuilt the fennec + platypus from memory in ~one pass each. Daniel's verdict: "what u made was ass".

**Why:** I skipped [[pack-pet-design-rules]] procedure (real photos -> stylised refs -> close-up renders of the closest PACK animal parts -> written design file -> build). The fennec was boxes placed by guess and only judged from far away; procedural sine idles/walks were judged from tiny contact sheets, not playback. Same failure as [[animation-quality-gate]].

**How to apply:** for any pet, start from the closest pack animal's actual geometry (e.g. the pack kitsune for any fox), render it close-up next to mine from front + 3/4 at every iteration, and only show work that holds up at close range. One animal done properly beats twenty done fast.

## What fixed it (fennec v4, same day)
- **Pick the closest pack animal by BUILD, not by species family.** A fennec is a slim small animal, so it goes on the pack CAT. I had used the wolf, which is chunky with a ruff, and the result read as a bulldog-rabbit. Measure that animal's parts with `walk_fix/parts_dump.py` and copy its piece constructions (head box, eye boxes, tilted cheek pads, ⊥ mouth, hex paws).
- **Pack paint is FLAT per face:** each face gets one tone (tops lighter, undersides darker) plus a thin light rim. The Cycles AO/gradient "painted" mode makes blotches. Use `pack_tone` (per-face normal tone written into partcol), then `uv_and_paint(painted="flat", rim=True)`, as in `fennec_v4_build.py`.
- **The signature part must read in the silhouette:** fennec ears are WIDE triangles splayed in a V and yawed outward, not tall narrow blades.
- The design file is `walk_fix/FENNEC_DESIGN.md`, and it worked as the template.
