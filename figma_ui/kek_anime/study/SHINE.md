# SHINE.md - Kek header metal + toned-down button shine

Sources: Kek frames 1 fps (frame N = second N), transcript 4:00-9:00, ref_1920_hq.png, v7.png.
Mock render: shine_compare.png (script: scratchpad mock.py; PIL, 4x supersampled).
External tutorials were not needed: Kek's dialogs explain the effect.

## What Kek actually does to the header (read off frames)
| t | frame | on screen |
|---|---|---|
| 5:30 | f_0330 | Layer 9 (silhouette) Color Overlay Normal 100% #12081A-ish dark, then white/lavender silhouettes stacked over it |
| 5:45 | f_0345 | drags a HARD white->black gradient band across the blade, then warps it into a streak (light/dark bands with sharp edges) |
| 6:15 | f_0375 | "Layer 9's Gradient Fill": Gradient Overlay **Overlay 37%**, black/white **Reversed**, Linear, **angle 0**, scale 85 (light left, darker right) |
| 7:00 | f_0420 | kek_circle_halftone_3 copy: Gradient Overlay **Overlay 20%, Reflected, angle 90, scale 54, Reverse** (bright horizontal centre band through the dots) |
| 7:00 | transcript | claw texture clipped, duplicated as a reflection + a shadow |
| 7:47 | | 3 glimmer slashes with soft white glow |

## Why it reads metallic
1. **Hard-edged horizontal bands** (warped streaks), not soft blobs: near-white upper band, mid violet band, deep #5A19AA underside streak. Sharp light/dark transitions = reflected environment = chrome/foil. Ours is one flat pink with a fuzzy halftone, so it reads as plastic.
2. **Crisp white rim along the top edge** + white outline round the whole silhouette, and a darker rim on the underside.
3. **Reflected (mirrored) vertical gradient** in Overlay mode puts a bright band through the middle that fades both ways.
4. Contrast range: pure white (255,249,250 at the top band) down to ~#7A1FB8; ours never gets near white inside the body.
5. Edges are clean vector edges (ours are jagged/fuzzy: retrace path, no blur on the silhouette, no feathered halftone bleeding past edges).

## Figma recipe: header blade
Make a FRAME (clipsContent) or group with the traced path as `isMask=true` bottom child; everything below goes above the mask. Size W x H = blade bbox.
1. `Base`: path fill GRADIENT_LINEAR L->R, gradientTransform `[[1,0,0],[0,1,0]]`, stops 0 #EAD2F3, .35 #F9D1F5, .65 #F47DF8, .85 #C040E0, 1 #7A1FB8.
2. `Band_Light` (vector polygon, full width, y 0.30-0.45 of H, slanting ~2deg down to the left): fill #FFFFFF opacity .45, NORMAL, no blur. Hard edges.
3. `Band_Mid` (y 0.52-0.64): #9640D2 opacity .65, NORMAL. `Band_Deep` (y 0.66-0.78, thicker at the right/hook): #5A19AA opacity .8. Warp them by giving each polygon 4-6 points following the blade's curve; their edges stay sharp.
4. `TopRim`: duplicate the path, fill none, stroke #FFFFFF 3px INSIDE, opacity 1, plus on the same node INNER_SHADOW #FFFFFF a.9 offset (0,4) radius 2 spread 0 -> bright lip along the top edge only.
5. `BottomRim`: on Base add INNER_SHADOW #46106E a.8 offset (0,-4) radius 2.
6. `Sheen` (Kek's Reflected Overlay): rect full size, GRADIENT_LINEAR vertical, gradientTransform `[[0,1,0],[-1,0,1]]` (top->bottom), stops 0 white a0, .32 white a.35, .45 white a0, 1 white a0, blendMode OVERLAY.
7. `Darken_R` (Kek's angle 0 Overlay 37%): rect, GRADIENT_LINEAR L->R `[[1,0,0],[0,1,0]]` stops 0 white a.37, 1 black a.37, blendMode OVERLAY.
8. Halftone: keep only on the tip + hook, opacity .35, blendMode OVERLAY (not NORMAL), with Sheen applied over it; no blur.
9. Claw texture (placeholder if missing): two copies, one white opacity .35 OVERLAY offset (0,-3), one #3A0A5A opacity .5 MULTIPLY offset (0,+4).
10. Outside the mask: path copy with stroke #FFFFFF 4px OUTSIDE, then DROP_SHADOW #000 a.45 offset (0,4) radius 0 (hard) for the cut-out look. Glimmers stay as they are (DROP_SHADOW white a.6 r 8 for glow).

## Buttons: what to tone down (v7 vs Kek, crop y 815-880)
- v7 white wash is too opaque and too hard at its lower boundary (Teams has a flat white strip). Kek's wash peaks ~85% top-left and fades over ~1/3 of the height on a diagonal.
- v7 slash is too thick/bright and sits like a sticker; Kek's is thin, ~40-50%.
- v7 has a visible pale rim/halo; Kek's glow is barely visible against the panel.
- Kek's colour region is more saturated at the bottom-right corner (Overlay -9deg deepen) - keep that, drop extra satin.

## Figma recipe: button 197x58 (green)
Frame r9 clipsContent, fill #2FE63A.
1. `Wash`: polygon (0,0)-(162,0)-(122,36)-(0,41), fill #FFFFFF opacity .85, LAYER_BLUR radius 14 (or soften with GRADIENT_LINEAR white a.85 -> a0 along transform `[[0.55,0.83,0],[-0.83,0.55,0.4]]`).
2. `SatinBand`: ellipse 118x15 at (30,42), #8DFA94 opacity .25, LAYER_BLUR 10.
3. `Slash`: polygon (177,0)(187,0)(167,58)(157,58), white opacity .45, LAYER_BLUR 1.5.
4. `Deepen`: rect full, GRADIENT_LINEAR `[[0.988,0.156,0],[-0.156,0.988,0.08]]` black a0 -> a.18, OVERLAY.
5. Frame effects: INNER_SHADOW #0A6E1E a.5 offset (0,-3) r2 (bottom rim); INNER_SHADOW #FFFFFF a.35 offset (0,1) r1 (top lip); DROP_SHADOW #000 a.35 offset (0,3) r0. Remove the outer halo or set it to a.25 r12.
Colours for others: pink #DE28DE / rim #6E0A78 / satin #FA96FA; gold #F8B628 / rim #965A0A / satin #FFE18C.
