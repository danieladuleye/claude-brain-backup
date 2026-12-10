---
tags: [roblox, research, mobile-games, browser-games, game-design, concept]
status: Dated source observations and design hypotheses
reviewed: 2026-10-29
---

# Cross-platform mechanics for Roblox

Daniel redirected this task toward finding satisfying mechanics in CrazyGames, Google Play, the App Store, Steam, and Epic, then adapting them into a small Roblox experience. The example was Make Rugs. This pass compares 30 external references and 12 closer Roblox listings, alongside the current chart work. Its initial [[2026-10-29 - Make Glass Art - Game Design Draft|glass-art proposal]] was subsequently rejected by Daniel because the target visual detail was not a dependable asset-production fit. The earlier spell-building draft is also set aside. The comparisons below preserve the original reasoning; they are not authorization to build either concept.

Scope correction: this pass over-weighted craft and object-finishing references. Daniel explicitly rejected that narrowing. [[2026-10-29 - Cross-Genre Mechanic Screening]] is the current broader comparison; string art is also set aside. Make Rugs established a transfer method, not a genre preference.

Related: [[Roblox Design Bible - 2026-10-29]], [[Roblox Experience Teardown and Iteration Method]], [[Roblox Game Design Master Library - Workflow Index]]. Supplemental ledgers and the mechanic matrix are in `Research Libraries/Roblox_Concept_Research_2026-10-29/`.

## The useful transfer

Start with an action worth doing: dodge, aim, launch, sneak, arrange, route, defend, fit, connect, or reveal. Identify the feedback, decision and consequence. Then determine what changes on the next attempt and how another player could improve the experience. Ownership, crafted objects and shops are optional.

An avatar standing beside the same mobile level list is a weak adaptation. So is the same craft with only another material name. A stronger transfer changes the context and the role of the result: a creation becomes a persistent object in a place, a chosen configuration affects later activity, or friends contribute to the work itself. None of these additions guarantees demand.

Do not assume every casual game needs danger, a strategic puzzle, or random rewards. A craft can derive value from pleasant repetition and expression. Test whether the intended audience values that process and artifact before adding pressure or a complicated economy.

## Mechanic comparison

All adaptations in the last column are our hypotheses. Store/host descriptions establish advertised mechanics, not private metrics or completed playthroughs.

| Reference family | Satisfying relationship to study | Roblox opportunity | Hidden burden or reason to defer |
|---|---|---|---|
| Pottery Master; mobile clay/lathe games | Continuous input visibly changes a spinning form | Personal vessels and a workshop | Smooth deformation, surface painting, and attractive variable geometry |
| Carpet Master; ASMR Tufting; Tuftly | A picture becomes a tactile object through staged finishing | A kept/displayed craft and optional collaboration | Make Rugs already advertises a close complete loop |
| Beado; Let's Bead; bead pattern tools | Place colored parts, fuse, and reveal a coherent picture | A carried or displayed creation | Direct Roblox competitors already include making, ironing, shops, visits, and gifting |
| Candles ASMR | Choose, form, finish, and reveal a customized product | Objects that decorate a persistent room | Make Candles already advertises pouring, finishing, shoppers, orders, and workers |
| Stained Glass Game; Leadlight; Glass Masquerade | Fit colored fragments, join them, and reveal a luminous picture | Original panels installed in a studio; chosen palettes; shared commissions | Pane art, joins, selection, and affordable lighting need a real prototype |
| String Art; Line Puzzle: String Art | Simple connections build a more complex recognizable image | Original framed thread work | Fine lines can be hard to read on a phone; some variants require many repetitive connections |
| String Pull | A small pull reveals an unexpectedly attractive pattern | A personal art artifact | Convincing paint and rope behavior can be substantially harder than the input suggests |
| Color Match; I Love Hue | The player sees color relationships become coherent | Palette authorship inside a crafted object | Color-only success conditions can exclude some players; the material should remain distinguishable |
| Wood Screw; Screw Match Three | Removing support or freeing space produces an immediate consequence | Bounded assembly or disassembly challenges | Solvability, authored content volume, and reliable physics |
| Crab Cove | A visible choice exposes a new part of the board | Decisions tied to a satisfying visible transformation | Another finite puzzle list is not a sustained Roblox loop by itself |
| Single Line; One Line | A short gesture creates a complete shape or a testable solution | A broad, forgiving joining tool or bounded creation challenge | Do not inherit fragile precision, recognition, or a general physics solver unnecessarily |
| WODR | Snapping physical-looking pieces into a meaningful arrangement | A small social word toy | Language, keyboard requirements, and controller access narrow the audience |
| Coffee Stack | Collected objects visibly change as the player moves through a process | A short readable production action | Runner plus shop is already a crowded design form; a long queue is not unique depth |
| Sticky Business | The created object connects to an order and a customer's identity | A relationship between personal work and visitors | Authored stories and large illustration catalogues are ongoing work |
| Stacklands | A few simple representations interact through consistent rules | A small combination toy | Simulation and balancing breadth can remain high despite cheap graphics |
| Townscaper | One input produces a coherent attractive change to a place | Work that visibly improves a personal studio | Its automatic architecture is a substantial system, not evidence that a similar builder is cheap |
| Donut County | Growth changes which objects the player can affect | Capability progression with readable before/after | Distinct authored scenes and physics; existing Roblox consumption lanes also need checking |

