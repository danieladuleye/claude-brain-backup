# Followed tutorial: Imphenzia, "Let's Make 10 CARS in 10 MINUTES in Blender 2.82 - ep. 12" (YALV3HqfdLY)
Studied from the 1 fps frames (sheets 1-26 of 64) plus chapters; transcript was still running (small, CPU). Method followed:
cube -> scale to body -> subdivide / cut loops -> extrude + taper cabin -> 12-seg cylinder wheels -> Boolean arches -> bumper + light bricks ->
inset windows (blue) -> hub inset -> palette texture, every face UV'd onto a swatch -> duplicate and edit for variants (hatch, wagon, pickup).
Built by `cars.py` (`blender -b --factory-startup --python cars.py -- OUTDIR`). Per-step log in `steps.json`.
Gate: `blender-asset-qa` profile game = PASS, 0 errors; ~690 tris/car. No geometric gate vs the tutorial (its mesh is not available); judged by side-by-side `vs_tutorial.png`.
Not done: the tutorial's remaining 6 variants (sheets 27-64), AutoMirror (mine is symmetric by construction), per-detail proportions (tutorial dims are typed in the N panel and unreadable at 1 fps).
