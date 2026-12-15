# T07: Enpix `6r7GbenoMro`, "How to Model a Car in Blender - Beginner Step-by-Step" (23:34)

This is episode 1 of the paid Enpix "Low Poly BMW M3" course. The free episode only builds the **front quarter**: the hood, the front fender with its wheel arch, and the front bumper.

## The method (from the transcript and frames)
- Start from a cube, merge it to one vertex (M at center), place that on the hood in the side view and slide it onto the centre line in the top view.
- Extrude vertex by vertex along the blueprint lines. Match each new vertex in the top view, then the front view; the side view then matches by itself.
- Fill rows of 4 vertices with F, and add loop cuts (Shift R) for extra rows.
- Add a Mirror modifier on X with **clipping**, so the edges extruded to the centre snap onto it.
- Hood creases: hide a vertex (H), loop cut, merge two vertices at last (M), then slide (G G) onto the blueprint line. This leaves a **triangle, which is fine for low poly** (no subdivision).
- Hood centre detail: inset the two centre faces (I), make the edge the active element, set the pivot to the active element, then scale on Z (S Z) to drop the panel.
- Wheel arch: a **10-vertex circle** aligned to the view and rotated so two vertices sit level. Delete the bottom vertices, select the rest with L, then turn off the mirror toggle to drag the arch off the centre line.
- LoopTools Space evens out the arch points.
- He keeps the poly count deliberately low and accepts triangles: a quad fill there was undone because "we'll lose that low poly look".
- The object is renamed **"Paint"**, since every part in it gets the body colour.

## Our build (`build_m3_front.py`, headless, stages S1 to S5)
- **S1 hood base:** ribs across the hood to the shut line, mirrored with clipping.
- **S2 hood details:** twin power-dome ridges, plus the centre panel inset and dropped.
- **S3 fender:** a side panel filled from the 10-vertex arch up to the shoulder, with the fender crest raised and flared over the wheel.
- **S4 bumper:** three rows down the nose, bulging forward in plan, with the nose corners rounded back. Inset regions make:
  - one slim headlight band per side
  - tall twin kidneys (the inset `use_boundary` on the mirror seam gives the centre bar)
  - side intakes and a lower grille
  - a wheel-well liner
- **S5 presentation (ours):** Isle-of-Man-style green paint, dark trim, and a 16-sided tyre with a rim in the arch.

The mesh is 111 vertices and 92 faces per half (184 mirrored), with no bevels and flat shading.

No blueprints come with the free episode, so the proportions are taken from the real G80 M3 (wheelbase 2.86 m, width 1.90 m, front overhang about 0.88 m, wheel radius about 0.34 m).

## Mistake made and fixed
The first S4 insetted each grid cell on its own, so the headlights and grilles came out as little windows. **Inset the whole region of a feature at once** (`inset_region`, not `inset_individual`). That gives one headlight band and one kidney per side.