The shortlist was not chosen by mobile download totals. Those totals, when a store displays them, do not tell us the audience, acquisition spend, longevity, or Roblox conversion of our proposed game.

## Why glass assembly is the lead test

The [Stained Glass Game listing](https://apps.apple.com/us/app/stained-glass-game/id1502106844) describes assembling, joining, cleaning, and framing a customer piece. [Leadlight](https://apps.apple.com/us/app/leadlight-stained-glass-game/id6819166749) describes fitting colored glass fragments and a backlit completion reveal. [Glass Masquerade](https://store.steampowered.com/app/511470/Glass_Masquerade/) and [its fourth installment](https://store.steampowered.com/app/3845830/) demonstrate the advertised stained-glass puzzle format and different board cuts. These are product descriptions, not evidence that their players will want a Roblox workshop.

The proposed transfer keeps the fit/join/reveal relationship while changing the larger experience. Original geometric panes become physical installed work in a persistent studio. Palettes and finishing choices make a piece recognizable as a player's version. NPC commissions support a complete empty-server economy. An optional shared bench could let friends contribute to one object.

The scope advantage is that a few geometric pane kits can form several original pictures. This avoids committing immediately to arbitrary model deformation or a catalogue of custom creatures. The risk remains substantial: geometric art may look cheap, phone input may be fussy, and the finishing step may feel tedious. Build one attractive panel before assuming any of those problems are solved.

## Roblox collision checks

Descriptions were rechecked through Roblox's public Games API. Player counts, if present in the data, are dated activity snapshots and are not profitability or retention evidence.

| Experience | Advertised behavior relevant to this decision | Implication |
|---|---|---|
| [Make Rugs!](https://www.roblox.com/games/123184865562509) | Yarn/color discovery, tufting, shaving, shop sales, orders, employees, offline work | A craft-to-shop loop already exists; adding a shop is not by itself a new advantage |
| [Make A Bracelet](https://www.roblox.com/games/93740924253242) | Beads, charm collection, wearing creations, runway and voting | Wearable output and social presentation already exist in this neighborhood |
| [Make Candles!](https://www.roblox.com/games/114751895361364) | Wax, color discovery, pouring, finishing, lighting, shoppers, orders, workers | A candle-making proposal would collide closely with an existing full loop |
| [Fuse Beads!](https://www.roblox.com/games/109032247989008) | Bead placement, ironing, selling, shop stands and production | A fuse-bead workshop is already a direct comparison |
| [Bead by Bead](https://www.roblox.com/games/76128342534390) | Pattern packs, walking on a board to place beads, ironing, displays, studio visits | The embodiment and persistent studio are also established ideas |
| [Perlerbeads Simulator](https://www.roblox.com/games/105050916713182) | Blueprints, placement, currency, house/studio expansion | A larger room does not independently differentiate the concept |
| [Unbox & Craft Beads](https://www.roblox.com/games/113185776700919) | Unboxing, crafting, displays, cooperative help, gifting | Optional assistance and gifts are not unused mechanics |
| [Lucky Scoop Order](https://www.roblox.com/games/87604112704506) | Scoop marbles, collect products, pack orders, improve a studio | Sorting/packing is another existing tactile lane |
| [Build a Keyboard!](https://www.roblox.com/games/112398753926712) | Keycap collection, better keyboards, crates, workers, rebirth | Another established assembly-and-collection form |
| [Make Glass!](https://www.roblox.com/games/119206864074141) | Sand, glassblowing, rare colors, sales, orders, workers | Glass as a theme is occupied. The proposed operation must be assembly and installed art, not a renamed glassblowing shop |
| [Small Stained Glass Windows](https://www.roblox.com/games/81299945121828) | A small-window showcase | Visual-adjacent existence, not a comparable complete game loop |
| [Glass Incremental](https://www.roblox.com/games/84660635287179) | Glass collection/breaking, runes, upgrades and prestige | A different advertised action with overlapping theme |

The live native searches were **Make Keychains**, **Beads**, and **Stained Glass**. Their visible results changed the shortlist substantially. The Stained Glass result set contained the showcase, Make Glass!, and many unrelated glass-bridge/breaking games. This is a limited result set, not a complete catalogue audit. Search misses can occur; a future production commitment still needs a wider hands-on check.

The original Make Rugs/mobile comparison is a useful mechanic analogy. We did not establish which app, if any, influenced its developer or make a causal claim about why it gained players.

## What was actually inspected

This pass screened product/host descriptions across the five requested platform types. It inspected CrazyGames pages and live browser openings. Pottery Master remained at a loading view during the attempted check. Crab Cove reached a visible Level 1 tutorial showing colored numbered selectors beneath a pixel picture. Coordinate interaction was blocked by the browser controller's iframe handling, so no successful puzzle move or completed session is claimed.

The mobile and PC references were not installed or playtested. The study does not claim to have completed them, measured their controls, audited their earnings, or verified every marketing statement. The Epic product descriptions were available through the web reader while direct fetches failed; that distinction remains in the ledger. No source illustration or raw article/transcript body is included in the shared supplement.

The earlier chart refresh records 475 first-25 entries across 19 surfaces, with 387 distinct games, and retains its original UTC retrieval timestamps. The later native Charts visit visibly selected Computer/Canada. The public API sample did not explicitly set a country/device filter, so do not silently label every row as global or Canada-specific. A second counter snapshot is not a controlled trend study.

## What the next test must settle

The lead concept must prove that fitting and joining are enjoyable, the finished object is attractive enough to keep, a second palette or format motivates another project, and producing another good pattern is affordable. An NPC economy and a larger shop should follow that evidence.

EXPLODE remains a title, thumbnail, and first-action test. LAST remains a repeat, ownership, and content-cost test. EARN remains a test of wanted cosmetic value. A plausible explanation of all three is useful design work, not a greenlight for a full production.

## Primary reference routes

- [CrazyGames Pottery Master](https://www.crazygames.com/game/pottery-master), [Crab Cove](https://www.crazygames.com/game/crab-cove-pixel-puzzle), [Color Match](https://www.crazygames.com/game/color-match-amg)
- [Google Play Carpet Master](https://play.google.com/store/apps/details?id=com.trexgames.carpetmaster), [Coffee Stack](https://play.google.com/store/apps/details?id=markergame.coffeestack), [Line Puzzle: String Art](https://play.google.com/store/apps/details?id=com.bitmango.go.stringart)
- [App Store I Love Hue](https://apps.apple.com/us/app/i-love-hue/id1081075274), [Stained Glass Game](https://apps.apple.com/us/app/stained-glass-game/id1502106844), [Leadlight](https://apps.apple.com/us/app/leadlight-stained-glass-game/id6819166749)
- [Steam Sticky Business](https://store.steampowered.com/app/2303350/Sticky_Business/), [Stacklands](https://store.steampowered.com/app/1948280/Stacklands/), [Glass Masquerade](https://store.steampowered.com/app/511470/Glass_Masquerade/)
- [Epic Townscaper](https://store.epicgames.com/en-US/p/townscaper), [Donut County](https://store.epicgames.com/p/donut-county?lang=en-US)
- [Roblox prototyping](https://create.roblox.com/docs/production/game-design/prototyping), [cross-platform development](https://create.roblox.com/docs/projects/cross-platform), [performance](https://create.roblox.com/docs/performance-optimization/improve), [server validation](https://create.roblox.com/docs/scripting/security/client-server-boundary)

The supplemental source ledger contains all 30 external reference URLs, source access labels, and original adaptation questions. Regional store copies and alternate URLs do not count as additional games.
