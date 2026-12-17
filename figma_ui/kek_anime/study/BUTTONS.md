# Kek bottom / inspector buttons: teardown + Figma recipe

Segment: **18:45 - 20:00** (frames f_1125 - f_1200). Video frames are already 1920x1080, so no re-extraction was needed.
Images: `btn_dlg_<frame>.png` (dialog crops), `btn_step_<name>_<frame>.png` (canvas at each step, half-res),
`btn_final_*.png` (4x crops from ref_1920_hq), `btn_final_row.png`, `btn_final_insp.png`, `btn_render.png`, `btn_compare.png`.
Renderer: `tools/render_btn.py`.

## 1. What he actually does (timeline)

| t | frame | step |
|---|---|---|
| 18:46-18:50 | 1126-1130 | Rectangle tool, plain **white** rectangle under the panel. He duplicates it to 3 boxes (Equip / Teams / Sell slots) to test the layout, then keeps one. |
| 18:54 | 1134 | The rectangle is filled flat **magenta/violet (~#C040E0)**. This is `Rectangle 6`. |
| 18:55-18:59 | 1135-1139 | Layer Style on Rectangle 6: **Gradient Overlay, Overlay, 66 %, black->white, Linear, angle 90, scale 132** (`btn_dlg_1136.png`). Result: dark bottom, light top (vertical shading). |
| 19:00-19:05 | 1140-1145 | Adds an **Inner Shadow**, then right-click > *Create Layers*: the effects become clipped raster layers `Rectangle 6's Gradient Fill` and `Rectangle 6's Inner Shadow` (visible in `btn_dlg_1171.png`). |
| 19:06-19:11 | 1146-1151 | Text "Equip Best", Montserrat ExtraBold-ish, white, **Stroke** effect (dark, ~3 px at 197 px width). |
| 19:12-19:29 | 1152-1169 | Brush: paints soft white glows / slashes on new clipped layers **Layer 39, 40** (and 41 at first) over the button - "carving out nice little glows" (transcript 19:00). This is where the white top-left and the slash at the right end come from: **hand painted**, not an effect. |
| 19:31 | 1171 | Layers panel: `Group 5` = text + Layer 41/40/39 + the two rasterized fx layers clipped to Rectangle 6. Group blend shown as Overlay in dropdown while browsing. |
| 19:32 | 1172 | **Group 5 > Gradient Overlay: Color Dodge 100 %, black->white, angle 90, scale 10** (`btn_dlg_1172.png`). Scale 10 = an almost hard step at mid-height: top half dodged to near white, bottom half untouched. This is the bright upper half. |
| 19:33-19:34 | 1173-1174 | Merges the group's art to **Layer 41** (Rasterize Layer Style / merge, `btn_dlg_1173.png`). Layer 41 style: **Gradient Overlay Overlay 100 %, angle -9, scale 116** (`btn_dlg_1174.png`) - left-to-right darkening so the right end is more saturated. |
| 19:35 | 1175 | Tries Gradient Overlay Overlay 55 %, angle 180, scale 107 (experiment, superseded by -9 / 116). |
| 19:36-19:37 | 1176-1177 | **Satin**: Normal, black #000000, 47 %, angle 90, distance 9, size 0, contour linear, **Invert** on. Gives the darker/lighter horizontal banding inside the colour region. |
| 19:38-19:40 | 1178-1180 | **Outer Glow**: tried 18 % size 62 range 61, then final Normal 59 %, #F020E0, Softer, spread 0, size 16, range 100. |
| 19:41-19:42 | 1181-1182 | **Drop Shadow**: Normal #1A0A22, 100 %, angle 90, distance 0, **spread 13, size 13**, knock-out on -> this is the dark outline ring. |
| (STEPS.md) | | Bevel & Emboss Inner, Smooth, depth 1000, Down, size 18, soften 14, angle 102, alt 37 (read in an earlier pass; dialog not in the crops above). |
| 19:51 | 1191 | **Layer 42** above Layer 41, blend **Color Dodge, fill 77 %** - another painted white shine pass. |
| 19:52-20:00 | 1192-1200 | Duplicates to Teams / Sell Mode and the inspector 2x3, recolours with **Hue/Saturation**. |

Key takeaway: the look is **50 % hand-painted brush glow** (Layers 39/40/42) and 50 % effects. The white top + diagonal colour region is NOT a gradient you can read off a dialog; it is painted then dodged.

## 2. Final button anatomy (btn_final_equip.png, 197x58)

Top to bottom:
1. **Text**: white, heavy geometric sans (Montserrat Black/ExtraBold ~24 px), dark (#100814) stroke ~3 px outside, no visible drop shadow. Centred, slightly above middle.
2. **Corner slash** (right end, x 0.82-0.94): a slanted white edge running from top (x~0.93) down-left to (x~0.82, y~0.6). Right of it the colour reaches nearly to the top; left of it is white.
3. **White region**: top ~65 % on the left, pure #FAFEFA. Below it a pale tint fade (#D0FAC8 -> #A0FCA0) about 10 px tall.
4. **Colour band**: bottom ~30 %, near-horizontal boundary rising slightly to the right (y 0.74 at left -> ~0.6 at x 0.8), then the slash takes it to the top. Saturated colour at edges (#2FFE3A), lighter in the lower middle (#8DFA94) = inverted satin band.
5. **Outline**: dark #1A0A22, ~2-3 px visible ring, rounded corners r ~9.
6. **Glow**: soft magenta #F020E0 halo 59 %, ~16 px, mostly lost against the purple panel.
7. Bevel: very subtle; a faint darker inner rim at the bottom edge only.

Sampled colour-band colours (from ref_1920_hq):
| button | pure band colour | pale tint |
|---|---|---|
| green (Equip Best, Equip) | #30F83C | #B0FDA8 |
| pink/magenta (Teams, Upgrade) | #E030D8 | #F4B0F0 |
| yellow (Sell Mode, Sell) | #F8C030 | #FCE8B0 |
| red (Feed) | #F04050 | #FCB8C0 |
| orange (Favorite) | #F89040 | #FCD8B8 |
| blue (Lock) | #40A0F0 | #B8E0FC |

## 3. Figma recipe (197x58; inspector 155x48: scale all x by 0.787, y by 0.828)

Frame `Btn` 197x58, clipsContent=false. Inside:

1. **Glow+Outline** - rectangle 197x58, r 9, fill #1A0A22, effects:
   - DROP_SHADOW #1A0A22 a1, offset 0,0, radius 3, spread 3 (outline ring; PS spread13/size13 at this scale).
   - DROP_SHADOW #F020E0 a0.45, offset 0,0, radius 16, spread 0 (outer glow).
2. **Clip frame `Face`** 197x58, r 9, clipsContent=true, containing:
   a. `Base` rect full size, SOLID band colour (green #30F83C).
   b. `WhiteWash` VECTOR (SVG path), fill white SOLID, plus LAYER_BLUR 3:
      `M0 0 H185 L161 36 L0 44 Z` (white polygon: full top, boundary y 44 at left rising to y 36 at x 161, then up the slash to x 185 at the top).
   c. `Tint` VECTOR same shape offset down 8 px, fill white opacity 0.45, LAYER_BLUR 6 (pale halo above the band).
   d. `SlashLine` VECTOR line from (184,0) to (160,36), stroke white 2 px, opacity 0.9, LAYER_BLUR 0.5.
   e. `SatinBand` ELLIPSE 120x14 at (30,46), fill white opacity 0.30, blend NORMAL, LAYER_BLUR 6 (lighter strip in lower middle; Satin-invert emulation).
   f. `SideDeepen` rect full size, GRADIENT_LINEAR black a0 -> black a0.18 left-to-right at angle -9 deg, blend OVERLAY. gradientTransform for ~-9 deg horizontal: `[[0.988,0.156,0],[ -0.156,0.988,0.08]]` (Layer 41 Gradient Overlay -9/116).
   g. `BevelDown` (emulate PS Bevel Down): INNER_SHADOW on Face rect: #000 a0.18 offset 0,-2 radius 3 (dark bottom rim) + INNER_SHADOW #FFF a0.6 offset 0,2 radius 2 (bright top rim). Keep subtle - his bevel barely shows.
3. **Label** TEXT "Equip Best", Montserrat Black 24, fill #FFFFFF, centred at y 27; stroke #100814 3 px OUTSIDE (strokeAlign OUTSIDE). Optional DROP_SHADOW #100814 a0.6 offset 0,2 radius 0.

Colour variants: change only `Base` fill (table above). Everything else is white/black so it recolours like his Hue/Sat duplicates.

No Color Dodge needed in Figma: the dodge+painted glow result is just "white polygon over colour", which Figma does exactly.

## 4. Proof

`btn_compare.png`: left = his button 4x, right = `tools/render_btn.py` render of this recipe (4x).
Matches: white top-left, near-horizontal colour band at bottom rising to the right, colour climbing to the top past the right-end slash, pale tint fade, dark outline, white text with dark stroke.
Remaining differences (honest):
- His white->colour transition is softer and more painterly (brush), with uneven streaks; mine is a clean blurred polygon.
- His slash reads as a bright white wedge edge; in my render the slash line is weak - bump SlashLine opacity/width in Figma.
- Font: render uses Arial Black (no Montserrat installed); his letters are rounder.
- Glow is understated in both; bevel effect barely visible in his, so I kept it minimal.
- Gradient colours inside the editors were black->white only (no colour stops) in every dialog seen.
