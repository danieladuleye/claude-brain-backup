STUDIED 2026-12-14

# Anime Compositing in After Effects - Part 2 (Dong Chang) — `9:52, 24 fps, Dong Chang / After Effects`

## What the frames show
- `00:19.7–01:58.4`: Opens nested AE comp pipeline (`Final Render -> Camera -> Cell+BG+Layout -> A_FX + OLM Smoother -> Keyed Cel`) and recolors harsh black character linework into warm dark brown (`01:38.7–01:58.4`) by duplicating the cel layer on top, isolating black with **`F's Select Color`**, and tinting via **`Fill`**.
- `02:18.1–04:36.3`: Temporarily disables `OLM Smoother` to apply **`F's Selected Blur`** (`blur=50` blending red blush into skin tone at `02:18.1–02:57.6`; `blur=10` softening iris sub-colors), and creates Moe-style soft hair gradients (`03:17.3–04:36.3`) by keying hair + shadows + rim into an isolated duplicate -> **`Gradient Ramp` (`Soft Light`)** with keyframes tracking head motion.
- `05:15.8–06:54.4`: Adds glowing anime eye catchlights (`05:15.8`: duplicate cel -> `F's Select Color` on eye highlight -> `Add` + **`Glow` (`threshold=50`, `intensity=1`)**), repeats for reflected rim dots, sets **directional Alpha-Matted `Multiply` / `Soft Light` gradients** across the character (`05:35.5–06:15.0`), re-enables `OLM Smoother`, and adds `Fast Box Blur = 7` BG bokeh (`06:34.7–06:54.4`).
- `07:14.2–09:12.6`: Camera-level grade — **`Lumetri Color`** (`Contrast -45`, LUT `Fuji Eterna 250D Fuji 3510` at `75%` intensity, used on shows like *Mushoku Tensei*), plus an Adjustment Layer (`50%` opacity) stacking `Gaussian Blur (2)` -> `Add Grain (size 0.5, shadow 0.25, highlight 0.2, speed 0.2)` -> **`Channel Blur` (`R=0.5, G=1.0`)** -> `Noise (3%)` and a `50%` anime filter comp (`07:33.9` vs `09:12.6` crisp before/after).

## Technique (my words)
1. **Use `F's Select Color` + `F's Selected Blur` to upgrade flat cels nondestructively in comp:** You get soft blush, blurred irises, colored ink lines, hair gradients, and glowing eye speculars without changing a single pixel in the cel painter's files.
2. **Disable `OLM Smoother` until pre-comps are colored/blurred, then re-enable at the top:** Filtering aliased fills last keeps `F's Select Color` masks razor-clean with zero edge bleed.
3. **Subtle film emulation marries flat cels to painted BGs:** Contrast `-45`, `Fuji Eterna 250D` look (`75%`), `Fast Box Blur 7` on BG, tiny `Channel Blur` (`0.5/1px` RGB dispersion), and `0.5` grain unify everything optically.

## What I take / fix
- Build a reusable AE/compositor node preset mimicking this exact chain (`OLM Smoother -> Colored Line -> Selected Blur Blush -> Soft Light Hair Ramp -> Add Glow Eyes -> Alpha-Matted Lighting -> Fuji 250D + 0.5 Grain + 1px Channel Blur`).
- Keep `Lumetri` contrast slightly lowered (`-45` + film LUT) when fighting harsh digital flat colors so cels sit comfortably in atmospheric light.
