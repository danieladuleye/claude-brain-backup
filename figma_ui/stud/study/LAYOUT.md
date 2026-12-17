# Layout: Kek stud UI (ref_1920.png = 1920 x 1450)

- `ref_1920.png` is cropped from the outro (t=3689.25 s) after a 0.32° straighten. Crop box (20,8)-(1424,1068), scaled by 1.3675. Copy: `C:\Users\Eriol\figma-mcp\assets\ref_stud\ref_1920.png`.
- **Ref to Figma slide (1920x1080 frame):** `slide = ref / 1.3675 + (10, 8)`, about ±3 px. Check: the currency text sits at ref y 1351, which gives slide 996 (the panel said Y 999). Stroke and line widths in ref = Figma px x 1.37 (5 px outline = 6.8 ref px).
- The boxes below are **outline bboxes including the black stroke** (from dark-pixel components). Exact plate, strip and outline rects for every element are in `shapes.json` (made by `shapes_src.py`).
- The outro has a vignette that darkens the top and left. **Colours are taken from the in-Figma frames** (`frames\t_2660.png`, `end_3671.png`) where possible.

| Element | ref x0,y0 to x1,y1 | slide approx (x,y,w,h) | Plate gradient (top to bottom) / strip / inner stroke |
|---|---|---|---|
| SellButton | 696,10 to 1071,119 | 519,15,274,80 | #E86264 to #D92C2E / #8A1A1C / #FF8080 4 |
| BaseButton (bigger, centre) | 1090,11 to 1511,131 | 807,16,308,88 | #73F25C to #1DE435 / #138A22 / light green 4 |
| ShopButton | 1529,11 to 1904,119 | 1128,16,274,79 | #11D1F7 to #14A1F1 / #0A5E8C / light cyan 4 |
| Top button labels | "Sell" "Base" "Shop" centred | size 45 | white, stroke 4 out, shadow Y4 |
| ShopFrame / BaseBackground | 697,207 to 1904,1299 | 520,159,883,799 | #000000 ~50%, stroke 5 outside |
| Header plate+strip | 703,214 to 1746,372 | 524,164,763,115 | #37C9DA to #0B9AF4 / #196179 / #5FE3F0 4; stud tile Normal |
| "SHOP!" | 735,248 to 1029,323 | 547,189 | ExtraBold 64, stroke 4-5 out, shadow Y4 |
| ExitButton | 1749,214 to 1897,372 | 1289,164,108,115 | #EF6862 to #E63334 / #861914 / #FF8080 4; stud tile Overlay |
| "X" | 1786,249 to 1860,325 | centred | same as the title |
| HeroFrame (BUNDLE) | 744,420 to 1857,777 | 554,315,814,261 | #FDD202 to #F5B700 / #937208 / #FBDA49 4 |
| "BUNDLE" | 765,439 to 1154,513 | 569,329 | ExtraBold about 60 (est.), **fill yellow #FFE600 (est.)**, black stroke 4, shadow Y4 |
| Short Description x2 | 765,530 to 1105,610 | 569,396 | ExtraBold 24, white, stroke 2, bullet dot |
| Hero buy button | 763,639 to 1135,744 | 568,475,272,77 | #68ED50 to #19E935 / #3C9A23 / light green 3; Robux icon + "999" (about 48) |
| Hero gem + glow | gem about 1505,435 to 1800,770; glow (gem 3, bigger, low opacity) about 1440,420 to 1857,777 | gem 256x256 | gem PNG; glow = same PNG scaled about 1.35, about 30% opacity, clipped by the plate |
| CurrencyProduct 1/2/3 | x 744-1096 / 1126-1478 / 1507-1858, y 803-1251 | w about 257, h about 328, gap 24 | #01CBF9 to #16A8E8 / #075054 / #6FE3FF 4 |
| "+50 Cash" | centred, top about y 830 | ExtraBold 36 | white, stroke 3-4, shadow |
| Card gem | about 800,880 to 1030,1130 (per card, +382 px) | about 170 sq | gem PNG |
| Card price button | 771/1152/1534, y 1149-1211, w 298 | 218x45 | #6FE34E to #28DC35 / #3C9A23; Robux icon + "999" (about 32) |
| SlowMode | 34,437 to 429,560 | 35,328,289,90 | #4AE648 to #0FBE16 / #0C3D15 / green 5; "Slow mode: ON" 25 |
| RobuxShop ("Shop") | 34,573 to 224,786 | 35,427,139,156 | #03E9F7 to #02B9F4 / #05607E / #7FF3FF 5; basket icon + sunburst |
| Rebirth | 240,573 to 429,786 | 185,427,138,156 | #C458E3 to #DF4CD1 / #6A1C7A / #F5A3FF 5; rebirth icon + sunburst |
| Index | 32,792 to 224,1004 | 33,587,140,155 | #6EDD66 to #17BE21 / #0D4110 / green 5; book icon + sunburst |
| Settings | 238,792 to 432,1004 | 184,587,142,155 | #EBEBEB to #B6B6B6 / #67637E / #FFFFFF 5; gear icon + sunburst |
| Left gaps | 16 ref px (about 12 slide) between buttons | | the group is centred vertically on the slide |
| Currency "$9,999,999" | 15,1351 to 523,1450 (cut off by the frame) | 21,996 | ExtraBold 64, #00FF09, stroke 4 out ROUND, shadow blur 0 100% |
| PlusButton | 543,1366 to 610,1438 | 407,1007,49,53 | #3AE62F to #25B01B / #11570C / light green 3; "+" white stroke 2, shadow Y2 |

**Stud texture on every plate:** `stud.png`, tiled with a **27 px period at slide scale** (37 ref px), the grid aligned to the plate's top-left. Exit button: Overlay. Header: Normal. Buttons and cards: as pasted (the ref suggests Overlay or Normal at reduced contrast).
