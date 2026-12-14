STUDIED 2026-12-14
# Low-poly character blockout in Blender (Head & Torso): Subdivided Cube + minimal-poly `G/R/S` shaping
2:58 (178s) long, 60 fps. Silent captioned modeling tutorial blocking out a stylized low-poly character head, jaw, neck, and torso starting from a single cube.

## What the frames show
- **0:00–0:27 (Quad sphere from Cube):** adds a default `Cube` (`0:00.0`), subdivides with `Subdivide` (`Number of Cuts = 1` + `Smoothness = 1.0`, `0:27.3`) to produce a clean all-quad rounded sphere without UV-sphere poles.
- **0:54–1:49 (Jaw/chin extrusion & side-view `Numpad 3` silhouette):** selects the bottom two front/chin faces (`0:54.5`), extrudes/shapes the jaw and neck (`1:21.8`), and adjusts proportions in orthographic side view (`Numpad 3`, `1:49.0`) using only `G`, `R`, and `S`.
- **2:16–2:43 (Torso extrusion with strict low-poly discipline):** extrudes chest, taper waist, and hips downward (`2:16.3–2:43.6`), noting via on-screen caption: `"But don't overdo it — The less polygons you have the easier it is to change the shape"` (`2:16.3`).

## Technique (my words)
1. **Start organic low-poly heads from a Subdivided Cube (`Smoothness = 1`) instead of a UV Sphere:** gives an even quad grid that extrudes cleanly into jaws, necks, and torsos without pinching triangles at the top/bottom poles.
2. **Lock down the entire head-to-hip silhouette before adding a single extra loop cut:** every extra vertex multiplies the work of fixing bad proportions later.

## What I take / fix
- **Subdivide-1 smoothed cube -> 2-face jaw pull -> `Numpad 3` profile tweak -> torso extrusion** is an ultra-clean 3-minute base blockout for stylized Roblox characters, bosses, or chunky pets.
