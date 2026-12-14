STUDIED 2026-12-14
# Animating Clouds: one-blob-at-a-time straight-ahead + half-loop splicing (Micah Buzan)
16:34 long, 30 fps (animated at 15 fps in TVPaint). Shows a 40-hour cel-shaded cloud loop breakdown, then a live 20-minute demo from anchor point to 3-tone cel shading.

## What the frames show
- **0:00–0:17 (production loop breakdown):** `ROUGHS` (0:00–0:04, overlapping circular blobs + breaking wisps) -> `CLEAN UP` (0:09–0:12, crisp closed outer contours) -> `FLAT COLORS` (0:12.5–0:15, deep cobalt silhouette) -> `CEL SHADE` (0:15.5–0:17.5, shadow base + mid blue + bright sky-blue top highlights).
- **3:05–3:25:** drops a red origin dot to **anchor where the cloud/smoke emerges**, then draws a curved **S-wave motion path** across the canvas as a spatial guide.
- **3:35–5:15:** animates **just one small blob at a time** straight-ahead along the path at 15 fps — starts small and tight, widens spacing as it accelerates, **crowds/slows at the apex of the bounce** (like a bouncing ball), then speeds down the dip, expands as if taking in oxygen, and pinches off/dissipates.
- **5:45–8:45:** adds a second and third blob on separate passes, letting blobs stretch, **pinch narrow at a tension point, break off a small sphere**, and move in opposing counter-swirls for variety; mixes **big, medium, and small** masses.
- **8:46–11:55 (half-loop splicing trick):** has 46 frames (`0..45`), copies the first half (`0..22`) onto a new layer shifted to frame `23`, merges and trims everything before frame `22`, connects frames `10 -> 0`, then **pastes frame `0` at the end with a red `X` reference mark** and bridges `11 -> 21` into it for a seamless loop without animating 46 full-cloud drawings from scratch.
- **12:00–13:55 (clean-up & 3-tone cel shading):** uses the rough internal intersection lines as **light-and-shadow pooling guides** (V-shaped shadow pockets where lobes meet, top-down light), fills dark cobalt base, then adds an `Add` highlight layer (or 50% opacity lighter blue) along the upper rims of the bubble lobes.

## Technique (my words)
1. **Anchor + wave path first:** ground the effect at one emitter point and sketch a wave path before drawing any puffs.
2. **One blob per pass:** never draw 15 overlapping clouds per frame straight ahead; animate *one* blob's full life (slow-in, fast sweep, apex hang, pinch-off, dissipate), then layer additional blobs around it.
3. **Half-offset loop splice:** animate a rough pass over `N` frames, shift the first `N/2` frames onto the second half, bridge the gap into a marked `X` copy of frame `0`, and cut the loop to `N/2` frames — seamless looping in half the work.
4. **Rough overlaps = shadow pockets:** keep internal rough circle overlaps as guides for where cel shadows pool in V-shapes between puffs.

## What I take / fix
- **One-blob-at-a-time layering** immediately solves jittery, boiling hand-drawn smoke/clouds in Krita.
- **Half-offset loop splice + marked `X` frame-0 reference** is the exact recipe for any looping idle VFX (fire, smoke, water waves, aura).
