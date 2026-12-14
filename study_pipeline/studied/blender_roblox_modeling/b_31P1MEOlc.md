STUDIED 2026-12-14
# Low Poly Stylized Roblox Asset Pack (`SmartyRBX`): Subsurf+AutoSmooth foliage, branching trunks, and Studio BrickColor workflow
9:20 (560.0s) long, 30 fps. Bright, chunky Simulator/Adopt-Me style Blender-to-Roblox Studio nature & prop pack tutorial building four game-ready assets (bush, multi-blob tree, faceted rock, rustic wooden fence) and bulk-importing them into Roblox Studio as separate colorable `MeshPart`s.

## Why it looks unmistakably ROBLOX STYLIZED
- **Chunky soft-facet silhouette (`Subdivision` + `Shade Smooth` + `Auto Smooth`):** instead of ultra-sharp flat icospheres or dense photoreal foliage, cubes are subdivided once (`Catmull-Clark`, Viewport `1` / Render `2`), smoothed, and then broken cleanly by `Auto Smooth` (`~41.9°`), giving pillowy simulator blobs with crisp readable facet planes under Roblox sunlight.
- **No dark PBR noise or heavy Cycles shaders:** assets are exported clean (`FBX`) and shaded directly inside Roblox Studio using `Material = Plastic` (or `SmoothPlastic`) and high-saturation `BrickColor` swatches (`Bright green`/`Shamrock` canopies, `Pine Cone`/`Reddish brown` wood, `Medium stone grey` rocks) against a bright skybox.
- **Exaggerated tapering & splayed proportions:** tree trunks start wide at the root flare and taper sharply up into Y-split limbs; fence posts and cross-rails are slightly wedged/angled with `Ctrl+R` loop cuts pushed asymmetrically so nothing reads like sterile primitives.

## What the frames & transcript show
- **0:45–1:48 (Stylized Bush — `Cube` + Subsurf + `Auto Smooth`):** starts from default `Cube`, adds `Subdivision Surface` (`Catmull-Clark`, `Levels Viewport: 1`, `Render: 2`), `Shade Smooth`, enables `Object Data Properties -> Normals -> Auto Smooth` (`~41.9°`), then enters Edit Mode (`Tab`), box-selects (`B`) clusters, bevels (`Ctrl+B`), and pulls/scales asymmetric bulges (`S`) for a chunky 3-lobe silhouette.
- **1:51–3:57 (Branching Tree Trunk — 10-vert `Cylinder`):** `Shift+A -> Mesh -> Cylinder` with **`Vertices: 10`**. In Edit Mode (`Tab`, `3` Face select), extrudes upward (`E`) while scaling inward (`S`), rotating slightly (`R`) and sliding (`G`) for natural S-curve lean; caps the top with `M -> At Center` (`3:00`), then switches to `Shift+Z` wireframe + `2` Edge select (`3:15`) to extrude 2–3 diverging upper branches, runs `A -> Alt+N -> Recalculate Outside` (`3:38`), `Shade Smooth`, and `Auto Smooth`.
- **4:00–4:38 (Tree Canopy — Multi-blob `Ctrl+J` join):** duplicates (`Shift+D`) the sculpted bush mesh 4–5 times onto branch tips at varied scales (`S`) and `Z` rotations (`R Z`), joins all canopy blobs into one object (`Ctrl+J`, separate from trunk so Studio can color bark vs leaves independently), and tunes `Auto Smooth`.
- **4:40–5:05 (Stylized Low-Poly Rock — `Randomize` vertex jitter):** duplicates (`Shift+D`) the base subdivided bush mesh, selects all vertices (`A`), and drags with Blender's **Randomize** Edit Mode tool (`4:55`) to break curvature into crisp angular boulder facets under `Auto Smooth`.
- **5:07–7:45 (Rustic Wooden Fence + Mobile Optimization):** builds post from scaled `Cube` (`S`, top face `G Z` + `S` taper), duplicates (`Shift+D`, `R X 90°`, `S X`) for two horizontal rails with slight tilt, duplicates the post along `Y` (`Shift+D`, `G Y`), adds 2-cut `Ctrl+R` segments along rails and posts (`6:33–6:50`), pushes inner loop vertices outward (`G Y`) for bowed/hewn plank thickness, then deletes unseen bottom faces (`X -> Faces`, `7:24–7:35`) for mobile triangle savings.
- **7:46–9:19 (`FBX` Export & Roblox Studio `Asset Manager` Import):** `File -> Export -> FBX`, publishes place in Roblox Studio, uses `View -> Asset Manager -> Bulk Import -> Apply All`, multi-selects the imported `MeshPart`s (`Cube`, `Cylinder`, `Cube.001–003`), right-clicks `Insert`, and assigns bright `BrickColor` + `Plastic` material per part.

