# Tutorial followed: "part one: basic clothing models" (id 3oL5NLigSc4, 8:12, 22 contact sheets @1fps + transcript)
Every sheet read in order (sheets 1-22), transcript read in full. Step log (time -> what is on screen / said -> what I built):
| time | tutorial | mine (stage) |
|---|---|---|
| 0:00-0:11 | Roblox rig blocks (head, torso, arms, legs); take one arm, mirror modifier | arm = 1x1x2 block, built per side (mirror = flipped build) |
| 0:21-0:36 | set origin to 3D cursor; Alt+S "inflate" a little, "not like Sonic fanart" (sheets 2-3, soft rounded blocks) | S1: inflate vertices along normals + bevel -> soft block |
| 0:40-1:11 | bottom face select; "short sleeves" - arm top becomes a sleeve, lower stays skin (sheets 3-4: cuff line at the sleeve end) | S2: sleeve = upper 0.9 of the arm pushed out 5% |
| 1:14-1:36 | three loop cuts, "retro sleeve", a rolled hem/cuff lip at the sleeve end (sheets 5-6) | S3: extra loops + hem lip band tapering up, sharp ledge at bottom |
| 1:39-2:27 | Alt+S inflate (not scale) the fold; edge-select the bottom edges of the fold, mark sharp (sheets 6-9: lens-shaped pleat with overhanging lower edge) | S4: lens pleats on front/side (out), wrinkle on back (in) |
| 2:48-3:22 | wrinkles inward + mark inner seams sharp; weighted normal keep sharp; mark the edge before the sleeve sharp (sheets 9-10) | S5: shade by angle so pleat + hem edges are crisp |
| 3:28-3:45 | part 2: base colour grey, UV unwrap ("major step we forgot") (sheets 11) | S6: smart-project UV, grey sleeve / cream skin |
| 3:58-8:10 | texture paint: lock in the shading, lighter chip colour before the bolts/seam, big soft black low-strength brush = triangle shading under the fold, mix brushes, "go around the whole model once" (sheets 12-22) | S6 paint: rasterised into the UV map: under-fold shadow, light before the hem, dark hem groove, edge chips, soft side shading, brush grain |
Not reproduced: the paint-brush stamps themselves (his brush pack is not available) - texture is generated per pixel in code from the same rules.

## Result
`build.py` (Blender headless) builds stages 0-6 and a full Roblox-style body; `render.py` renders; `qa_run.py` = blender-asset-qa game profile: PASS, 0 errors
(Torso/Head/Legs ~190-300 tris, each arm ~7.4k tris because the grid is dense for the pleats; n-gon warnings from the bevel only).
Images: steps_strip.png (7 stages), closeup_sleeve.png, hero_front.png, hero_34.png, vs_tutorial_fold.png, vs_tutorial_result.png, tex_ArmR.png/tex_ArmL.png.
Honest gaps: no weighted-normal modifier (used shade-by-angle), texture is generated in code not brush-painted, small UV-seam nicks at the corner where the side pleat meets the hem, only sleeves were done (the tutorial says "go around the whole model" - torso/legs/head left plain).
