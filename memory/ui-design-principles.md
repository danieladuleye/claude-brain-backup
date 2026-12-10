---
name: ui-design-principles
description: What separates amateur UI from designed UI - hierarchy is mathematical not aesthetic, one hot-action colour, the 8pt grid, a 1.33 type scale, de-emphasis by desaturation, and texture on the chrome not the content.
metadata:
  type: reference
---

Researched 2026-08-21 and proved out on the **REDESIGN board** (tab 5) in the UI Training place ([[roblox-ui-craft]]) - the same shop panel built twice, before and after. Craft/API laws live in [[roblox-ui-craft]]; this file is about whether it looks *good*.

## THE ONE THAT MATTERS
**Most layouts fail at hierarchy, not aesthetics.** You can use a good typeface, trendy colours and clean spacing and it will still read wrong if the ranking is wrong. Hierarchy is **mostly mathematical, not aesthetic** - it has to be learned explicitly, not felt.

## THE RULES, WITH NUMBERS
- **8pt spacing grid.** Every margin, padding and gap is a multiple of 4/8: `4, 8, 12, 16, 24, 32, 48, 64`. Arbitrary padding is the single loudest amateur tell. Industry standard since ~2017 (Google, IBM, Tailwind, Carbon all ship 8pt-aligned scales). Reject any spacing that is not on the scale.
- **Type scale ratio 1.25-1.33** between levels. Under **1.2x and the levels are indistinguishable**. Three levels is usually enough: title / body / caption (e.g. 22 / 15 / 11).
- **Contrast: 4.5:1** for normal text, **3:1** for large (24px+) or bold (19px+) text. Over gradients or images, add a dark stroke or a solid plate behind the text - a black `UIStroke` on `Contextual` mode is exactly this fix.
- **Two fonts maximum**: one title, one body. Sans-serif for screens.

## THE FIVE MOVES THAT FIXED MY OWN SHOP
1. **ONE "hot-action" colour.** Every card had a saturated green buy button, so none of them read as *the* action. Keep one saturated colour for the critical interaction and **desaturate everything else**. Never let the whole UI be one dominant colour.
2. **De-emphasise by DESATURATION, not just size.** Body copy goes desaturated grey (`139,147,166`), not merely smaller. Contrast carries the ranking.
3. **Texture belongs on the CHROME, not the content.** Studs + gloss on every card meant nothing rested. Keep the studded treatment for the header/buttons (brand), make cards flat containers: hairline stroke, subtle shadow, no tile, no sheen.
4. **Colour differentiation moves to the ICON, not the type.** Rainbow per-item title gradients are decoration fighting hierarchy. All titles the same white, same weight; tint the icon tile instead.
5. **Give the hero real weight.** Equal-sized cards = no hierarchy. The featured item goes **first, bigger, and hairlined in the accent** - not recoloured wholesale (that just muddies it).

## GAME-UI SPECIFIC
- Players give ~**80% of visual attention to the play area, 20% to the HUD**. Budget accordingly.
- **Not every data point needs to be on screen.** Tertiary stuff (currency, XP, scores) hides by default or moves to menus; secondary (objectives, cooldowns) groups or reveals contextually.
- **Clump by importance**: health/mana/stamina together; ammo is a different tier and does not belong in that cluster.
- **Wireframe first, juice last.** Lay out hierarchy over real gameplay footage, test legibility at min and max font size and run contrast/colour-blind checks, and only then add animation and polish. Adding juice to a structurally broken layout just makes it a fast broken layout.
- **Design for viewing distance**: PC ~5ft, console ~10ft, mobile has thumb occlusion. Test on the real device, not the editor. See [[target-all-platforms]] and [[console-and-mobile-input]].
- Replace bare numbers with meters/lights/colour where it reads faster - but only after the layout works.

Sources: devforum "Designing UI - Tips and Best Practices"; thewingless.com "7 obvious beginner mistakes in your video game HUD"; the 8pt-grid literature; WCAG 1.4.3.
