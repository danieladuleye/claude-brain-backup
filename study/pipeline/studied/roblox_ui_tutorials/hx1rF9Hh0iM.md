STUDIED 2026-12-14
# Pixel UI Mastery (`Kakuza`): Photoshop `Pencil` + `Symmetry`, `2px` Strokes, and Deepwoken/Rogue RPG HUDs
1:36:54 (5814s) long, 30 fps. Exhaustive Photoshop tutorial + live tablet speed-build crafting crisp pixel-art RPG hotbars, inventories, leaderboards, and party frames (*Rogue Lineage* / *Deepwoken* style).

## What the frames show
- **0:00–0:21 (Dark grunge backdrop + `Pencil` vs `Brush` + `Dual Axis Symmetry`):** layers mirrored grunge textures (`Sharpen` + `Overlay` + `Ctrl+I`, `00:04:16`), explains why pixel UI requires Photoshop/Photopea **`Pencil` (`1px`)** instead of Figma vectors or soft anti-aliased `Brush`, puts a **`2px` Black `Stroke` layer style** on the active draw layer, and activates **Photoshop `Symmetry` (`Dual Axis` for square slots, `Vertical` for wide headers, `00:08:28–00:12:40`)**.
- **0:25–1:03 (Hotbar, Inventory, Leaderboard & Party frames):** builds 1px borders cleanly via `Marquee -> Fill -> Select -> Modify -> Contract (1px) -> Delete`, pairs **`Alagard`** (`28–30px`, `2px` stroke) with `5px`-spaced hotbar slots (`00:16:51`), masks glassy `7%` opacity diagonal shines inside `50%` opacity boxes (`00:33:38`), warns to keep **`Outer Glow` Blend Mode = `Normal`** (since Roblox doesn't render Photoshop `Screen`/`Linear Dodge` UI blend modes), fades `Motion Blur` bars behind leaderboard/party rows (`00:42:01`), and adds `Bevel & Emboss` diamond badges (`00:46:13`).
- **1:07–1:36 (Advanced Demon/Dark-Fantasy RPG Inventory):** draws a full framed inventory (`01:15:35–01:23:58`) with glowing-eye character preview, ornate corner flourishes, and rarity grid using only `Pencil`, `Symmetry`, `2px` stroke, and subtle outer glow (`01:28:10–01:36:33`).

## Technique (my words)
1. **Use `Pencil` (`1px`) + active `2px Black Stroke` Layer Style + `Symmetry` (`Dual Axis` / `Vertical`) in Photoshop/Photopea:** every freehand corner flourish draws its outline automatically and mirrors cleanly on all 4 corners without pixel blur (`anti-aliasing`).
2. **Use `Normal` blend mode on `Outer Glow` (`~10%` opacity) and test dark UIs at ~`60–70%` fill opacity:** avoids exporting blend modes Roblox Studio can't reproduce while keeping game worlds subtly visible behind HUD panels.
3. **Reserve corner filigree strictly for outer frame corners (`1px` border via `Contract 1px -> Delete`), leaving grid insides clean and uncluttered; leave Roblox top-right clear for core topbar UI.**

## What I take / fix
- **`Pencil (1px)` + `2px Black Stroke` + `Symmetry (Dual Axis / Vertical)` + `Normal` blend glow + `Alagard` font** is the complete pixel/RPG UI playbook.
- When importing pixel UI into Roblox Studio, set `ImageLabel.ResampleMode = Enum.ResamplerMode.Pixelated` so `1px` crisp edges never turn blurry on scaled displays!
