# Anime Inventory UI (gfxcomet, xpGabSL3TKM): Photoshop build steps

Source: 1 fps frames in `frames/` (f_NNNN = second N-1), per-minute sheets in `sheets/mMM.jpg`.
The video file has no audio track. See `transcript.txt` for the YouTube audio (it may be music only).
Final clean design is at **15:49**: `final_ref.png` (a crop of the canvas), `ref_1920.png` (scaled to 1920x1080).

## Stages (Photoshop, 00:16-16:00)
| # | Time | Stage | Values seen |
|---|------|-------|-------------|
| 1 | 00:16 | New doc | 1920x1080 px, 100 ppi, RGB 8-bit. Background #111111 (dark grey) |
| 2 | 00:40-02:00 | Main base shape | Pen/polygon parallelogram skewed about 8-10 deg, slanted left and right sides, top edge rising to the right. Fill **#1B1B1B** (seen in the colour picker at 04:43; H0 S1 B11) |
| 3 | 02:00-02:45 | Halftone corners | A halftone PNG (hash-named smart object) is placed on the bottom-left and top-right corners, clipped (Alt-click) to the base, then **inverted with Ctrl+I** so it shows as dark dots, and its edge is soft-erased with a big round brush so it fades inward. Black linear gradients are also clipped for shading at the corners |
| 4 | 02:45-03:30 | Notches / inner panel | Thin white strips (later blue) drawn along the bottom edge with a step notch. A second, darker inner base is offset (the "Base" layers are stacked 4 deep) |
| 5 | 03:30-05:30 | Blue accent rim + tab | Accent colour **#1E92FF** (H209 S88 B100). The rim is a duplicate of the base, filled blue, offset down/left and behind it, so only thick L-shaped edges show at the bottom-left and right sides (with a notch step). Title tab: a skewed parallelogram at the top-left, about 495x110 px at 1920 scale |
| 6 | 05:30-05:40 | Base glow | Duplicate of the base filled #1E92FF, **Gaussian Blur radius 159 px**, placed under everything (gives the large soft blue halo) |
| 7 | 05:40-06:00 | Title text | "Units", white, a heavy rounded font (Fredoka One / Fredoka Bold; he uses Fredoka One for Search too). Halftone clipped on the tab's right side in a lighter blue, and the tab is gradient-shaded (lighter at the bottom-right) |
| 8 | 07:00-07:50 | Close button | A red circle (sampled about #D03231, with a lighter gradient at the top), dark/black outer stroke, white X, at the top-right corner, sitting over the rim |
| 9 | 07:45-11:15 | Search bar + counter | Two dark rounded rects **#282828**, corner radius about 8. "Search a unit" with a magnifier icon (white at about 75%), and "Units: 50/100" in white bold. Font Fredoka One about 22-24 pt at 1920 scale |
| 10 | 11:15-12:45 | Grid cards | Cell: rounded rect with **15 px radius**, fill near-black (#03060B), **Inside stroke** of 1-3 px dark blue (#132029-ish). The selected/first cell has a bright blue inside stroke and an outer glow, with a clipped radial blue glow (#0B2941 at the centre). Labels: "Lv 1" top-left (small, white) and "Naruto" bottom-left (bold, white). Lock icon: Icons8 "lock", iOS 17 Glyph, white, centred. The lock overlay group is at **opacity 75%**, and locked text is dimmed. **5 columns x 2 rows**, laid out with Distribute |
| 11 | 12:45 | Scrollbar | Thin vertical track to the right of the grid, a dark line with a #1E92FF rounded thumb |
| 12 | 13:25 | Lock overlay | Dark fill about 0.3 alpha over the locked cells |
| 13 | 14:00-15:40 | Equip button | A skewed green parallelogram over the bottom-right rim. Gradient from top **#7DF266** to bottom **#5DE147**, dark outline, green outer glow, "Equip" text in white bold with a dark stroke/shadow |
| 14 | 15:50-16:10 | White export | Each piece is filled white and exported: units_MainBase, MainTexture, Accent, ColorBack, BaseShadow, BaseGlow, Title (main/shadow/texture), Equip, Equip_Glow, icons |

Layer order (top to bottom, at 15:49): Scroll, R2, R1 (rows), Units:50/100, Rect, Search (fx), "Search a unit", Rect, Close, Group 1, Shape 1, halftone x2 (clipped), Base (with halftone clipped) x4, Background.

## Final layout geometry (ref_1920.png, px; +/-5)
- Canvas 1920x1080. Background #111111.
- Main panel (skewed parallelogram) bounds: x 320-1615, y 247-850. Top edge from about (420,250) to (1560,250). Bottom about y 840.
- Blue glow halo: extends about 60-90 px outside the panel.
- Title tab "Units": x 361-856, y 203-313 (495x110). Text centred about (640,262) in the tab, cap height about 50 px.
- Close circle: centre (1584,277), radius 45.
- Search bar: x 894-1231, y 292-361 (337x69). Counter: x 1245-1516, y 292-361 (271x69).
- Grid: 5x2 cells of **148x148**, column pitch 170 (gap 22). Columns start at x = 520, 690, 860, 1030, 1200 (grid x 520-1348). Rows at y 399-547 and 568-716 (row gap 21).
- Scrollbar: x 1384-1400, track y 399-718, thumb y 399-465.
- Equip button: x 1117-1404, y 746-848 (about 287x102, skewed about 10 deg). Text "Equip" about 48 px tall.
- Blue rim visible: the left edge strip about x 320-345 (y 560-850), the bottom strip about y 830-850 (x 330-1460), and the right edge x 1585-1620 (y 330-760).

## Sampled colours
#111111 bg, #1B1B1B base, #1E92FF accent (tab #2A96F8, darker side #2C8FE5), #282828 search/counter, #03060B cell, #0B2941 selected glow centre, #D03231 close, #7DF266 to #5DE147 Equip, #2C95F3 scroll thumb.

## Figma translation
- Base shape: a vector polygon (skew with the pen tool, not a rotation). Fill #1B1B1B.
- Halftone corners: place `kek_circle_halftone_*` (or `kek_square_halftone_*`) as image fills inside a frame or a mask group with the base as the mask (= clipping mask). Ctrl+I inversion: use the dark version of the texture, or set the layer to **Multiply** / use a black tint. Erase fade: add a linear-gradient alpha **mask layer** (black to transparent) over the texture inside the mask group. Opacity about 30-60%.
- Clipped black gradients: a gradient rectangle inside the same mask group.
- Blue rim: a duplicate polygon behind the base, offset (-12, +12), fill #1E92FF.
- Base glow: a duplicate polygon, #1E92FF, **Layer blur about 80** (Figma blur is about half the PS Gaussian radius; PS 159 is roughly Figma 80), placed at the bottom. Alternative: a Drop shadow of 0/0, blur 120, #1E92FF at 70%.
- Outer glow (selected cell, Equip): Drop shadow x0 y0, blur 12-20, the same colour at 60-80%.
- Inner glow: Inner shadow x0 y0, blur 10-20, colour, spread 0.
- Inside stroke: stroke with position **Inside**.
- Colour Dodge / Overlay highlights on the tab and Equip: use blend mode Color Dodge / Overlay on white `kek_light_*` or `kek_sparkle_*` images, or a white gradient rectangle, inside the button's mask group.
- Tab halftone: `kek_circle_halftone_3`-style dots in a lighter blue (#5FB5FF), Overlay or Normal at 40%, masked to the tab, faded with a gradient mask toward the left.
- Lock overlay: black rectangle at 30% inside each cell; group opacity 75%.
- Note: `kek_zoomed_halftone_1` is a speed-line burst, not a dot halftone. Do not use it for the corners.
- Fonts: Fredoka One (or Fredoka SemiBold/Bold) for everything.
- Icons: lock = Icons8 iOS17 Glyph (or any white lock glyph). Magnifier: Free Icon Pack `Main/Magnifying Glass`. Pet icons for the filled cells: `D:\Assets\04 Asset Library\BuiltByBit\Roblox UI\Free Icon Pack\Free Icon Pack 3.0.1 (Basic)\Animal\{Bunny,Cat,Dog}\256px\* 1st 256px.png` (there are also Golden and Outline variants). Also `Main/Paw`, `Main/Trash Can`, `Main/Star`.
- Textures folder: `C:\Users\Eriol\figma-mcp\assets\KekUIEssentials` (kek_circle_halftone_1-12, kek_square_halftone_1-5, kek_light_1-3, kek_sparkle_*, kek_rays.webp).

## Studio part (secondary, 17:54-36:55)
ScreenGui frame 1295x611; ScrollingFrame 884x321 + UIGridLayout CellSize 150x150 (converted to Scale) + UIPadding; UIAspectRatioConstraint on Close and Equip. ZIndex order: Glow 0, then Shadow, ColorBack, Main, Texture, Title. White PNGs are tinted with ImageColor3/UIGradient.
