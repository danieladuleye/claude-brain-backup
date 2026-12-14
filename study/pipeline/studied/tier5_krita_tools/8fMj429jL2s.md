STUDIED 2026-12-14

# Blender 2D Animation (Grease Pencil) Effects & Compositing Guide — `9:47, 24 fps, Blender`

## What the frames show
- `00:00–03:15`: Applies non-destructive **Grease Pencil Effects** (`Properties -> Magic Wand icon`) directly on an animated black cat sitting on mossy forest stone walls (`EEVEE` viewport real-time preview): adds **`Glow`** (`Luminance` mode, `Add` blend), **`Rim`** (`offset + blur + samples` for quick backlight silhouette edge), low-size **`Blur`** to soften hard digital vectors into vintage ink, and **`Colorize` (`Custom greenish tint` + tuned Factor)** to blend character colors seamlessly into the sunlit forest (`or Depth of Field Blur linked to camera focus`).
- `03:55–07:50`: Switches to the **Compositor** (`Use Nodes`, `Render Layers -> Glare (Fog Glow/Bloom) -> Viewer + Composite`): builds a full filmic node chain (`04:34–07:30`): slight `Blur` mixed back via **`Mix Color` (`Color` blend)** for subtle color bleed -> **`Glare (Bloom)`** -> **`Lens Distortion` (`Projector` mode + tiny Dispersion)** for vintage chromatic aberration -> custom grain video mixed **`Overlay @ 0.1–0.2`** -> **`Filter -> Box Sharpen`** to restore crispness after lens distortion -> **`Defocus`** driven by `View Layer -> Z Pass` with keyframed `F-Stop` (`07:50.2`).
- `08:09–09:28`: Configures output (`F12` single test + `50%` resolution scale for fast preview checks -> `1080p FFmpeg MP4 / H.264 High Quality` or transparent PNG sequence, `Ctrl+F12`).

## Technique (my words)
1. **Integrate characters before compositing via GP `Rim` + low `Blur` + subtle `Colorize`:** Fixing harsh vector anti-aliasing and ambient color harmony right on the Grease Pencil object cuts half the heavy node work needed later.
2. **Restore sharpness after `Lens Distortion`:** Following subtle chromatic `Lens Distortion (Projector)` and `0.15 Overlay` grain with a gentle **`Box Sharpen`** keeps vintage anime glow from looking blurry.
3. **Animate rack-focus cheaply with `Z Pass -> Defocus (F-Stop)` keyframes:** Lets 2D Grease Pencil planes shift focus smoothly in Blender without exporting to After Effects.

## What I take / fix
- Always add a tiny `Colorize` (matching scene ambient hue) + subtle `Rim` (`Add`) + low-radius `Blur` onto every Blender 2D Grease Pencil hero so strokes stop looking pasted on painted BGs.
- Keep `Resolution % = 50%` for motion/compositor timing tests before burning full `1080p Ctrl+F12` renders.
