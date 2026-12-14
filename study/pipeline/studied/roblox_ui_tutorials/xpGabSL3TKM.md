STUDIED 2026-12-14
# Full Anime Inventory UI (`Photoshop -> Studio`, `gfxcomet`): bottom CTA ergonomics, 9-layer white export, and `Scale` grid
36:55 (2215.0s) long, 30 fps. Complete production walkthrough designing a blue-accented anime `Units` inventory in Photoshop and building a responsive multi-device layout in Roblox Studio.

## What the frames show
- **0:02–0:17 (Photoshop design & thumb-zone CTA):** draws `#1B1B1B` notched frame (`02:14.3`) with inverted erased halftone corners (`Ctrl+I`), builds glowing blue `Units` header (`04:28.6–08:57.3`), red stroked circular Close (`X`) + Search (`Fredoka One`, `11:11.6`), `5-per-row` rarity grid cards (`Inside` gradient stroke, clipped radial glow, dark `0.3` Lock overlay `13:25.9`), and mounts the glowing green **`Equip`** CTA at the **bottom** (`15:40.2`) for mobile thumbs.
- **0:17–0:35 (White export -> responsive `1295x611` Studio build):** exports white modular PNGs (`units_main_base`, `main_texture`, `accent`, `color_back`, `base_shadow`, `base_glow`, `title_main/shadow/texture`, `equip`, `equip_glow`, `icons`, `17:54.6`), assembles in Studio (`20:08.9–26:51.9`) using **`ScrollingFrame` (`884x321`) + `UIGridLayout` (`150x150` -> `Scale`) + `UIPadding`** (`31:20.5–33:34.9`), and locks **`UIAspectRatioConstraint`** on Close & Equip buttons checking tablet/phone fit (`35:49.2`).

## Technique (my words)
1. **Place primary action CTAs (`Equip`, `Summon`, `Buy`) along the bottom frame border specifically for mobile thumb ergonomics.**
2. **Use `Inside` stroke alignment on grid item cards + `0.3` dark Lock overlay + white export (`#FFFFFF` layers tinted via `ImageColor3` / `UIGradient` in Studio):** gives crisp non-overlapping grid cells and unlimited color skins from 1 upload set.
3. **Convert `UIGridLayout.CellSize` (`150x150` -> `Scale`) + attach `UIAspectRatioConstraint` to circular (`X`) and skewed (`Equip`) buttons** before testing across phone/tablet emulators.

## What I take / fix
- **Complete Photoshop-to-Studio UI production checklist** (`Halftone corner fade` -> `Bottom CTA` -> `White 12-asset export` -> `ScrollingFrame + Scaled UIGridLayout + UIAspectRatioConstraint on circles/skewed buttons`).
- Notice also keeping `ZIndex` explicit (`Glow` at `0`, `Shadow` -> `ColorBack` -> `Main` -> `Texture` -> `Title` above).
