STUDIED 2026-12-14
# Stylized Roblox Simulator Pet Eggs (`RoBuilder` / Surfer): Low-Poly UV Sphere Shaping, `Mark Sharp`, and Gradient Color-Grid UVs (`3pYXqdWfaC0`)
9:15 (555s) long. Classic Roblox simulator asset tutorial demonstrating how to build **4 distinct, reusable stylized Simulator Pet Eggs** (Lava/Fire Cracked Egg, Cyber/Robot Eye Egg, Royal/UFO Flanged Egg, and Spiked Iron-Band Egg) from a single low-poly base egg mesh, colored instantaneously via a single **Gradient Color Grid** texture + `Project from View` UV mapping.

## Why it looks unmistakably ROBLOX / STYLIZED GAME READY
- **Toy-chunky low-poly silhouette (`16` segments × `10` rings):** starts with a deliberately faceted low-poly `UV Sphere` shaped with Proportional Editing into a plump, slightly top-tapered egg — light enough for hundreds of simulator eggs in Roblox Studio while smooth enough to look cute and polished.
- **`Auto Smooth (65°)` + selective `Mark Sharp`:** keeps the main egg shell silky-smooth while razor-sharpening recessed crevices, visor frames, flanges, and spikes — eliminating ugly low-poly normal-bleeding artifacts without adding extra support loops.
- **Single-atlas Gradient Color Grid workflow:** every egg shares *one* material pointing to a gradient color-grid texture (`Roughness: ~0.9–1.0`, low specular for clean candy/toy reads). By running `U -> Project from View` on face groups and scaling/placing UV islands onto different gradient swatches, you get instant vertical lighting gradients (bright top -> rich darker bottom) and can recolor an entire zone's eggs in 5 seconds (`Lava`, `Ice`, `Toxic`, `Royal`, `Cyber`).

## What the frames & transcript show
- **0:16–1:12 (Base Egg Template — `Sphere`):** Deletes default cube, adds `UV Sphere` (`Segments: 16`, `Rings: 10`), switches to Front/Right Ortho, enables **Proportional Editing (`O`)**, selects the top pole vertex, and pulls upward (`G Z`, scrolling wheel to adjust falloff radius) into a clean egg taper. Applies `Shade Smooth` + **`Auto Smooth: 65°`**. Duplicates (`Shift+D`) the untouched base egg as a reusable template for all variants.
- **1:13–4:28 (Variant 1 — Lava / Fire Cracked Egg):** Enters X-Ray (`Alt+Z`), selects the **Knife Tool (`K`) with `Cut Through` / `Occlude Geometry: OFF`**, and cuts two zigzag jagged bands all the way through the egg (front and back). Selects the strip faces between the cuts, extrudes inward (`E` -> `S`), selects the outer and inner rim edge loops (`Alt+Shift+Click`), and runs **`Mark Sharp`** to fix shading artifacts cleanly. Assigns the Color Grid material, runs `U -> Project from View` on the whole egg (placed on the dark charcoal-black gradient cell), then selects the recessed crevice faces and moves their UVs onto the bright yellow-orange-red fire gradient cell.
- **4:30–6:18 (Variant 2 — Cyber / Robot Eye Egg):** Duplicates base egg, selects the middle equatorial face loop, extrudes inward (`E` -> `S`), scales vertically (`S Z`) to widen the recessed tech visor band. Selects the 4 central front faces on the band, presses **`I` (Inset)**, extrudes outward (`E`) and scales down (`S`) to build a protruding beveled octagonal "robot eye" core. Marks all rim/eye edges `Mark Sharp`, links material (`Ctrl+L -> Link Materials`), `Project from View` -> dark charcoal shell + bright gold/amber band + glowing cyan/gold eye.
- **6:20–7:16 (Variant 3 — Royal / UFO Flanged Egg):** Duplicates base egg, selects the middle face loop, extrudes outward (`E` -> `S`, then `S Z` to flatten slightly into a thick ring). Adds a center loop cut (`Ctrl+R`) around the flange equator and scales it slightly outward (`S`) to form a crisp beveled UFO/royal belt ridge. Marks top, bottom, and center ridge edges `Mark Sharp`. Colors shell in rich crimson-red gradient and belt in bright worn-gold gradient (flipped vertically in UV space so the brighter highlight sits on the rim).
- **7:17–8:45 (Variant 4 — Spiked Viking / Iron-Band Egg):** Duplicates base egg, extrudes the equatorial belt outward (`E` -> `S` -> `S Z`). Selects the outer ring of belt faces, runs **`Select -> Checker Deselect`** (every other face around the ring), presses `I` (Inset) on those faces, sets **Transform Pivot Point = `Individual Origins`**, and extrudes + scales inward (`E` -> `S`) to turn every other belt face into a crisp 4-sided pyramidal metal spike! Marks spike base loops `Mark Sharp`. Colors shell in warm wood-brown gradient and spiked band in bright silver-grey metallic gradient.
- **8:45–9:15 (Instant Biome Recoloring Demo):** Shows how shifting UV islands on the same Color Grid immediately transforms all 4 eggs into new simulator worlds (e.g., purple/neon-green alien biome, forest-green jungle biome, orange/gold desert biome) with zero geometry changes.

## 1:1 Modeling Blueprint (Blender)
1. **Base Egg:** `UV Sphere (16 segs, 10 rings)` -> top pole `G Z` with Proportional Editing (`Smooth` falloff) -> `Shade Smooth` + `Auto Smooth (65°)`.
2. **Variant Geometry Operations:**
   - *Cracked/Lava:* Knife zigzag band (`Cut Through`) -> `E` inward -> `Mark Sharp` rims.
   - *Cyber Eye:* Equatorial loop `E` inward -> front 2x2 faces `I` inset -> `E` outward + `S` taper -> `Mark Sharp`.
   - *Royal/UFO Flange:* Equatorial loop `E` outward -> `Ctrl+R` center ridge `S` outward -> `Mark Sharp`.
   - *Spiked Band:* Equatorial loop `E` outward -> `Checker Deselect` -> `I` inset -> `Individual Origins` -> `E` + `S 0.1` -> `Mark Sharp`.
3. **Gradient Color Grid Texturing:** Generate or load an `8x8` (or `16x8`) gradient swatch atlas (`Base Color` image, `Roughness 0.85`, `Specular 0.15`). `U -> Project from View` per face group and map each group's UV island cleanly inside its target vertical gradient swatch.

## Technique (my words)
1. **Build one clean low-poly base template (`Shift+D` library)** and derive 4–6 biome/rarity variants purely with loop extrusions, `Checker Deselect` + `Individual Origins` spikes, and Knife-through crevices.
2. **Always pair `Auto Smooth (65°)` with manual `Mark Sharp` on extruded rims:** this is the #1 secret to crisp, artifact-free low-poly Roblox hard-surface shading.
3. **Gradient Color-Grid + `Project from View` UVs** gives every low-poly asset automatic top-to-bottom stylized shading gradients and makes biome recolors take seconds, using a single shared texture across an entire Roblox game.

## Reference Frames
- Contact sheet: `C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\tutorial_assets_study\frames\3pYXqdWfaC0\contact.png`
- Final 4-egg hero lineup (Original Lava/Cyber/Royal/Spiked palette): `C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\tutorial_assets_study\frames\3pYXqdWfaC0\hero_0522.png`
- Alternate biome recolor lineup (showing instant Color Grid swaps): `C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\tutorial_assets_study\frames\3pYXqdWfaC0\hero_0534.png`
