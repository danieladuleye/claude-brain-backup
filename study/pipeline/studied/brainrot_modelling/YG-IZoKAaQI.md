STUDIED 2026-12-14
# Stylized painter-architecture in Roblox Studio: B&W brushstroke `MaterialVariant`, Blender trim, and `SurfaceGui` shadow-edge glow
12:27 (747s) long, 60 fps. Exceptional art-direction tutorial showing how to achieve non-Roblox painterly architectural lighting and textures in Studio.

## What the frames show
- **1:21–4:05 (Reference + B&W brushstroke `MaterialManager` trick):** grabs stylized house refs (`1:21.8–1:49.0`), paints vertical rough brushstrokes in Clip Studio Paint (`2:16.3`), hits **`Ctrl+U` -> full Black & White + boosted contrast** (`2:43.6`), uploads into Studio `MaterialManager` (`3:10.9`) with non-organic tiling, and applies to parts so `Part.Color` tints crisp painted brushwork (`3:38.1–4:05.4`).
- **4:32–7:43 (UV-offset decals + Blender shuttered windows):** layers secondary brick/gradient `Texture` overlays using `OffsetStudsU/V` and `StudsPerTile` to create trims/corners (`4:05.4`, `9:05.4`), models arched shuttered windows in Blender (`Smart UV Project` + hand-painted colors, `5:00.0–6:21.8`), and builds the whole structure under **default lighting first** (`6:49.0–7:43.6`).
- **9:05–11:49 (Painterly Lighting, shadow `PointLight` fill & `SurfaceGui` terminator glow):** lowers `EnvironmentDiffuseScale` so shadows darken (`9:05.4–9:32.7`), warms `Ambient` + `ColorShift_Top` (`10:00.0`), hides cool **blue `PointLight`s inside shadowed zones** for painterly bounce light (`10:27.3`), and mounts **`SurfaceGui` white-glow textures (`LightInfluence = 1`) at shadow edges** tinted red/orange (`11:21.8`) to create glowing painterly shadow terminators!

## Technique (my words)
1. **Finish modeling & base colors under default Studio lighting before touching `Lighting`:** stops flashy atmosphere from hiding weak proportions or muddy value contrast.
2. **Author custom `MaterialVariant`s as high-contrast B&W brushstrokes (not pre-baked colors):** lets you reuse one non-repeating painterly material across every wall/trim just by changing `Part.Color`.
3. **Fake Ghibli/Arcane bounce & subsurface terminators cheaply in Roblox:** drop tinted `PointLight`s inside dark shadow pockets, then overlay `SurfaceGui` glow gradients (`LightInfluence = 1`) along sunlit/shadow borders so the bounce fades naturally inside the shadow!

## What I take / fix
- **B&W brushstroke `MaterialVariant` + shadow-pocket `PointLight`s + `LightInfluence=1` `SurfaceGui` terminator strips** is pure Roblox art-direction gold for stylized hubs, villages, and showcases.
- Also great tip: repurpose one brick/splotch `Texture` into custom corner trims simply by tweaking `StudsPerTileU/V` and `OffsetStudsU/V`.
