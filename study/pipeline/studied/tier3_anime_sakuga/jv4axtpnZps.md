STUDIED 2026-12-14

# Movie-Quality Anime Post-Production in After Effects (Manu Mercurial, 10 Hacks) — `44:46, 24 fps, Manu Mercurial / After Effects`

## What the frames show
- `00:00–06:00`: Imports transparent `24 fps` PNG sequences separated by pass (**Line Art**, **Base Color**, **Hair Color**, **Shadows** w/ warm skin shadow tint, plus foreground **chair arm** occlusion) into AE; nests scene into an oversized **Pre-Comp (`Ctrl+Shift+C`)** so framing/camera won't clip edges, and enforces top-to-bottom stack (`Line -> Shadow -> Hair -> Color -> BG`).
- `07:27–16:25`: Applies **value-range contrast** via `Levels` on an `Adjustment Layer` below character (`T` for opacity), then builds an **Integration Pass** (`Ctrl+D` color precomp -> `Hue/Saturation Colorize` tinted to ambient scene -> **`Color` blend ~20%**, guided by **Color Script + Mood Boards** at `10:26`). Demonstrates **Alpha Matte + Feathered Solid Masks** (`11:56–14:55`) for hair gradients, bottom/back light-falloff `Multiply` gradients, and dimming distracting BG props (`14:55`).
- `16:25–32:50`: Walks through **Animation & Camera**: keyframing `T/R/P/S` + `U` (reveal keys), **Null Object parenting** + Graph Editor **Ease In/Out**, subtle **Puppet Pin** hair drift, rack-focus via **Camera Lens Blur (`0 <-> 15`)**, `800px` cinemascope matte bars, simultaneous **`P+S` off-center zoom**, multi-plane **Parallax** + `wiggle(speed, 30)` handheld camera, and **Layer Style -> `Inner Shadow` (`Linear Dodge` + feathered mask)** lazy rim light (`25:22–28:21`).
- `34:19–43:17`: Dynamic room-light fade (`Hue/Sat Colorize Red Overlay` + `Curves` clamping teeth/eye whites at `31:20–34:19`) + **10 Hacks**: (1) **Bloom** (`Curves` crush black + `Gaussian Blur` + `Add 15%`), (2) **Fake Light Rays** (`Fast Radial Blur` masked to windows), (3) **Blur Vignette** (inverted feathered `Camera Lens Blur`), (4) **Time Remap**, (5) **Bulge** hiding BG pan seams, (6) **LUTs (`30%`)**, (7) **OLM Smoother** converting aliased cleanup ink into broadcast anime lines (`38:48`), (8) **Chromatic Aberration** (`3x Shift Channels` RGB `+ Add` shifted `1–2px`), (9) **Mask Sequences**, (10) Dreamy composite + Envato dust `Linear Dodge`.

## Technique (my words)
1. **Export maximum pass separation + work inside an oversized Pre-Comp:** Keeping Line, Hair, Base Color, Shadows, and Occluders separate lets AE drive integration tints, bloom, and rim lights cleanly without frame cropping.
2. **Use `Colorize @ ~20% Color blend` + feathered `Alpha-Matted Solids` instead of painting gradients frame-by-frame:** Ambient bounce, directional cast shadows, and `Inner Shadow` rim lights track character animation automatically.
3. **Animate aliased, smooth at the end (`OLM Smoother`), and clamp whites before heavy bloom:** Protecting teeth/sclera with a late `Curves` adjustment stops intense red/orange overlays from blowing out faces.

## What I take / fix
- Steal the full 10-hack AE stack (`Levels` BG push -> `20% Colorize` integration -> feathered `Multiply` solids -> `Inner Shadow` masked rim -> `OLM Smoother` -> `Curves` bloom `15%` -> `1–2px Shift Channels` CA -> `LUT 30%`).
- Remember to animate `P` alongside `S` whenever zooming onto off-center subjects in AE, or the camera drifts toward the canvas middle.
