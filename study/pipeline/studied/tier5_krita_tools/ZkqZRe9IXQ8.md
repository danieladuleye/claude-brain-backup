STUDIED 2026-12-14

# Learning Blender 2D Grease Pencil via Muybridge Rotoscoping & Noise Line Boil — `12:27, 30 fps, AnimeLoop / Blender`

## What the frames show
- `00:24.9–04:34.8`: Walks through Blender 2D Animation essentials: `Numpad 0` resets stray camera rotation, `Color Attributes` (fast flat hue swapping) vs `Materials`, `Object` (`G/R/S` + `S X` / `S Z`), `Tab` mode switching (`Draw/Object/Edit/Sculpt`), and adding layers as separate Grease Pencil objects (`Shift+A -> Grease Pencil`) animated with `I` location keyframes (`N` transform sidebar).
- `04:58.7–06:38.5`: Adds automatic **line boil** using the **`Noise` Modifier** (`Wrench` tab, `Position = 0.10–0.15` keeps wobble subtle instead of erratic) and scopes it strictly to one layer/material via the **`Influence` panel** (`06:13.6`).
- `07:03.5–11:37.4`: Rotoscopes `22` sequential locomotion studies from **Eadweard Muybridge's *Animals in Motion*** (`07:03.5` elephant, bison, bull, leaping cougar, running horse at `07:28–09:08`), explaining thoughtful shape simplification (`big/medium/small lines instead of tracing jitter`), exporting transparent PNG sequences to **TVPaint** for easier flat coloring, and bonus walkthrough (`09:32.9–11:12.5`): `Import Image as Planes` -> scale to `4K` canvas -> match `End Frame` (`11`) & `Output FPS` (`15 fps`) -> switch viewport to **Rendered Shading** so video/GIF refs appear (`invisible in Solid Mode!`).

## Technique (my words)
1. **Replace tedious `3–5` frame boil redraws with Blender's `Noise` Modifier:** Setting `Position = 0.10–0.15` and filtering `Influence` to ink layers adds instant hand-drawn line boil at zero drawing cost.
2. **Edit aggressively when rotoscoping Muybridge plates:** Filter out photographic silhouette bumps into confident long/medium/short arcs so lines don't chatter at 15–24 fps.
3. **Flip viewport to `Rendered Shading` for `Import Image as Planes` references:** Newly imported video planes render blank grey in Blender's `Solid Mode`.

## What I take / fix
- Always match Blender's `Scene Output FPS` and `End Frame` directly to imported reference clip properties before scrubbing rotoscope cycles.
- Feel free to treat Blender Grease Pencil purely as a scalable vector ink stage and export transparent PNGs to Krita/CSP/TVPaint when bucket-filling heavy multi-color shots.
