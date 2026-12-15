---
name: car-modelling-recipe
description: "how to make Roblox traffic cars that read as real cars (Blender script at Assets\\03 Blender and 3D\\Cars\\v2), and the two mistakes that made the first one look like a toy box"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 45465b72-f902-4c96-82e6-ad03a8b5644c
  modified: 2026-11-06T15:00:37.361Z
---

Daniel rejected my first car on 2026-11-06 ("take inspo from actual cars irl"). It was a bevelled box with a box cabin on top. v2 was accepted for the roundabout in My Soccer Card Empire.

**Why:** a car only reads as real from its proportions and its glasshouse, not from extra detail.

**How to apply:**
- Start from real numbers (Corolla, Golf, RAV4: length, width, height, wheelbase, tyre size). Keep the real height and width at avatar scale (~2.86 studs per metre), squash the length to ~0.73x, make the wheels ~10% bigger, and keep the wheelbase at ~60% of the length.
- Lower body: extrude a convex side profile (sloped nose, hood rising to the cowl, trunk deck), then bevel it. The glasshouse is a separate glass profile with tumblehome (narrower at the roof).
- Paint the roof and pillars as a skin over the glass: copy the glass, push it out along the normals and boolean-intersect. A-pillars need a slab laid along the windscreen rake, or they eat the front door window.
- Lights, grille and cladding are skins of the body made the same way, so they wrap the corners like real ones.
- **Wheel-well cutters only bite the outer ~0.85 studs of each side.** A full-width cylinder cuts the car in half and leaves a floating nose block.
- Hood height at the axle must clear the arch top (R + 0.12) by at least 0.1.
- Each car is separate meshes (Body, Glass, Trim, Headlights, Taillights, Tire, Hub), because a MeshPart has one colour. The pivot sits at ground level (Root PivotOffset -0.1). Wheels go in their own models with an `Offset` attribute; see [[client-scaleto-streaming-law]] for why the client poses them.

**2026-12-14:** Daniel judged all 4 of Antigravity's tutorial cars (`car_1to1.blend`: MK SUV, Mustang Boss, Porsche 992, CG Geek hotrod) "ass". He wants them redone, but only after he judges my tutorial #5 (Enpix Mustang hood, `fbgJKel2i0E`). Don't reuse Antigravity's scripts.

**Blueprint overlay check (learned on T06 Ferrari 308, 2026-12-14):** take a frame of the tutorial video that shows the full blueprint, crop the side and top views, and get px/m from the known length (check it against the wheelbase). Read the key loops off a grid, then render ortho views at the same px/m and lighten-blend them over the crop. Guessed numbers gave a slab; measured ones landed on the lines first try. Measure before you shape.

**Detail only as far as the tutorial goes (Daniel, 2026-12-14):** if a video stops at the basic shape, stop there. Most tutorials are split into parts, so find the later parts of the series and follow those for the detailing, rather than inventing details. When a series does detail the car, finish it to the level of the video's final render. That means glass/trim zones as per-face materials on the body; bumpers and rub strips as bevelled curves; lights, vents, plate and panel gaps as patches shrink-wrapped onto the body by ray casts (`ob.evaluated_get(dg).ray_cast`); real 5-spoke wheels; half-cylinder arch liners; a white-studio EEVEE render. Template: `Cars\T06_SevenGrayCubes_Ferrari308\build_308_full.py`. Building headless works fine (`blender --background --python`).

Related: [[modelling-scope-and-joins]].
