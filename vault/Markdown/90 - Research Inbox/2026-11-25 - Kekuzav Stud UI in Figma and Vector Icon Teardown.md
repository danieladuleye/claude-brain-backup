---
tags: [research, ui, figma, stud, icons, vector, tutorial]
status: Studied 2026-11-25 from the transcript and full-res frames of Kekuzav's "The Greatest Stud UI Tutorial on Roblox (w/ Figma)" (YouTube gnIKtS3nUqo, 62 min, taught by Hamudi). The icon teardown is from Daniel's @classicdivines pack. Not yet rebuilt in Figma (the bridge dropped).
---

# Kekuzav stud UI in Figma, and how good icons are built

Related: [[2026-11-25 - Stud UI Pack Teardown (CfxZidan)]], [[Cartoony UI recipe]]

## The stud recipe in Figma (in tutorial order)
1. **Canvas:** a 1920x1080 frame. Background: a stud map screenshot from ui-resources.com (Backgrounds › Stud map), locked, with a **layer blur**. Frames are always judged over a blurred game scene.
2. **Panel body:** a rectangle, **black at partial opacity**, with a **5 px outside stroke**.
3. **Header and every button (the 3D block):**
   - The **top face** has a vertical gradient, brighter at the top.
   - Duplicate it, nudge it down a few px, and give the copy a solid **darker shade**. This is the lip, Empire's Fraso and CoverText in Figma terms.
   - Give the top face an **inner stroke** of 3 to 5 px in a **brighter** tint of the same hue.
   - The **outline:** duplicate both shapes and flatten them (Ctrl+E) into one vector. Remove its fill and give it a **5 px outside stroke** in black, and put it at the bottom. One unbroken outline then wraps face and lip together.
4. **Stud texture:** paste the ui-resources stud PNG into the face and set the fill to **Tile**, sized so whole studs fit. Set its **blend mode to Overlay**, or the studs are too harsh. It lives inside a group mask the shape of the face.
5. **Shine:** two **diagonal light stripes** (Rectangles 15 and 16 in his layers) inside the same mask.
6. **Text:** white, 64 px for titles and 25 to 30 px on HUD buttons. It gets a **4 to 5 px outside stroke** with **round joins**, plus a **drop shadow at y 3 to 4 with blur 0 and opacity 100%**, which is the hard 3D shadow (our Shadow and Double). Smaller text gets a smaller stroke and shadow (2 to 3).
7. **Icons on images:** Figma can't stroke a bitmap. Use the "Vectorize bitmap" plugin, or add the outline in Photopea or PhotoCraft first.
8. **Sunburst** behind a shop icon: put it inside the mask and set it to **Overlay**.
9. **Layout:**
   - HUD buttons are **70x70 squares** in a 2-wide column on the left, with the label overlapping the icon's bottom.
   - Check padding by holding Alt and keep it equal on every side (30/30/30).
   - Use **Scale (K)**, not Move, to resize a finished button, then fix the stroke sizes, which scale with it.
10. **Naming:** each button is `Name > Text, StudTexture, GroupMask(mask, stripes), MainShape(top face, lip, outline Vector)`.

Daniel's own construction (Fraso, CoverText, Shadow and Double, a white inner stroke at 0.85) is the same idea, so the Roblox port is direct. The one new thing is **overlay-blended studs plus a diagonal shine inside the face**.

## How the @classicdivines icons are built (reverse-engineered)
- In the PSD every icon is a flattened smart object, with no live vector layers. The "BONUS - Vector Icons" variants (White, Black, Outline) are **silhouettes for recolouring in Roblox**. The colour icons are painted.
- **Form:** 3/4 view with a real **extrusion**. The front and top faces are light; the side faces are the same hue but darker. That gives 2 or 3 flat tones per surface, with soft painted gradients inside each face.
- **Colour law (gem, measured):** light faces are H188 S26 V100, mid faces H198 S64 V99, dark faces H204 S94 V56 to 71. **The hue drifts about 15 degrees and saturation rises as it gets darker.** This is the same law as the stud pack's gradients.
- **Highlights:** thin pale lines along the top edges and facet edges, plus one soft white bloom on the upper-left of the lit face.
- **No black outline** on the colour icons; the outline version is a separate asset. In the stud tutorial the icons do get a thick black outline, which matches the UI's 5 px strokes.

## How to make one ourselves in Figma
Use the same block trick as the buttons:
1. Draw the silhouette from shapes and booleans.
2. Duplicate it and offset the copy down and right in a darker, more saturated shade. That's the extrusion.
3. Split the top face into a light and a mid tone with a cut shape.
4. Add pale edge lines and one white bloom.
5. Flatten a copy and give it a black outside stroke for the outlined version.
6. Export at 512 and check it at 48 px.
