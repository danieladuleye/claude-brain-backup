# Kek anime TD inventory UI: rebuild steps (BeNTYzzQVcA, 31:13)

Source: `D:\Assets\05 Guides and Research\Roblox UI Study\BeNTYzzQVcA\BeNTYzzQVcA.mp4` (1920x1080, no audio track). The transcript comes from the YouTube captions (`.en.vtt`), not from whisper: `transcript.txt` (per line) and `transcript_bymin.txt` (one paragraph per minute).
PS canvas 1920x1080. **ref_1920.png** is the FINAL RESULT frame at 30:31, cropped to (289,236)-(1630,920) and upscaled x1.432. All coordinates below are in ref_1920 space (1920x979).
Kek speaks very few numbers. The values below come from Layer Style dialogs read off frames; the frame time is in brackets.

## Stages
1. **0:46-2:00 Base shapes.** Main panel (large rect) and inspector (small rect) on a grey #3D423C bg. Fill is near-black violet #0F0714 (the centre reads #020204).
2. **2:00-3:00 Panel border glow stack** ("overlay, color dodge or linear dodge" [1:20]):
   - Panel layer: **Inner Glow** Linear Dodge (Add), 15%, white, Softer, Edge, choke 0, size 79 px [2:05]. Plus an Inner Shadow.
   - The outer stroke is a separate layer ("Rectangle 2's Outer Stroke", black). The outer glow is a separate layer ("Outer Glow", fill #B070E0-ish lavender).
   - Clipped "Inner Shadow" copies, each with **Gradient Overlay** Overlay 100%, Reverse, Linear, angle 55, scale 95 [2:01].
   - Side bars (rect copy): Stroke + Inner Shadow + Inner Glow Linear Dodge 8%, size 75 [2:44].
   - The stroke reads as a thick white/lavender line (#D6A3DB) with a pink-violet gradient running along it. Corners about 12 px radius, the 1 px live shape stroke [3:57].
3. **3:25 Bottom grid texture.** Purple square grid (diagonal checker, #310D4D to #8A2BD0) clipped into the bottom strip of the panel, layer mode **Color Dodge** [3:26]. It is a kek_square_halftone, faded upward.
4. **3:47-3:57 Glimmer stripes on the panel border.** Dashed "Layer 5 copy" lines set to **Color Dodge**. "Layer 6" glimmer bars set to **Overlay**: thin white slanted bars clipped to the border.
5. **4:00 Search bar.** Black rect at low opacity (search fill #000304, about 60%). Hand-made magnifier icon. Placeholder "Search..." in grey #3A3F45, Montserrat ExtraBold about 34 px.
6. **4:30-8:00 Header (pen tool, see shapes.json `Header_Blade`).** Kek warps a rough shape, then pen-tools the jagged comic blade and refines its silhouette [4:30-5:10]. White silhouette first, then lavender. Inside it:
   - A gradient L->R: #EAD2F3 (left) -> #F9D1F5 -> #F47DF8 -> #C040E0 -> #7A1FB8 (right, the purple underside streak).
   - Warped light streaks clipped to the blade (darker violet sweeping bands).
   - A **circle halftone** dot pattern clipped to the left tip and right hook (pink dots at about 40% opacity) [7:28].
   - A "claw" texture from his free pack, clipped, duplicated as a reflection and a shadow [7:00]. The dark offset copy is `Header_Shadow`.
   - **Glimmers** [7:47]: 3 white slashes slanted about 65-70 deg from horizontal. LEFT is the longest and thickest (~13 px wide, from (790,135) to (715,290)). MIDDLE is thinner (~6 px). RIGHT is the skinniest and shortest (~4 px, (836,150)->(815,262)). They are not evenly spaced. Each has a soft white outer glow, and a halftone sits on each side of the group (halftone -> glimmer -> halftone).
   - The header is imported as a separate image with a higher ZIndex so it overlaps the search bar [8:00]. Kek later removes the yellow and green side colours.
7. **9:00 Title text.** "Inventory": the colours are inverted, so a dark fill (#12081A, the panel colour) with a thick white stroke. Rounded heavy font (Fredoka One / Luckiest-style; the counter uses Montserrat ExtraBold). About 56 px cap height.
8. **11:00-13:00 Close button.** Red splat #E61569 (pen tool, `Close_Splat`), white X, white stroke, slight rotation. It overlaps the panel's top-right corner.
9. **14:00 Filter and lock buttons.** 70x70 rounded squares (r 10). Gradient white (top) -> #D17EE6 -> magenta #C000E0 (bottom), with a glow. The icon is black, its stroke set to **Overlay** mode so it blends into the button [14:20].
10. **15:00 Counter "49/100".** "49" is white, "/100" is purple #B040C0 to #56005F, Montserrat ExtraBold about 44 px.
11. **16:00 Panel shine stripes.** Diagonal light stripes at low opacity on the left side of the main panel.
12. **18:00-20:00 Buttons** (Equip Best, Teams, Sell Mode; inspector Equip, Favorite, Feed, Upgrade, Lock, Sell). Base shape is a slanted-corner rect. Layer 41 styles [19:31-19:42]:
   - Gradient Overlay **Overlay** 100%, angle -9, scale 116.
   - Satin Normal, black, 47%, angle 90, distance 9, size 0, Invert.
   - Outer Glow Normal 59%, #F020E0, Softer, spread 0, size 16.
   - Drop Shadow Normal #1A0A22, 100%, distance 0, spread 13, size 13 (this acts as the dark outline).
   - Bevel & Emboss Inner Bevel, Smooth, depth 1000, Down, size 18, soften 14, angle 102, altitude 37.
   - Group: Gradient Overlay **Color Dodge** 100%, angle 90, scale 10 (the hard top shine).
   - Plus carved white glimmer slashes on the right end.
   - Text is white with a dark stroke (Equip Best has stroke effects).
   - Colour variants are made with **Hue/Saturation** [20:00]: green #39E040 / magenta #E040E0 / yellow #F8C030 / red #F04050 / orange #F89040 / blue #40A0F0.
13. **21:00-23:00 Stat pills** (256.2K / 18.5s / 144). Montserrat ExtraBold about 40 px, white with a dark stroke. The box is opaque. A gradient fill sits under it (green #0A6C43 -> white-ish right) and a **gradient stroke** (3 px, green -> yellow -> purple) runs around it. The icon vector is bigger than the pill and breaks its silhouette. A tier label (SSS+, A+, B+) sits on top of the stroke, coloured per tier. Duplicate and recolour per row (green / pink-gold / blue-purple).
14. **24:00-29:00 Unit slots.** About 125x125 rounded squares. Inner fill is diagonal stripes in the tier colour. The frame is a tier gradient stroke (red #E0305A / gold #F8B655 / green #B6FF52). Selected state adds a white outline with a 6 px gap. Each slot has a rarity icon top-left (blood drop, yin-yang, fire), "Lv. 24" small, and the name "X Assassin" in white with a black stroke at the bottom. Kek advises 5 columns instead of 6 so long names fit. Row tiers: mythical, legendary, uncommon.
15. **Inspector.** Title card: "Executioner" in white, Montserrat ExtraBold about 40 px. "Mythical" #E0206A. "Lv. 25" lavender. "Tradable Unit" #ABD867. Same glow border as the panel. Star and lock icons, the unit render, then a button grid of 2x3.

## Layout (ref_1920 px)
| element | x | y | w | h |
|---|---|---|---|---|
| Main panel (outer stroke) | 215 | 198 (left part ~262 under header) | 1030 | 717 |
| Header blade bbox | 62 | 102 | 940 | 203 |
| "Inventory" text | 205 | 160 | 270 | 60 |
| Counter 49/100 | 995 | 218 | 155 | 45 |
| Close splat | 1160 | 150 | 118 | 112 |
| Search bar | 248 | 278 | 492 | 62 |
| Filter btn / Lock btn | 762 / 848 | 274 | 70 | 70 |
| Slot list container | 250 | 365 | 965 | 420 |
| Slot grid | first slot 270,382; size 128x128; pitch x 153.5, y 152; 6 cols | | | |
| Scrollbar | 1188 | 385 | 8 | 105 |
| Bottom grid strip | 220 | 795 | 1020 | 115 |
| Bottom buttons | Equip Best 408,830 / Teams 632,830 / Sell Mode 856,830 | | 197 | 58 |
| Inspector title card | 1286 | 196 | 390 | 133 |
| Star icon / lock icon | 1295,350 / 1300,425 | | 60 | 60 |
| Unit render | 1290 | 360 | 380 | 340 |
| Stat pills (3) | 1640 | 365 / 443 / 520 | 225 | 58 |
| Inspector button box | 1286 | 700 | 390 | 218 |
| Inspector buttons 2x3 | col x 1315 / 1490; row y 725 / 787 / 849 | | 155 | 48 |

## Pen-tool shapes
`shapes.json`: Header_Blade, Header_Shadow, Close_Splat, Main_Panel (notched top-left under the header), Glimmer_L/M/R. Each has `points` and `svg` path data. The overlay that checks them is `shapes_overlay.png`; the script that writes both is `shapes_src.py`.

## Figma translation
- Color Dodge -> blendMode COLOR_DODGE. Overlay -> OVERLAY. Linear Dodge (Add) -> LINEAR_DODGE.
- Outer glow -> DROP_SHADOW with offset 0/0, radius = size, spread = spread, and the glow colour/opacity.
- Inner glow -> INNER_SHADOW with offset 0/0, radius = size (white, 15%, blend LINEAR_DODGE if supported).
- PS drop shadow with spread 13 / size 13 -> DROP_SHADOW with spread ~6, radius 13. It gives the dark outline.
- Satin (invert, 47% black) -> INNER_SHADOW 0/9 black 40%.
- Bevel Inner -> INNER_SHADOW 0/-4 white 50% plus INNER_SHADOW 0/4 black 30%.
- Gradient stroke -> stroke with a GRADIENT_LINEAR paint. Inside vs outside: panel and slot strokes are INSIDE; title text stroke is OUTSIDE (in Figma, use a duplicate text with a stroke behind it).
- Layer blur on imported SVG frames does not render. Use DROP_SHADOW for the glimmer glows instead.
- Clipping -> put the texture in a frame with clipsContent, or use the shape as a mask.

## Local assets
- Halftones: `C:\Users\Eriol\figma-mcp\assets\KekUIEssentials`. Circle halftones kek_circle_halftone_1-12 go on the header tip and hook and either side of the glimmers. Square halftones kek_square_halftone_1-5 make the bottom grid strip (Color Dodge). Also there: sparkles, light (shine), slash (glimmers), rays. kek_zoomed_halftone_1 is speed lines (optional panel stripes).
- Icons: `D:\Assets\04 Asset Library\BuiltByBit\Roblox UI\Free Icon Pack\Free Icon Pack 3.0.1 (Basic)`, for search, filter, lock, star, trophy, X, fire, drop and hourglass. Index of all assets: `C:\Users\Eriol\claude-brain-backup\research\inventory\UI_ASSET_INDEX.md`.
