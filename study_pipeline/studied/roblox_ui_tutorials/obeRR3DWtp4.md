STUDIED 2026-12-14
# Anime Diamond Avatar + Health Bar UI (`Photoshop -> Studio`): baked 45° diamond & white-asset tinting
17:40 (1060.4s) long, 30 fps. Complete Photoshop + Roblox Studio tutorial (`gfxcomet`) building a rotated-diamond anime avatar frame, level diamond, and skewed health bar, then exporting pure-white tintable layers into Studio.

## What the frames show
- **0:00–0:08 (Photoshop diamond avatar & skewed HP bar):** builds square -> rotated **`45°`** (`Ctrl+T`) diamond avatar frame (`02:14.3`) with `3px` stroke + clipped highlights, polygonal skewed HP bar (`Shift`-clicked corners, `04:28.6`) with clipped `45%` shadow edge, tucked dark `45°` level badge (`06:42.9`), and angular decorative silhouette spikes (`08:57.3`).
- **11:11–15:40 (Pure-white export -> Studio `657x209` assembly):** exports pure-white `Anime_Avatar`, `Anime_Avatar_Glow` (knocked out cleanly inside frame), `Anime_Avatar_Ring`, `Anime_Level`, `Anime_Back` (`545x163`), and `Anime_Health` (`557x97`, keeping the `45°` diamond pre-rotated in the PNG so Studio never handles rotated UI frame headaches), then tints every layer live via `UIGradient` + `Scale` (`13:25.9–15:40.2`).

## Technique (my words)
1. **Bake `45°` diamond rotations inside the PNG export rather than rotating `Frame.Rotation = 45` in Roblox Studio:** rotated Roblox UI elements clip awkwardly inside `ClipsDescendants`, jitter on resize, and fight `UIAspectRatioConstraint`.
2. **Use `UIGradient` over pure-white `Avatar_Ring` & `Health` PNGs in Studio:** lets you color-code rarity tiers (orange/gold, green/red HP) or low-HP color shifts in Luau without extra uploads.

## What I take / fix
- **Keep angled/rotated HUD shapes baked horizontally in Photoshop/Figma, export white, and drive `UIGradient` + `Scale` inside a `Canvas` container in Studio.**
- Combine with `UIGradient.Transparency` or clipped fill inner frames when animating HP drop.
