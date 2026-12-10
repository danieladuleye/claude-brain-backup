---
tags: [research, ui, roblox-ui, color, typography, ui-pack, market]
status: Researched 2026-11-25 from the tweet video (49.6s, 1280x720), frames pixel-sampled with reel-study/scripts/ui_colors.py
---

# Stud UI Pack teardown (@CfxZidan, 2026-11-22)

Related: [[Cartoony UI recipe]], [[2026-11-25 - FC Pack Walkout Teardown]]

**What it is:** a paid pack of 33 "stud style" Roblox UI frames in one .rbxm, scaled for PC, tablet and phone and greyscaled for recolouring. It sells for $40, 10k Robux or crypto via Discord. Showcase: https://x.com/CfxZidan/status/2124586677179937270

**Numbers:**
- 3.2k views on 241 followers, so **13x reach** (the topic travelled, not the account).
- 66 likes, **51 bookmarks**: a bookmarks/likes ratio of 0.77, so people saved it as a reference.
- 6 replies, all hype ("too tuff", "firee"). No critique.
- Signal: Roblox devs want **ready-made, complete simulator UI kits**, and a full set (HUD to popups) sells.

**The 33 frames** (the standard simulator screen list, a good checklist):
- Main HUD, Shop, Daily Shop, Playtime Rewards, Spin Wheel, Battle Pass, Achievements
- Inventory and Pets, Pet Fuse, Sell, Rebirth, Worlds, Trade, Friends, Profile, Invite Friends
- Group Rewards, Codes, Settings, Buy popup, Confirmation, Reward popup ("You got!")

## Construction (read from full-res frames)
- **Panel:** near-black body (#131516 / #09080c, V 5 to 9). That's black, not grey, so every coloured tile pops. A saturated header bar with the title left-aligned, a red square close button with a white X, and a **thick pure black outline** (#000, about 3px at 720p) around everything.
- **Tiles:** rarity-coded hue fills (yellow, blue, purple, grey; dark grey for sold out). Vertical gradient, 2px black outline, image slot centred, item name on top, price button at the bottom.
- **Buttons:** lime green for buy/claim, red for cancel/no/sold out, magenta for premium/skip. All gradient fills with black outlines.
- **Text:** white, heavy geometric sans (double-storey "a", so Montserrat/Gotham Black, not Fredoka), with a thick black stroke. Status text recoloured inside it (a red "1 left"). Labels sentence or title case, short.
- **Backdrop:** each frame is shown over a blurred stud-style map (depth of field). The frames themselves have no stud texture; "stud" is the game style they're for.

## Measured colour rules (ui_colors.py --line, top to bottom)
| Element | Top | Middle | Bottom |
| --- | --- | --- | --- |
| Header (yellow) | #f8ee90 H54 S42 V97 | #f7d246 H47 S72 V97 | #e79a19 H38 S89 V91 |
| Yellow tile | #faf157 H57 S65 V98 | #f9ea1c H56 S89 V98 | #f0c507 H49 S97 V94 |
| Blue tile | #d1f6f5 H178 S15 V96 | #59cbf2 H195 S63 V95 | #145dd7 H218 S91 V84 |
| Lime price button | #daff7d H77 S51 V100 | | #5bff13 H102 S93 V100 |

What the numbers say:
1. **Brightness stays pinned high (V 90 to 100) and saturation does the work.** The gradient goes from washed-out at the top (S 15 to 50) to fully saturated at the bottom (S 90+). It does not go light to dark grey. That's why it reads juicy, not muddy.
2. **The hue drifts 15 to 20 degrees across the gradient,** towards the warmer or deeper neighbour: yellow H55 to H38 (orange), blue H178 to H218, lime H77 to H102. Same-hue gradients look flat by comparison.
3. **The top edge is almost white** (#fffff5 on the header): a highlight lip.
4. **Outlines are pure black, and every surface sits on near-black,** so there are only two values outside the colour: white text and black ink.
5. **Each colour means one thing:** lime is buy or yes, red is no or sold out, magenta is premium. The same colour never does two jobs.

## How to analyse a UI from now on
1. Pull full-res frames (reel-study ffmpeg) and crop one panel.
2. `python -I ~/.claude/skills/reel-study/scripts/ui_colors.py panel.png --colors 14` for the palette and shares (accent vs body).
3. `--line x0 y0 x1 y1` straight down each header, tile and button for the gradient stops. Read HSV: does V stay high? Does S rise? Does H drift?
4. Font: look for the double-storey "a", flat versus round terminals, stroke weight versus cap height. Montserrat Black and Fredoka are the usual suspects.
5. Write down outline thickness at a known resolution, the corner radius, and which colour maps to which action.

## Worth stealing
- The **screen list** as the checklist for any simulator's UI pass.
- **High-V, rising-S, hue-drifting gradients.** Port this into the UIKit and cartoony recipe as the default gradient builder.
- The **greyscale-then-recolour** delivery: one frame template, tinted by UIGradient per use. Matches how Daniel's kits work.
- **Selling a kit is a real lane:** 51 bookmarks on 241 followers. Daniel's button pack and UI kits could be packaged the same way (a showcase video: title card, then "01/33 name" per frame over a blurred map, then a grid, then the price).
