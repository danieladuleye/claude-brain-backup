---
name: custom-materials-and-blockouts
description: "Daniel 2026-11-13: never Roblox's built-in material textures and not the stud set either; make each game its own MaterialVariants. Blockouts before art, lighting copied from Card Empire."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 09075e05-e978-4b9e-b1fc-73fd4c6fd67f
  modified: 2026-11-13T18:17:43.745Z
---

Daniel, 2026-11-13, on the Open All the Presents places ([[open-all-the-presents]]):

- "didn't i teach u to never use innate roblox material textures? create ur own material variants and use them instead." I had used Snow, Brick, WoodPlanks, Slate.
- When I then copied Universal / Studs / Weld / Inlet over from Card Empire: "i didnt now say use weld universal or inset or fucking studs. make ur own custom ones... u made a lot of custom textures in card empire". So the stud set does not count as custom either, unless he asks for studs.
- "build just blockouts for now" and "make only present assets the present": while a game is unproven, the world is plain blocks and only the hero object gets a real model. He called my tree, candy cane and snow heap models "genuine trash".
- "copy over the lighting exactly from card empire" (place 118739277643069, "My Soccer Card Empire"). This replaces the on-hold note in [[new-place-lighting]] for this game.

**Why:** stock materials and my quick prop models are what make a place look AI-made to him. Card Empire is the look he accepts.

**How to apply:** for a new game, generate tileable near-white textures (so `Part.Color` tints them), upload as Decals, read the image id off the loaded Decal, and make `MaterialVariant`s with `BaseMaterial = Plastic`, named for the game (Card Empire: `Shop*`; presents: `PresentSnow`, `PresentPlanks`, `PresentBrick`, `PresentCarpet`, `PresentWall`). Script: `Presents Game\textures.py` draws on a 3x3 canvas and crops the middle so blur wraps. Lighting: export Card Empire's Lighting children as rbxm and set the properties by script (Soft style, Brightness 2, ClockTime 14.5, Ambient 150,146,140, OutdoorAmbient 190,180,172, EnvDiffuse 0.796, EnvSpecular 0.01, ShadowSoftness 0.2). My reading, not his words: the older "Plastic + Universal on everything" rule in [[edit-mode-parts-only]] still holds only for games he wants in the stud style.
