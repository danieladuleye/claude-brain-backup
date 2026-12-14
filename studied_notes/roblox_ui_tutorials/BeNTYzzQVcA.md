STUDIED 2026-12-14
# Anime Tower-Defense Inventory UI in Photoshop: `Color Dodge` glows, inverted strokes, and gradient-on-stroke stats
31:13 (1872.8s) long, 60 fps. Full Photoshop + Roblox Studio architecture walkthrough (`Kek` / `UGN`) building a high-energy anime Tower-Defense unit inventory menu.

## What the frames show
- **0:00–0:09 (Base panel, `Color Dodge` glows & clipped header):** lays out main list + unit inspector split (`0:02:14–0:04:28`), styles borders using **`Overlay` / `Color Dodge` / `Linear Dodge`** inner/outer glows, pen-tools a jagged comic header (`0:06:42`) with clipped pattern textures, and plans importing the header separately at a higher **`ZIndex`** so it overlaps the search bar (`0:08:57`).
- **0:11–0:22 (Inverted text contrast, stat pills & glowing CTAs):** uses **dark UI-tinted text + bright white stroke** (`0:11:11`, inverting cliché white-on-black), paints bright glowing `Equip Best` / `Sell Mode` CTA buttons tinted via `Hue/Saturation` (`0:20:08`), and builds stat containers (`256.2K` in `Montserrat ExtraBold`, `0:22:23`) using gradient fills + gradient strokes + oversized vectors breaking box silhouettes.
- **0:24–0:29 (Rarity grid cells & long-name margin):** fills item slots (`0:24:37`) with diagonal stripe textures, tier gradient frames, and a bouncy white hover outline (`0:26:51`), dropping row count (`6 -> 5` columns) so long unit titles don't overflow, and emphasizing **auto-save** after losing the `.psd` mid-build.

## Technique (my words)
1. **Reserve bright/glowing (`Color Dodge` + gradient) surfaces strictly for clickable CTA buttons (`Equip Best`, `Sell`), keeping background containers dark:** players read visual affordance immediately.
2. **Pair `Gradient Fill` + `Gradient Stroke` on stat pills and let item icons slightly break out of container borders (`ZIndex` + scale > container):** adds cheap 3D depth without cluttering grid padding.
3. **Design grids for worst-case text length (`5` wider slots instead of `6` cramped ones) and export overlapping headers/ribbons as separate `ZIndex` layers for Studio.**

## What I take / fix
- **Photoshop/Figma anime UI recipe (`Color Dodge` inner glows + clipped pattern texture + gradient stroke + `Hue/Saturation` rarity variants + bright CTAs vs dark containers).**
- Keep **UX spacing/name-length headroom** (`5` cols vs `6`) baked into every Roblox inventory template from the start, and enable aggressive auto-save/versioning.
