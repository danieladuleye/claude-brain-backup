STUDIED 2026-12-14
# Low-poly to AAA game asset in Blender 5.1 (`Grant Abbitt`): `Multires` linear sculpt, height brushes, and `Non-Color` bake
26:51 (1611.0s) long, 30 fps. Complete intermediate Blender 5.1.2 workflow turning a clean low-poly stone pillar (`~1.5k` faces) into a high-detail AAA-look asset via `Multiresolution` + Cycles baking.

## What the frames show
- **0:00–2:14 (Uniform low-poly base):** shows final vs low-poly pillar (`0:00.0`), scales `1.5m x 6m`, adds bevels/slopes, and evens out polygon spacing via `Ctrl+R` (`2:14.3`) so thin faces don't get denser sculpt detail than tall faces under Multires.
- **6:42–15:40 (`Apply Scale` -> `Multires` `Linear` -> Sculpt + Height Brushes):** applies scale (`Ctrl+A`), subdivides `Multiresolution` with **`Linear`** (`~6M` faces) so edges stay crisp rather than blobby, sculpts chipped corners/seams using **`Scrape/Fill`**, **`Crease Sharp`**, and **`Trim`** (`6:42.9–8:57.3`), then stamps `freepbr.com` rock heightmaps via duplicated `Draw` brushes set to **`Anchor`** stroke at low strength (`0.1–0.5`, `11:11.6–15:40.2`, `Ctrl` to carve crevices).
- **17:54–24:37 (`Conform Base` + Cycles `Bake from Multires` + `Non-Color` trap):** unwraps UVs (`17:54.6`), sets Viewport `Level = 0`, clicks `Multires -> Shape -> Conform Base` (`20:08.9`) to snap the low-poly silhouette cleanly to the sculpt, bakes `2048x2048` (no alpha, no 32-bit) **Normal Map (`22:23.2`)** saving the image *before* switching `Color Space` to **`Non-Color`**, and bakes **`Displacement`** (`24:37.6`) mixed via `Overlay` over albedo (`ColorRamp` -> cavity darkening) + inverted `ColorRamp` into `Roughness`.

## Technique (my words)
1. **Even out quad sizes BEFORE adding `Multiresolution (Linear)`:** Multires divides every quad 4x per level, so uniform base quads give uniform sculpt pixel density everywhere.
2. **Always save a newly baked Normal/Displacement image BEFORE changing `Color Space` to `Non-Color` in Blender:** unsaved generated images lock or reset their color space; forgetting `Non-Color` washes out normal shading (`22:23.2`).
3. **Reuse a Multires-baked `Displacement` map as an `Overlay` cavity mask + inverted `Roughness` map:** fakes ambient dirt and worn edges cheaply when Blender's Multires baker doesn't bake Cavity directly.

## What I take / fix
- **`Multires (Linear)` -> `Scrape/Crease/Trim` + `Anchor` rock height brushes -> `Conform Base` -> `Bake from Multires` (Save PNG -> switch `Non-Color`)** is the cleanest single-mesh high-to-low workflow in Blender 5.x without needing a separate low/high cage pair.
