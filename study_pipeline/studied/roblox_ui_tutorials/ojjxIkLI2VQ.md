STUDIED 2026-12-14
# Sci-Fi / Cyberpunk Modular Inventory Slots & XP Bar in Figma: white parts, star grid, and chamfer tab
13:07 (786.5s) long, 60 fps. Silent frame-by-frame Figma speed-build authoring tintable cyberpunk inventory slot borders, background star grids, and a glowing `95/100 XP` bar.

## What the frames show
- **0:00–0:08 (Modular pure-white card components):** starts from white base square (`0:00.0`), builds a chamfered striped diagonal corner tab (`02:14.3`), creates double-cut rounded border frames notched with 4-point sparkles (`04:28.6`), tiles a subtle 4-point **star pattern matrix** (`06:42.9`), and pairs it with a radial-vignette inner glow mask (`08:57.3`).
- **11:11 (Assembled color variants + `95/100 XP` progress bar):** tints the white slot components into glowing blue/teal card tiers alongside a dark-outlined magenta-to-purple gradient **`95/100 XP`** bar (`11:11.6`).

## Technique (my words)
1. **Design Figma card borders and clipped grid/star patterns in pure white first (`#FFFFFF` frame + stroke + notch accents):** export once and recolor across Common/Rare/Mythic item tiers in Studio via `ImageColor3`.
2. **Break square slot silhouettes with a top-left slanted striped corner tab (`02:14.3`) and small center-bottom diamond/star notches (`08:57.3`):** instantly reads "sci-fi / cyber game UI" instead of generic rounded boxes.

## What I take / fix
- **Slanted striped top-edge tab + double-cut neon frame + subtle star-grid fill** is an easy modular Figma component set for futuristic/mech/simulator item cards.
- Export white pattern/border layers cleanly at 2x so `UIGradient` + `SliceCenter` / `UIAspectRatioConstraint` stay sharp.