## 1:1 Modeling Blueprint (Blender)
1. **Canopy / Bush Blob (`Cube`):** `Add Cube` -> `Subdivision Surface (Viewport 1)` (apply when shaping or edit cage) -> `Shade Smooth` -> `Auto Smooth ~42°` -> `Edit Mode` -> pull/scale bottom flat (`S Z`) and bevel/pull 2–3 side vertex clusters (`B`, `Ctrl+B`, `G`) for asymmetric lumpiness.
2. **Tree Trunk (`Cylinder`, 10 verts):** `Add Cylinder (Vertices=10)` -> taper base-to-top in 4–5 `E` + `S` + `R` segments (ratio: base `1.0` -> waist `0.55` -> fork `0.45`) -> branch 2–3 limbs (`~30°–45°` spread) -> `Alt+N -> Recalculate Outside` -> `Shade Smooth` + `Auto Smooth ~42°`.
3. **Tree Canopy:** duplicate bush blob 4–5x (`1.0x` main crown, `0.65x–0.8x` secondary side lobes overlapping `30–40%`), `Ctrl+J` join canopy ONLY (keep trunk separate for 2-color Roblox import).
4. **Boulder / Rock:** duplicate bush blob -> `Edit Mode` -> `A` -> `Mesh -> Transform -> Randomize` (or Randomize tool drag) -> flatten underside slightly (`S Z 0` on bottom ring) -> `Auto Smooth ~35°–42°`.
5. **Stylized Fence:** `Cube` post (`0.22 x 0.22 x 1.2` tapered slightly wider at top or bottom) + 2 slightly tilted rail planks (`Ctrl+R` x2 center cuts scaled outward `1.08x` for subtle bowed wood) -> duplicate second post (`~1.8`–`2.0` span) -> delete hidden bottom end-caps -> `Shade Smooth` + `Auto Smooth`.

## Technique (my words)
1. **One `Subdivision (1)` + `Auto Smooth (~42°)` cage serves as a universal Roblox simulator generator:** the exact same base blob produces bushes, multi-lobe tree canopies, and randomized rocks in under 2 minutes while keeping poly counts mobile-safe.
2. **Never join different-colored materials into one single-color Roblox `MeshPart` unless using UV/vertex palettes:** keeping trunk (`Cylinder`) and canopy (`Cube.003`) as separate objects in the same `.fbx` lets Roblox Studio Bulk Import spawn colorable `MeshPart`s with zero texture overhead.
3. **Always run `Alt+N -> Recalculate Outside` after branched extrusions and delete bottom ground-buried faces (`X -> Faces`)** to avoid inverted backface holes in Roblox Studio and trim mobile draw cost.

## Reference Frames
- Contact sheet: `C:\Users\Eriol\.gemini\antigravity\brain\bd045711-cdcd-4f94-99e0-0d0cef27883b\scratch\roblox_prop_hunt\b_31P1MEOlc_contact.png`
- Final clean colored render (Roblox Studio): `C:\Users\Eriol\.gemini\antigravity\brain\bd045711-cdcd-4f94-99e0-0d0cef27883b\scratch\roblox_prop_hunt\b_31P1MEOlc_end2.png`
- Final with BrickColor palette wheel: `C:\Users\Eriol\.gemini\antigravity\brain\bd045711-cdcd-4f94-99e0-0d0cef27883b\scratch\roblox_prop_hunt\b_31P1MEOlc_final_color.png`
