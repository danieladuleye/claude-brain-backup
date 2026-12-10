---
tags: [animation, study, lesson-review]
status: active
date: 2026-12-09
---

# Animation Study: Roblox UI Tutorials tier (roblox_ui_tutorials, 17 videos)

Source: `D:\Assets\05 Guides and Research\Animation Study\studied\roblox_ui_tutorials\<id>\`
Evidence: all **sheets-only** (no transcript here; sheets here are about one frame per 15 s so only 2 to 18 per video, one read each). Two IDs (CljGkkmH-Z0 and TsOM3BVnp8c) are duplicates of the `ui_logos` videos, which do have transcripts; their detail is in the UI Logos note. One video (hx1rF9Hh0iM) has no data. The tier is a mix: Roblox retention and analytics strategy, short-form promotion, Photoshop and Figma UI-building, and AI-assisted game building.

## (a) Rules to apply

1. Build a Roblox UI in layers, bottom to top: dark panel with a bright thin border, then header bar, then content slots, then a glow or reflection pass last.
2. Parallelogram (skewed) shapes read as "anime action game": draw a rectangle, skew it, add a thin white or coloured line inside, then add two or three diagonal white stripes at low opacity for a gloss reflection.
3. Thickness trick: duplicate the shape, fill it black, offset it down 8 to 16 px behind the original to fake a heavy 3D rim (used on health bars and buttons).
4. Use a Contract Selection of a few pixels (dialog seen at about 12 s) to make a clean inner border inside a coloured button.
5. Gloss: three soft white stripes at about 20 to 30 degrees across a button, clipped inside the shape, opacity low.
6. Add a coloured glow: duplicate, Gaussian blur, set blend to Screen or Linear Dodge, and a drop shadow glow on star or sparkle ornaments so they match the bright border.
7. Sparkles: draw a four-point star with the Star tool, then Subtract it from a rounded rectangle to carve notch patterns into card corners, and keep the pattern scale balanced across the tile.
8. Inventory card template: a locked slot shows a white padlock on a dark teal tile with a faint blue border; a selected slot has a bright cyan border; an Equip button is bright green with a dark outline.
9. A header should have a distinct slanted or torn shape that sticks out of the panel, plus a round close button that overlaps the top-right corner (a red X in a burst or circle).
10. Show capacity as text in the header strip: "Units: 50/100" or "49/100" beside the search field.
11. Name layers and export slices as separate image assets (the units inventory example lists units_TitleShadow, units_EquipButton, icon_lock and so on) before importing to Studio.
12. Bring the exported PNGs into Studio with a UI plugin (Asset manager, Frame with Quick Actions, Anchor, Fill Parent); set AnchorPoint and Position as scale, not offset.
13. Retention basics from the analytics videos: Day 1 / Day 7 retention is the key early measure (an example showed Day 7 at 3%); home-recommendation players differ from ad players; check demographics (language, gender) before changing monetisation.
14. Retention hook list: offline earning, crops that grow while away, daily quests, limited-time items, curiosity (a 1 in 1,000 mystery slot), something that is yours (base building), unfinished business, and "come back soon".
15. Short-form promotion: post daily clips with a link, track Day 1 / Day 2 / Day 3 views in the Studio dashboard and compare to the TikTok analytics; the log showed 2,058, 1,247 and 411 views.

## (b) Apply to Roblox

- **UI in Studio**: build the panel in Figma or Photoshop at 1920 x 1080, slice to PNG at 2x, import as ImageLabels or 9-slice, then keep text, bars and buttons as real instances so they scale. Scale (not offset) for layout. Use `UICorner` or 9-slice for rounded borders, `UIGradient` for gloss, `UIStroke` for the bright border and the black rim.
- **Mobile first**: the inventory examples are wide; on phones, scale to a safe area and make the slots at least about 11% of screen height.
- **Pet inventory**: cards with a locked-slot padlock and a bright border for the selected pet map directly onto a pet index.
- **Retention features**: add daily quests, offline earning and a "come back in X" timer to every game; they appear in the hook list.
- **Analytics**: check the Creator Hub analytics (Demographics, Retention, Funnels) weekly; set a Day 1 and Day 7 target.
- **Promotion**: log the per-day clip views so the launch gate (100 highly engaged plays) can be tracked.

## (c) Per video

All S (sheets-only). Titles inferred.

- AlhEryGfUFc — Roblox retention vs Day 7 and 1.8M spenders (S, 611 s)
  Explainer graphics: 138M daily active users, a funnel to "1.8M spend money in your game", Day 2 / Day 7 charts (Day 7 = 3%), a Roblox CEO earnings-call quote about favouring evergreen games that keep players, and a Recommended For You grid. Teaches that long-term retention beats short-term monetisation in recommendations.
- PjtaXY-8XA0 — promoting a Roblox game with daily shorts (S, 174 s)
  YouTube Studio and TikTok Studio lists for a game "Draw it Blind": daily Shorts with views 2,058 / 1,247 / 411 for Days 1 to 3, avatar posing as the title card, a results card ("11"), and a "What went wrong" section with similar games listed. A small experiment log; useful as a template for tracking.
- 8n9sAHqSr1I — AI-assisted fishing game build (S, 527 s)
  A voxel fishing game with HUD ("LUCKY CAST", "$495", "NEXT WEATHER EVENT IN 4:22"), Bait Shop / Rod Shop panels with "Real Odds" card text, a "FIX LIST" including a power bar, and an AI prompt box where the user asks to fix the casting minigame. Teaches a fix-list and a clear shop layout with three cards (bait, upgrade, odds).
- RxtdMSGTJf4 — Creator Hub analytics walkthrough (S, 559 s)
  Whiteboard with the Impressions-by-thumbnail chart, "home rec players are different from ads players" retention/ARPPU cards, then the Creator Dashboard Demographics page (Language, Gender, Country). Teaches reading audience demographics.
- t5Q3XT1xYAc — retention hooks list (S, 2408 s, 40 min)
  Animated whiteboard numbering hooks: 6 crops, 7 daily quests, 8 limited stuff, 9 curiosity (1 in 1,000), 10 "something that's YOURS" (a base that grows 20 min / 40 min / 6 h), then psychology (unfinished business, IKEA effect, sunk cost), "come back soon" and a #6 timer. The densest lesson in this tier.
- wRs0udbxiyY — Photoshop UI: fiery blade header (S, 1658 s)
  gfxcomet.com watermark; an orange and gold slashed shape with a glowing circle ornament, layered with yellow highlight, red body gradient and diagonal glare panels. Teaches building a hot-metal header from a gradient body, a bright rim, and a spark glow.
- BeNTYzzQVcA — Photoshop UI: Executioner inventory (S, 1873 s)
  Dark purple inventory ("Inventory" header with a torn white-purple banner, search bar, a "49/100" counter, "Executioner Mythical Lv. 25" card, a red X close burst). Teaches panel hierarchy: header, search, filter button, counter, item grid, side preview.
- apT3HmsHxy4 — Photoshop UI: anime button (S, 1398 s)
  Purple parallelogram with two diagonal white stripes (one thick, one thin), clipped inside the shape, then a lighter inner border by Contract Selection, a transparency checker preview, a Hue/Saturation dialog for the colour variant, and a glow around the shape. Teaches a button that can be recoloured in one step.
- hx1rF9Hh0iM — no data (webm only, 0 s)
  No contact sheets or length recorded; not analysed.
- obeRR3DWtp4 — Photoshop UI: anime health bar (S, 1060 s)
  A green skewed bar with a black offset slab behind it, a dark red-brown diamond with orange outline at the left holding an icon, drawn on a sky/ground Roblox screenshot; Layer Style stroke dialog open. Teaches the diamond-badge + skewed-bar pattern and the offset black slab.
- xpGabSL3TKM — Photoshop UI: "Units" inventory then Studio import (S, 2215 s)
  Blue-black UI with a slanted blue title tab ("Units"), a search field, "Units: 50/100", a grid of 10 slots (1 selected "Lv 1 Naruto", 9 locked padlocks), a bright green "Equip" button; at about 19 min it switches to Studio with an Asset Manager listing units_TitleShadow, units_Equip, icon_lock etc. Teaches the full flow: design, slice, import, assemble.
- Pq5SDrDsAq8 — Figma card with sparkles and gloss (S, 770 s; captions "150% SPEED")
  A cyan-bordered dark teal tile with corner brackets and two sparkles with a soft glow ("I gave them a slight glow so they pop and match the bright border"), then "3 light reflection panels to give it that shiny glare look" and "basically 3 soft stripes on the button to make it look glossy".
- ojjxIkLI2VQ — Figma sparkle pattern background (S, 787 s)
  A rounded square with a four-point star notch carved at each side, a repeated sparkle pattern, "adjusting the pattern scale and spacing to make the background feel balanced". Teaches Subtract boolean for card corners and a tiled star pattern.
- XbgmvuXdu4g — Figma: INVENTORY header with ornaments (S, 590 s)
  A dark crimson bar titled INVENTORY in a serif font with gold corner ornaments (colour swatches Outer / Inner), a labelled "Main UI Frame (BG), the container for UI elements", then a skewed light panel turning cyan. Teaches a medieval/fantasy header and naming the main frame.
- X5L0sg4dWig — Photoshop: stacked bars from robloxvisuals.com (S, 204 s)
  Orange parallelogram, then a red one with a thick black stroke, a black offset slab below it, a duplicated bar, and a blue bar beneath with a notch. Teaches the offset-slab trick and stacking two-colour bars.
- CljGkkmH-Z0 — duplicate of the `ui_logos` Blender grease-pencil / Mixamo walk video (S here; transcript exists in ui_logos)
  This copy's sheet shows a Blender walk cycle over a Grease Pencil trace of a Batman-style character. See the UI Logos note for the full steps.
- TsOM3BVnp8c — duplicate of the `ui_logos` Photoshop cartoon text video (S here; transcript exists in ui_logos)
  This copy's sheet shows "CARTOON" in yellow-orange with a navy outline and a stacked extrusion. See the UI Logos note for the full recipe.
