---
tags: [ui, anime-ui, kekuzav, lesson-review]
status: active
date: 2026-12-09
---

# Kekuzav — "The Greatest Anime UI Tutorial on Roblox" (BeNTYzzQVcA)

Source: `D:\Assets\05 Guides and Research\Roblox UI Study\BeNTYzzQVcA\` (video, captions, transcript-clean.txt). Key frames saving to scratchpad `kek\` (final_a.jpg done). Not yet studied frame by frame; transcript only. Do NOT build until frames are reviewed (see [[study-before-building]]).

Note: the 3-hour masterclass (_6v86vc-9Xc) is about IMPORTING into Studio (Kekui plugin), not designing. Its transcript is saved; use it for the Studio import step.

## Build order (from transcript, timestamps)
1. 00:48 core panel: random shapes, then inner/outer glows in Overlay / Color Dodge / Linear Dodge for texture; style the outline (done ~03:45).
2. 03:58 search bar: black rectangle at low opacity, search icon, placeholder text; anime render (Anime Last Stand style) beside it.
3. 04:39 header: pen-tool sharp warped silhouette; textures clipped inside (claw texture + reflection + shadow); header sits above the search bar (z-index).
4. 09:06 title text inverted: near-black text in the panel's own colour, white stroke.
5. 11:43 close button (lots of iteration).
6. 14:21 sort/filter buttons: curved rectangle + glow; black icon with a stroke set to Overlay.
7. 16:11 stripes/shine on the main panel.
8. 18:48 buttons (Equip Best / Unequip All): gradient overlay + inner glow + outer glow; recolour copies with Hue/Saturation. Bright/glowy = clickable.
9. 21:15 unit stats: Montserrat ExtraBold; box = gradient fill + gradient stroke; vector icon larger than its box; tier label.
10. 24:43 unit grid: curved boxes with stroke + white selection outline; rows recoloured per rarity; leave text room for long names (5 per row instead of 6).

## Frame study (key frames in scratchpad `kek\`)
Canvas 1920x1080 (final crop 1306x734). Layout from header_done.jpg:
- **Main panel** ~670x470 at (410,355): near-black purple fill (#0D0812 → #1A0F24), 4 px white-pink stroke, soft pink-purple outer glow, ~10 px corners. A thin vertical magenta gradient bar runs down the inside of the left edge.
- **Inner containers**: rounded rects (~14 px corners) with a ~3 px muted purple stroke (#3A2442) on pure black; one for the search bar, one for the slot grid.
- **Search**: magnifier icon + "Search..." in Montserrat ExtraBold, both white at **10% opacity**.
- **Header**: separate image that overflows the panel's top-left. White → pink → purple swoosh, sharp claw-like left end with pink halftone dots, a blue flick on the far left, a green flick on the right tail, three white diagonal slash shines near the right. Recolour with Hue/Saturation (he tried +112).
- **Title**: "Inventory", Montserrat ExtraBold, near-black text (#1A0B24, panel colour) with a thick white stroke.
- **Right column**: unit name card ~245x80 (Executioner / Mythical / Lv.25 / Tradable Unit), character render with no frame, 3 stat pills (dark pill, coloured gradient stroke, round icon bigger than the pill, tier label like SSS+ above), and an action card ~245x140 with a 2x3 grid of small gradient pill buttons (Equip green, Favorite orange, Feed red, Upgrade pink, Lock blue, Sell yellow).
- **Bottom bar**: purple checker/halftone strip with 3 pill buttons (Equip Best green, Teams pink, Sell Mode yellow): gradient fill, inner glow, white text with dark stroke.
- **Grid**: 6x3 dark rounded squares; the selected slot is red with diagonal stripes and a white outline. 49/100 count top-right in white.
- **Close**: pink star-burst with a white X, overlapping the panel corner.

## Next
Review the key frames (final_a, header_done, buttons, stats, grid_done) for exact shapes and colours, then rebuild in Figma step by step, showing each step next to his frame.
