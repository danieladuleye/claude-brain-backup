STUDIED 2026-12-14
# Stylized Texture Painting in Blender 5.1 (`Grant Abbitt`): `Smart UV`, `Gradient` base, `Multiply`/`Screen` sculpting, and `Flat` preview
21:08 (1267.9s) long, 30 fps. Beginner-to-intermediate Blender 5.1.2 texture painting walkthrough creating a hand-painted stylized gravestone (`2K` albedo only, zero lights needed).

## What the frames show
- **0:00–0:04 (Low-poly gravestone + `Smart UV Project`):** insets/extrudes cube (`Apply Scale` first!), chips corners with `Ctrl+Shift+B` vertex bevel + `Auto Merge` + `GG` slide (`2:14.3`), and runs **`Smart UV Project` (`Island Margin = 0.05`)** (`4:28.6`).
- **0:06–0:08 (Texture slot + `Save Image` rule + `Gradient`):** adds a `2048x2048` `Base Color` texture slot (alpha unchecked, mid-grey, `6:42.9`), immediately saves the image via **`Image -> Save As`** (warning that `Ctrl+S` only saves `.blend`, NOT painted textures!), and pulls a front-view **`Fill -> Gradient`** (`8:57.3`, bright top -> dark base).
- **0:11–0:20 (`Multiply` crevices, `Screen` edge highlights & `Flat` shading):** switches Solid Shading lighting to **`Flat`** (`13:25.9`, or plugs Color directly into Material Output) to judge true unlit hand-painted values, carves crevices/cracks/`R.I.P.` text using **`Blend = Multiply`** (`11:11.6`, `17:54.6–20:08.9`), catches light along top/corner rims using **`Blend = Screen`** (`13:25.9–15:40.2`), and blends transitions gently with `Smudge` (`Strength` cautious due to lag).

## Technique (my words)
1. **Use `Fill -> Gradient` (light top, dark bottom) -> `Multiply` (dark dirt/cracks/grooves) -> `Screen` (bright edge rims) as your 3-layer hand-painting formula:** builds believable stylized stone/wood depth in minutes without sculpting or normal maps.
2. **Switch Viewport Shading -> `Flat` while texture painting stylized unlit assets:** prevents studio viewport shadows from tricking you about baked value contrast.
3. **Always `Image -> Save` (`Alt+S` in Image Editor) every session alongside `.blend` `Ctrl+S`:** the asterisk `*` next to `Image` means painted pixels exist only in RAM!

## What I take / fix
- **`Gradient -> Multiply -> Screen` in `Flat` mode (`Smart UV Margin 0.05`)** is the fastest hand-painted asset workflow for stylized Roblox props, crates, and gravestones.
- Avoid wide `Smudge` strokes on `2K/4K` canvases (heavy CPU lag); layer low-strength `Multiply`/`Screen` dabs instead.
