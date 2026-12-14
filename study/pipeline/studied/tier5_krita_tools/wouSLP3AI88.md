STUDIED 2026-12-14
# OpenToonz 1.5 RC2 Upgrades, MyPaint Brushes & Bloom/Noise FX — `10:43, 30.00 fps, Noble Frugal Studio`

## What the frames show
- **00:21–05:21:** Walks through **OpenToonz 1.5 RC2** improvements over 1.4 (notes uninstalling 1.4 preserves personal `stuff` projects and only resets shortcuts): softer XSheet contrast, Tahoma icons, **`+` Add Color** palette button, `blue/dark/neutral/light` themes with toggleable icon polarity, and **built-in MyPaint brushes** (`sketch, ink, fill, paint, crayon, chalk, hatches, stipple, clouds, grass/leaves` showcased at `03:34–05:00`).
- **05:21–09:38:** Live compositing breakdown on a `"Pi"` power-up aura shot:
  - **`Light -> Bloom IWA`** (`06:04`): displays an interactive blue size ring right in the preview; applied to the **aura layer rather than the hero character** (or layered with `Color Dodge`).
  - **`Distort -> Chromatic Aberration (Barrel)`** (`07:51`): pushes RGB edge fringing during impact/energy peaks.
  - **`Noise -> Fractal Noise`** (`08:34–08:55`, `Max / Rocky / Turbulent` presets): piped through `Color Dodge` to turn flat aura shapes into animated crackling energy textures.

## Technique (my words)
1. **Bloom belongs on FX layers, not the hero matte:** Applying `Bloom IWA` directly to the character washes out line art; isolate glow/energy shapes on a separate column and bloom only that column (or composite via `Color Dodge`).
2. **Procedural energy texture via Fractal Noise + Color Dodge:** Instead of hand-animating intricate plasma details every frame, drive an animated `Fractal Noise` (`Rocky/Turbulent`) node into your aura silhouette with `Color Dodge`.
3. **Organic texture in vector/raster cleanup:** Use built-in MyPaint `hatches`, `chalk`, and `clouds` brushes inside OpenToonz for quick FX accents without jumping to an external paint app.

## What I take / fix
- Always back up custom OpenToonz hotkey configs before upgrading versions (even though the `stuff` project folder survives uninstall).
- Pair subtle `Chromatic Aberration (Barrel)` only with high-energy aura bursts or impacts so frames stay crisp during quiet beats.
