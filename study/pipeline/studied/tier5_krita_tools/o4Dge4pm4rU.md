STUDIED 2026-12-14
# Krita Animation Curves — Transform Mask vs Layer Opacity — `2:33, 60.00 fps, Krita`

## What the frames show
- **00:05–00:10.2:** Opens a bouncing ball scene, attaches a `Transform Mask` directly onto the ball paint layer so translation/scale channels become keyframable in the Animation Curves docker.
- **00:45.9:** Places 3 ball-drop keyframes (high start -> ground impact -> high rebound) along the Y-axis curve.
- **01:06–01:57:** Shapes Bezier handle easing for gravity acceleration into impact and slow hang at the apex, then toggles X/Y scale curves to key squash on impact and stretch during the fast drop/rebound.
- **01:57–02:27:** Selects the underlying **Paint Layer itself** (not a `Transform Mask`) to access and keyframe **Opacity** curves on a blue ground shadow underneath the ball: low opacity at height -> sharp peak at contact -> smooth ease out.

## Technique (my words)
1. **Separate Transform Mask vs Paint Layer channels:** Position, rotation, and squash/stretch scale live on a child `Transform Mask`, whereas `Opacity` is animated directly on the Paint Layer's own curve track—don't look for opacity inside the transform mask.
2. **Gravity via Bezier handles, not extra keys:** Keep only 3 main position keyframes (top, floor, top) and break/pull handles into sharp V-cusps at the floor impact and flat ease plateaus at the apex.
3. **Sync shadow opacity to height:** Keyframe shadow opacity directly against the ball's Y extrema so contact reads grounded without hand-drawing frame-by-frame shadow fades.

## What I take / fix
- Always pair a `Transform Mask` (motion/squash) with parent Paint Layer `Opacity` curves for fast UI/FX tweening, VFX fades, and ground shadows.
- Watch out for Krita keyframe curve clutter: toggle visibility per channel (Y position, Scale X/Y) so you don't accidentally drag X translation handles while editing bounce arcs.
