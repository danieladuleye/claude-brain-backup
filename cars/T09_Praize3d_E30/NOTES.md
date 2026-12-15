# T09: Praize3d `4zMbKjwxxjo`, "Car modeling course for beginners | BMW E30 | Blender", part 1 (1:18:22)

Blueprint: BMW 3-Series Coupe E30 (1990) from the-blueprints.com, plus a folder of real photos kept open beside it (L 4320, WB 2570, W 1645, H 1380 mm).

## His method (differs from #6 and #7)
- He starts from a single **plane** on the roof in the top view, not a cube.
  - He extrudes edges outward along the blueprint lines: the windshield frame and A-pillar, then down the cowl to the hood, the fender and the front face.
  - Mirror with clipping and **Subdivision Surface** are on from the start, so the cage stays all-quad.
  - Ctrl R adds holding loops near panel edges.
  - Alt+A / Tab are used constantly to check against the blueprint; an on-screen caption says "Pls follow the shape of the blueprint".
- **Each panel is its own piece**: roof plus header plus pillars, the hood, the fender and the front face. The shut lines are real gaps between pieces.
- He checks the photos for 3D shape (the mirror, the fender crease) where the blueprint is flat.
- Part 1 ends with a mid-poly front half shell under a brown preview shader. Doors, the rear and wheels come in later parts.

## Our build (`build_e30.py`, headless, stages S1 to S5)
- A `panel()` helper makes a quad grid from a surface function f(u, v), then adds Mirror (clip), Subsurf level 2 and a thin Solidify, which is his stack.
- **S1:** the roof grid, the header rail over the windshield, A-pillar strips and the windshield glass.
- **S2:** the hood, falling toward the nose with a crown, plus a black cowl panel.
- **S3:** the front fender from the hood-edge crease down the side, with a faint bulge and a front corner that rolls in. Faces inside the wheel circle are removed, and the rim vertices are **snapped onto the true circle**, which gives a round arch. A dark liner sits inside it.
- **S4:** the black grille band with quad headlights in chrome bezels, twin kidneys with bars, a body-colour valance, the thick black bumper with its chrome strip and wraparound ends, amber indicators and a chin spoiler.
- **S5:** Estoril-ish blue paint and a wheel in the arch.
- The cage is 511 faces; with subdivision that renders as about 41k triangles. This is the mid-poly hero-asset workflow, not low-poly.

## Mistakes made and fixed
- **Mirror about an offset origin.** Objects placed with `location` and a Mirror modifier mirrored onto themselves, so the headlights and wheel showed on one side only. Bake the transform into the mesh (`me.transform`) and keep the origin at x = 0.
- **The arch rim snap caught the fender top.** A rim tolerance of 0.14 also grabbed the fender's top edge, which is only 0.12 outside the arch radius, and pulled it into a dent. A tolerance of 0.07 fixed it. Keep the snap tolerance below the gap to the next edge row.
- **The fender corner fold.** The crease must follow the hood's narrowing edge (x 0.70 → 0.66) instead of a fixed x, or it folds under the hood at the nose.
