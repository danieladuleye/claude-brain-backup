# Assets placed in the tutorial, matched to local files

Layer names come from the Figma layers panel in the video. Files marked "not local" came from Kek's UI Resources site (the tutorial copies images from there).

| Layer / use | Local file | Place / size / blend / opacity |
|---|---|---|
| `StudTexture` (every plate) | `C:\Users\Eriol\Documents\Assets\04 Asset Library\UI and Icons\ui-resources\stud.png` (894x894 RGBA, 4x4 studs, period 222 px; it matches the Figma tile preview) | Tile at 12.19%, so a 27 px stud at slide scale (37 px in ref_1920). Covers the plate, clipped to it. Header: Normal. Exit: **Overlay**. |
| `image 2`, `image 3` corner halftones (hero + cards) | `C:\Users\Eriol\figma-mcp\assets\KekUIEssentials\kek_circle_halftone_4.png` (499x454, exact 1.099 ratio) | 551x502 on the hero, rotations **-49.77°** (bottom-left corner) and **130.23°** (top-right corner), **Soft light 100%**, clipped by the plate (pre-cut). Smaller on the cards. |
| `image 4` sunburst (4 square left buttons) | **Not local** (straight 12-ray burst). Closest local: `...\ui-resources\sunburst1.png` (halftone 6-ray, a different look). Better: generate a 12-ray white burst PNG. | 193x194 at slide scale, centred behind the icon, **Overlay**, clipped by the plate. |
| `Rectangle 15/16` shine bands | vector (in shapes.json) | #FFFFFF, Soft light, about 68% fill, -34.7° |
| `Rectangle 9/10` hero/card bands | vector (in shapes.json, est.) | #FFFFFF, Soft light (est.), low opacity |
| `gem 1` / `gem 3` | **Not local** (iridescent rounded crystal, black outline, from UI Resources). Nearest local: `D:\Assets\04 Asset Library\UI and Icons\Downloaded Free Kits\UI-Icon-Pack\UI Icon Pack\01 Currency\Gems\Gem_Purple_Bold.png` or the Free Icon Pack `Crystal Blue Outline 256px.png` (different shape). Sample it from the ref if needed. | Hero: 256x256 (slide). Glow copy about 1.35x, low opacity, behind. Cards: about 125 sq. |
| `Robux Flat White 256` (price buttons) | `D:\Assets\04 Asset Library\UI and Icons\Downloaded Free Kits\UI-Icon-Pack\UI Icon Pack\01 Currency\Robux\Robux_Flat_White.png`, with a **3 px black outline outside + Y3 hard shadow** (Kek used Vectorize bitmap; pre-cut the outline in Python) | 34x38 on the hero button, about 24x27 on the cards |
| `Shopping Basket Red Outline 256` | **Not exact**. Closest: `D:\Assets\04 Asset Library\UI and Icons\Downloaded Free Kits\UI-Icon-Pack\UI Icon Pack\05 Menu Buttons\Shop\Basket_Red_Sim.png` | about 110 sq above the label |
| Rebirth icon | `D:\Assets\04 Asset Library\BuiltByBit\Roblox UI\Free Icon Pack\Free Icon Pack 3.0.1 (Basic)\Main\Rebirth and Auto Open\256px\Rebirth 1st Outline 256px.png` (same pack style: red/white arrows) | about 110 sq |
| `Book Outline 256 1` | `...\Free Icon Pack 3.0.1 (Basic)\Item\Book\256px\Blue Book 1st Outline 256px.png` (ref book is blue and tilted, so 2nd Outline is the alternative) | about 110 sq |
| `Gear Outline 256 1` | Grey gear with white highlights in the ref. Closest: `...\Free Icon Pack 3.0.1 (Basic)\Main\Settings\256px\Settings 1 1st Outline 256px.png` (blue, so recolour to grey) or `...\UI Icon Pack\05 Menu Buttons\Settings\Gear_Flat_Outline.png` | about 110 sq |
| Background | blurred game screenshot (UI Resources) | not needed; the outro uses grey #5E5C5A |
