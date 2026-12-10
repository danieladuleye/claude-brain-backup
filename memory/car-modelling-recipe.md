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

Related: [[modelling-scope-and-joins]].
