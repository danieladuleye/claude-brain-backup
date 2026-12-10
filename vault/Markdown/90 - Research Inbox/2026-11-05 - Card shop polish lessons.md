---
tags: [roblox, research-inbox, building, colour, analytics, card-shop]
status: verified in Edit mode on My Soccer Card Empire (place 118739277643069), not yet playtested
reviewed: 2026-11-05
---

# Card shop polish lessons (2026-11-05)

What Daniel's feedback taught me, and the recipes that fixed it.

## 1. A new location is a new floor plan, not a reskin

- Repainting or re-cladding the same shell reads as a copy. Change where things are: the doors, the till, the staff door, and some structure (columns), plus a different default finish.
- In the card shop the layout lived in global tables (`KeepOut`, `WalkGoals`, `PadKeepOut`, pad slots). The fix was `PackCards.Layouts[index]` and `PackCards.UseLayout(index)`, called wherever `HalfWidth` is already set (BuildClient, BuildService, ShopCore route check). UpgradeService reads pad slots per plot from `LocationIndex`.
- Keep every functional thing inside the narrowest wall stage (`ShopWidths[1]`), or a fresh location breaks.
- "Blockout" means simple: walls, a few windows, one feature. No towers, keystones, mullions or pilasters.

## 2. Colour under this game's Lighting

- `ColorCorrection.Saturation = 1` doubles saturation. Pre-soften every colour: `l + (c - l) * 0.5`, with l = 0.299R + 0.587G + 0.114B. Then screenshot it.
- Palette: walnut wood, cream, brass, sea glass, sage, runner red as the only accent.
- Paint is tag-driven (`PaintWall`, `PaintFloor`). Any new interior surface needs the tag, or it shows the raw exterior colour inside.

## 3. Z-fighting detector (run after every build)

- For every pair of axis-aligned blocks, check faces with the same normal on the same plane (under 0.015 apart) whose overlap is bigger than 0.05 by 0.05. Flag only exposed faces: the point 0.06 out along the normal isn't inside another opaque part (`GetPartBoundsInBox` in workspace, a manual point-in-box test for templates).
- Fix: pull the trim's face back 0.04 to 0.12 studs. When trim meets a wall, move the trim, never both. Moving both put them on the same plane again.
- Bottom faces sitting on the floor don't matter.

## 4. Furniture as block blockouts

- Keep the invisible working parts (`Footprint`, `Slot`, `PromptPart`, `UsePoint`, `CollisionBody`, `Back`). Delete only the meshes. Build visuals in a `Blocks` folder relative to Footprint at floor level, with the front facing -Z.
- Shelf recipe: black plinth 0 to 0.3, a cabinet named `Base` (price tags read `Base`) up to just under the slot height, a cream counter top, a back panel, side posts, a ledge, and a header with a red stripe.
- Glass case: wooden base to slot height, brass or metal corner posts, glass at 0.6 transparency.
- Keep everything inside the footprint, and check from front, back and above, outside the walls.

## 5. Analytics with the official AnalyticsService

- `PlayerData.AddCash(player, amount, kind, sku)` logs `LogEconomyEvent` itself whenever `kind` is given. Use `AnalyticsEconomyTransactionType` names (Gameplay, Shop, TimedReward, Onboarding, IAP).
- Funnels: onboarding (6 steps) and a recurring Checkout funnel (`LogFunnelStepEvent` with a GUID per sale: at till, all bagged, paid).
- Progression: `LogProgressionCompleteEvent` on the "PlayerLevel" and "ShopExpansion" paths.
- Limits: 5 currencies, 20 transaction types, 100 SKUs, 10 funnels per experience.

## 6. Corner rules that kept z-fighting at zero (3-storey rebuild)

- **Side skins run the full depth, front to back. The rear skin sits between them** (x from -56 to 56), so their edges meet but never share a face.
- **Trim tucks inside the piece it meets.** A front cornice stops 0.03 short of the side cornice's outer face, so its end sits inside the side piece. The short cap at a corner is 0.06 lower than the long one.
- **Sills sit 0.05 over the wall below them, and heads 0.05 under the wall above.** A window trim face never lines up with the wall's face.
- **Scan every state the player can actually see.** Parts that only exist in one state (the storey-2 parapet, which hides when floor 3 opens) are excluded from the other state's scan.
- **When you delete a feature, re-check what it was covering.** Removing the corner towers left 4 studs of bare paintable wall at the front corners.

## 7. UI deletions and transient tutorial targets

- When a UI owner removes decoration, check for scripts that still wait for it. In Card Empire, the weather timer controller worked against the actual text-only HUD in an Edit-mode fixture: it rendered both the upcoming weather and the active weather countdown without the deleted icon well.
- Moving packs and replaced build pads are transient tutorial targets. Clear the target visuals and let the game controller resolve the next target while preserving the current instruction. Keep the reusable kit's default stop behavior for callers that do not provide a target-loss handler.
- Free starter build steps are custom events. Only a successful cash debit is a currency sink. Advance the first-customer funnel step when the customer actually arrives and the server advances the tutorial.

## 8. Doors belong to a complete build stage

- Save the built visibility and collision separately when parts are authored invisible in Edit. The old Card Empire session showed both door sets with zero visible wall pieces because sizing recorded hidden walls as their built baseline.
- Reveal doors with their supporting shell and let door controllers own panel transforms. Keep swing and sound idle until the relevant floor or shell is built. Cancel a previous size animation before applying another width or a reset.
- Verify fresh, partial, full, and reset states at every width, including inconsistent legacy unlock flags. In Edit-mode fixtures, the staff door stayed aligned with both divider edges, the storefront waited for the wall stage, and the locked upstairs beam stayed off.

## 9. Keep authored stroke sizing through state changes

Check UIStroke sizing mode and thickness together in Edit and at every controller assignment. The hotbar template already had a 0.04 scaled border, but the equip state wrote 3 or 3.5 to Thickness, producing a huge stroke on a scaled template. Keep the authored value and use color and movement for selection. Audit runtime UIStroke constructors as well as authored descendants.

## 10. Two-tier shelves and explicit checkout

- Borrow retail shelf construction, not decoration: plinth, cabinet, flat display boards, side panels and a back. Keep raised trim away from the stock face. Indoor furniture uses plain wood and smooth trim; reserve Universal, Weld, Stud and Inlet variants for exterior work.
- Put each Slot marker half its thickness above its own deck. Measure every rotated corner of the spawned stock against the shelf opening, not only the marker center. Keep existing Slot instances in the same order for saved stock. When stocking a bundle on an empty two-tier display, use both tiers instead of filling the first tray by default.
- Gate the Serve prompt on ownership, active plot, build state and pack opening. The server checks proximity again on trigger. The zone marks the prompt location and is not an automatic entry trigger.
