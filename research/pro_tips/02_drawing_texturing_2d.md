---
tags: [pro-tips, drawing, painting, texturing, stylized]
status: findings
date: 2026-12-15
---
# Drawing, painting and stylized texturing: pro workflow

## Painting fundamentals (concept artists)
- **Values before colour.** Block the big masses in 2–4 values first (Notan), then add detail. 3 values gives a bold look; 5 is more forgiving ([Creative Bloq: values not colour](https://www.creativebloq.com/art/digital-art/why-focusing-on-values-not-colour-makes-better-digital-art)).
- **Check by greyscale.** Toggle a black-and-white view layer (a saturation 0 adjustment). If it doesn't read in grey, colour won't save it.
- **Silhouette first.** One flat colour to start, with each silhouette on its own layer over a neutral grey background. Redraw a shape many times to find the best design.
- **Shape language:** circles read friendly, squares sturdy, triangles dangerous or dynamic. Vary shape sizes and edge angles; repeated parallel shapes look dull.
- **Edge hierarchy:** hard edges on hard materials and focal points, lost edges elsewhere. Use soft edges for depth and to separate planes.
- **Limited palette.** Pick 3–5 hues per piece; it's faster and more cohesive ([15 concept art skills](https://www.creativebloq.com/features/15-concept-art-skills-to-power-up-your-illustration)).
- **Thumbnails:** many small, fast value thumbnails, then pick one and scale it up.
- **Light logic:** warm light means cool shadows and vice versa. Our pet painted textures already do this, and it is the one colour-temperature rule every painter repeats.

## Stylized hand-painted texturing (WoW/Blizzard-like)
Stack, in order:
1. **Bake helper maps:** AO, curvature, and a top-down gradient from the world-space normal (green channel). Hand-painted models are lit top-down: light on top, darker toward the bottom ([WoW diorama](https://80.lv/articles/002mrs-crafting-a-wow-diorama-textures-painting-lighting)).
2. **Value base:** mid grey around 0.7, a dark layer around 0.15 masked by AO set to multiply ([D4 fan-art texturing](https://80.lv/articles/texturing-of-diablo-iv-s-sorceress-fan-art-with-a-hand-painted-style)).
3. **Gradient map** over the value result. This adds hue that shifts with value, so shadows can be purple and highlights warm ([Curious Fox](https://sketchfab.com/blogs/community/art-spotlight-curious-fox)).
4. **Fake the brushstroke variation** that procedural work lacks: tile a stroke texture and run it through the gradient map ([procedural hand-painted pipeline](https://gamedeveloper.com/art/procedural-texturing-for-hand-painted-stylized-character-pipelines)).
5. **Paint by hand last:** edge highlights on the curvature, strokes on form changes, wear at corners.
6. **One flat colour per material ID** (gold trim gets one exact gold) keeps the set consistent.
- Optimise: use gradient maps for the first pass, then a final paint-over in Krita or Photoshop ([optimization of stylized assets](https://80.lv/articles/optimization-of-stylized-game-assets)).
- **Gradient texturing in Blender:** UVs laid onto a palette or gradient strip (trim sheets) give tiny textures and consistent colour ([80.lv gradient texturing](https://80.lv/articles/elevating-gradient-texturing-to-a-standard-workflow-in-blender)). This fits Roblox well, since one small texture covers a whole kit.

## What Claude can check numerically
- Greyscale value histogram: does it use the full range, and is the focal area the highest contrast?
- Palette count and share (`look.py`), and hue drift across the value range.
- Top-down gradient: mean brightness should decrease from top to bottom in UV/world space.
- Texel density consistency (kit_check).
