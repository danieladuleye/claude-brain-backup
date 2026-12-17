# L08: Grant Abbitt, low-poly well, part 1 (OlnkGCdtGEw, Blender 2.8)

**Result:** `build_well.py` builds his part 1.
- **Stone ring:**
  - Bricks start as a 2 m cube with a 0.131 bevel and are stretched to 2, 3 and 4 m, with a loop cut about every metre.
  - Four rows of [2, 3, 4] make a strip, bent into a ring with Simple Deform (Bend, Z, 360) and applied. The ring measures **13.8 × 13.8 × 2 m, exactly his N-panel value.**
  - Four courses are stacked with an inward step, a rotation so the joints don't line up, and a wider lip on top.
  - Per-brick roughness and colour variation stand in for his proportional editing.
- **Wooden frame:** posts with the 0.118 bevel (scale applied first, as he does), a top beam with upturned ends, a windlass, knee braces, a crank and a rope.
- Also included: his sand disc and stone and wood colours, for comparison only, since part 2 adds them.
- The comparison is `out/cmp.png`, against his finished turntable, roof included.
- blender-asset-qa (game profile) passes. Two warnings are accepted:
  - Hidden back-to-back faces where courses touch. These are contact faces; delete them when making the Roblox version.
  - An unused material slot on one course.
- 4,304 tris for the ring plus frame. His Roblox note says to aim for 2–3k, so decimate or merge courses before exporting.

**Grade: C+ for part 1.**
- Matches him: the ring construction and size, the course stepping, the frame layout.
- Off: his frame proportions are judged by eye from frames (his part-1 frame is a timelapse). My stones are brighter and bluer than his greyer, mixed ones.
- Not done: the roof (his part 2).

**Lessons:**
- **The bend trick:** model a straight strip, then Simple Deform → Bend 360 about the origin. The ring circumference equals the strip length (36.8 m gives 13.8 m across). Reuse this for fences, walls and towers.
- **Every brick needs loop cuts about every metre before the bend,** or it bends into flat straight segments.
- **Randomise a stacked structure only downward.** A brick raised by the roughness pass floated off the course below. Overlap the courses slightly (1.88 m spacing for 2 m bricks), the way hand-stacked work does.
- **Choosing the view transform:** Filmic washed out colours sampled from his render. Colours sampled from a render need **Standard** to come back right. Filmic or AgX only make sense when the base colours were entered as he typed them.

## v2 (rounds 2–11), rebuilt from Grant's parts 2 and 3
- His shading: plain Principled shader, 2–5 shades per material assigned per brick and tile, no bevels on the wood. Lighting: city HDRI 0.8, warm key sun 2.0, blue fill sun 0.4, EEVEE AO and soft shadows, Filmic, transparent film.
- **Lessons learned:**
  - **Placing roof tiles:** compute every vertex directly as (distance down the slope, thickness) → world position. Stacked rotation matrices produced a flat wall of tiles.
  - **Gloss washes out colour:** a bright HDRI reflecting off roughness-0.6 faces turned the red tiles pale pink, so darkening the base colour barely helped. Roughness 0.9 with specular 0.15 fixed it. Diagnose with a pixel probe across rounds before changing the colour again.
- **Grade: C+ → B-.** What's still wrong: the ring sits forward of the posts, the frame is cleaner than his, and at 7k tris it's over the Roblox 2–3k budget.
