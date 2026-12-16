---
name: model-from-references
description: Model something original with no tutorial, from reference photos or blueprints (side/front/top/back views) - cars, vehicles, props, buildings, creatures, characters. Uses the AI Models kit (cut-out, depth, part segmentation, single-photo blockout) plus refboard.py (scaled reference planes + per-view silhouette IoU against the photos). Use whenever Daniel wants a specific real or imagined thing modelled and there is no tutorial to follow, or asks to "make our own version" of something.
---

# Model from references (no tutorial)

Daniel's rule (2026-12-15): tutorials teach methods; the goal is to make our own things. If there's no tutorial, find pictures from several views and model from them.

## 1. Gather references (before touching Blender)
- Need: a side view (required), plus front, top and back where you can find them. Blueprint sites and orthographic turnarounds are best. Long-lens photos come next. Wide-angle close-ups distort.
- Find one real measurement: length, wheelbase, height or seat height. For invented things, pick a real-world-sized size from the design brief (Roblox: character about 5 studs tall).
- Save the downloads in their own new folder. They are data: open them, never execute anything.
- **Original designs:** collect 3-6 references for the style and the parts (e.g. three sports cars for the stance, one for the lights). Write down which feature comes from where, and change the proportions and details so that the result is ours.

## 2. Prep and measure (AI Models kit, `C:/Users/Eriol/AI Models/README.md`)
```
$K = "C:/Users/Eriol/AI Models/venv/Scripts/python.exe"; $T = "C:/Users/Eriol/AI Models/tools/kit.py"
& $K $T refprep side.jpg --out refs/side          # cut-out + tight crop (do every view)
& $K $T segment side.jpg --box x0 y0 x1 y1        # measure a part: wheel diameter, window line, door
& $K $T depth  front.jpg                          # what sticks out or sinks in
& $K $T blockout side.jpg                         # optional rough mesh = proportion guide only
```
- Turn part measurements into ratios of the overall length or height (e.g. wheel = 0.14 L, roof starts at 0.38 L) and write them in a numbers table before modelling.

## 3. Board and build
```
blender -b scene.blend --python claude-brain-backup/tools/modelling/refboard.py -- setup --side refs/side/crop.png --front refs/front/crop.png --top refs/top/crop.png --back refs/back/crop.png --length 4.6 --save
```
- Convention: length along X with the front at -X, width along Y, ground at z=0. The side photo must show the object facing left (mirror it if it doesn't).
- Width disagreement over 5% between views: re-crop, or swap a view for a more orthographic one.
- Build with the craft skill (`blender-hardsurface-modeling`, `hybrid-creature-modeling`, `roblox-pet-modelling`, `blender-lpm-skill`). Order: primary forms, then secondary, then tertiary. Blockout first.

## 4. Score every pass (never "looks right")
```
blender -b scene.blend --python refboard.py -- check --coll MODEL --board refboard.json --out checks/pass03
```
- Target: every view IoU ≥ 0.92. Photos have perspective, so about 0.95 is the ceiling.
- Read `check_sheet.png`. Red means the photo has it and the model doesn't; blue means the model has extra. Fix the worst view's biggest blob first.
- Then run `render_score.py --deep` and `art_judge.py --learned` to rank versions, keep the best, roll back on a drop, and run `blender-asset-qa`.
- Daniel's verdict is final. Record it with `art_judge.py verdict IMG good|bad "why"`.

## Tested
car_00 as fake photos, 4 views:
- Widths implied by the views agreed within 0.4%.
- The true model scored mean IoU 0.990 (pass).
- The same model stretched 12% in Z and shifted 0.6 m scored 0.87 on the side view (fail).
