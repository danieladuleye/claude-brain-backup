---
tags: [blender, brainrot, stud-style, lesson-review, modelling, texturing]
status: active
date: 2026-12-09
source: https://www.youtube.com/watch?v=Mufdu2Y4nQY
---

# DevBlox Lab: Master Class, making Brainrots in Blender for Roblox, Part 2 (modelling + stud texture)

Spanish, 17:41. Studied from 39 contact sheets (one frame every 3 s); no captions (YouTube 429). Character: "Brainrot Casita" (a house with arms, legs, tongue, holding a "9" sign). Part 3 = rig.

## Modelling (00:00 - 08:30)
1. Reference: the 2D concept image sits in the scene; work in **front orthographic**, often **wireframe** so the drawing shows through.
2. **Trace the silhouette with cubes**: add cube, scale it to one shape in the drawing, rotate it to the drawing's angle (roof edges, arm segments, fingers are rotated cubes, not axis-aligned blocks). Irregular look = many small rotated/scaled pieces + moved vertices, never one big box per body part.
3. **Mirror modifier on X with Clipping** (left panel shows Mirror, Bisect, Clipping on): model only one side.
4. Arms = chains of cube segments bent at elbows, ending in 3 spread finger prongs. Eyes = **octagon rings** (low-vert circles). Mouth with a tooth row. Legs = thin columns with feet.
5. Rough flat-shaded result first, check from perspective, adjust.

## Texture (08:30 - 15:30)
6. UV Editing workspace, select all, **Cube Projection** (correct aspect) on the pieces.
7. Base material uses **one tiling grey/white stud image ("LightGrey.png")**: round LEGO studs with soft shading, tiled over everything at the same scale.
8. Colour with the **Ucupaint** add-on: a **Solid Color layer per part** (tan body, white/black eyes, pink cheeks, dark mouth, magenta tongue) masked to that part, stacked over the stud layer, so studs show through every colour.
9. Bake the layers to a texture: Shading shows Image Texture -> Principled BSDF -> Material Output.

## Takeaways for our builds
- Work from a reference image in ortho, not from numbers.
- Studs are **round**, subtle, grey, multiplied under colour; my square studs were wrong.
- Colour = per-part solid layers over a shared stud texture, then baked.
- Rotation and taper on every piece is what makes the shape irregular.
