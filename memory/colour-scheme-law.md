---
name: colour-scheme-law
description: Daniel called the meshed frontage props' colours "ugly" and the meshes "utter bs" (2026-11-05). Never pick prop colours freehand; derive them from the scene's existing palette.
metadata:
  type: feedback
---

On 2026-11-05 Daniel rejected the Codex-meshed FlyerStand, FlyerTrashcan and ReviewBoard outside the card shop. His words: "u made utter bs with the meshes and the colors are ugly. u needa learn color schemes." They were reverted to the plain part versions from `ServerStorage.CodexAssetBackup_20261104`. The rejected ones are in `ServerStorage.CodexFrontage_Rejected_20261105`.

What was wrong: saturated blue (0,122,255) bodies, a hot orange header, mint trim and navy shells, all on one small prop and unrelated to the shop's warm palette.

**Why:** a prop that ignores the scene's palette reads as amateur, and extra mesh detail doesn't fix bad colour.

**How to apply:**
- Before colouring anything, sample the colours already in the scene (walls, floor, awning, his UI) and build a small palette from them: 1 base, 1 darker shade, 1 accent.
- **This game's Lighting.ColorCorrection has Saturation = 1, which doubles saturation.** A palette that looks muted in the colour picker renders loud: cream turns yellow, oak turns orange, brick turns fire-engine red. Pre-soften every new colour halfway to its own grey (`l + (c - l) * 0.5`, with l = 0.299R + 0.587G + 0.114B), then check it in a screenshot. Never judge colour from the RGB values alone.
- Keep one accent per prop. Saturation stays at or below the surrounding build.
- Never repaint or re-mesh an existing prop he didn't ask about.
- Show a screenshot and get a yes before replacing his blockout props.
- See [[ui-design-principles]] (one hot-action colour) and [[cartoony-ui-recipe]].
