# Tutorial 5 - Enpix "Best Way To Model A Car In Blender" (fbgJKel2i0E, 9:22)
Status: PARTIAL. Only the Mustang GT hood is modelled, which is all this video teaches.

Built in 3 stages (05_enpix_mustang_hood.py, render proof in renders/hood_stages.png):
1. Outline vertices + centre line on the hood edge (mirror modifier)
2. Face fill row by row (F key in the video)
3. Loop cuts + inset the two hood vents and push them down

Known gaps (do these next, do not claim done):
- Stage 1 shows every grid vertex; the video places only the outline and centre line first.
- Hood is a smooth crowned plate. The video's hood has the fender line wrapping down at the headlight corner (05:00-07:30) and a raised centre bulge, neither done yet.
- Blueprint (the-blueprints.com Mustang GT 2017) was not loaded as a Blender reference image, so the proportions come from eyeballing the video frames, not tracing.
- Not hot-loaded into car_1to1.blend yet.
