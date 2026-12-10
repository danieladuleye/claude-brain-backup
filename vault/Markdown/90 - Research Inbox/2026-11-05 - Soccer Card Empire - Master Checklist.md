---
tags: [roblox, card-shop, checklist, release]
status: live checklist, Claude works through it; [x] = done and verified in Edit, [~] = done but needs a playtest, [ ] = open
reviewed: 2026-11-05
---

# My Soccer Card Empire: master checklist

Everything Daniel asked for on 2026-11-05 (two long messages), in one place. Grouped by area; bugs that block play come first.

## Bugs that block play
- [~] Can open packs while at the counter (block pack opening while selling)
- [~] Walking back into the counter trigger right after Exit drops you straight back into first person (cooldown / leave-zone rule)
- [~] "Open Second Floor" pad still shows after buying it, upstairs pads missing (pads don't refresh after the floor purchase)
- [~] Something blocks the screen at the cashier. It was the counter BAG growing huge: streaming delivered parts mid-pop-in and the relative ScaleTo restore blew them up 20x. Fixed: per-part absolute rest sizes and an Atomic streaming bag
- [~] Can build on the stairs area on floor 2 (stairwell keep-out upstairs)
- [~] Cards the customer puts on the counter: their root part isn't transparent
- [~] Customers' arms twitch at the counter when handing items and payment
- [~] Admin panel: tab buttons too tall; Packs page has 2 nested scroll lists that don't scroll (use ScrollSizing)
- [ ] UI overlap check across HUD, menus, checkout, notifications

## Tutorial and guidance
- [~] "Click to open your pack": show the pointer and a click animation on screen
- [~] "Open your phone": point at the phone
- [ ] Contextual build hint (players stand doing nothing)
- [ ] Contextual tips ("Heads up"), including the first time the shop closes: open and close with the top button or the sign outside
- [ ] (part done: TutorialKit got Gesture + ripple) Put the contextual tutorial support into TutorialKit itself (update the kit)

## HUD, UI, feel
- [ ] Weather timer top-right (current weather and when the next one comes)
- [ ] Weather notification popup: rework and polish
- [~] XP fly-to-bar popup on every XP gain
- [ ] Short, bouncy, juicy menu opening animation
- [ ] Notifications stay visible when a menu is open (exempt from blur/hide)
- [ ] Custom modern hotbar (a modern take on Roblox's default, in the game's style)
- [~] Held cards: a real 4-card stack upright in both hands at the chest, tipped back so the best card faces you (CardCarry rewrite; invisible root keeps the mutation aura)
- [ ] More settings (study Slime RNG's settings)
- [ ] Custom proximity prompt v2 (from Card Game Thing, polished; Daniel opens it)
- [ ] Index review

## Admin and dev tools
- [~] Admin panel Commands page listing every chat command
- [~] More chat commands: simulate sleeving, gift wrap, haggle, celebrity, collector, rush, level up and more
- [ ] Auto admin system (like Slime RNG), built in our own system
- [x] Answer: what gives XP? (each sale's SaleXP, 2 per pack opened, end of day 20 + 2 per happy customer) What's the level simulate command? (`!levelupfx [level]`)

## Monetization (permission given to create products, passes and badges)
- [x] Create the 3 pending products: Bank of Cash 3728686374 (R$1999), 2x Cash Boost 3728686377 (R$49), 2x Luck Boost 3728686379 (R$49). Wired into PackCards.Store; store text was already updated
- [ ] Server luck product (like Slime RNG and Tackle)
- [ ] Gifting in the shop (like Tackle Soccer Stars)
- [ ] Badges
- [ ] Shop icons that don't fit (Customer Rush, Call the Weather and others): list the images for Codex and where they go

## World, NPCs, life
- [~] Shelves reworked: Small/Big/Glass Shelf are proper wall shelves, low cabinet tier + set-back eye-level board, stock on BOTH tiers, joints snapped flush. Display/Gold Case stock no longer pokes through the glass (slot MaxHeight + scale-to-fit). Decor (plants, lamps, statues, fountain, trophy) goes to Codex as meshes, not parts
- [ ] Shop feels lively like a real one
- [~] Workers greet you: every hired worker turns, waves and says a "Hey boss!" line when you walk up (once a minute each)
- [~] Greeter greets every customer walking in (18 studs, was 10 and 70% silent), waves, and welcomes visiting players by your name
- [~] Each open upper floor gets a floor worker by the stairs who greets shoppers coming up; spawns the moment the floor is bought
- [~] Play table: two customers come in together, sit on facing stools, take turns slapping real cards on the felt, winner bounces + GG, both pay
- [ ] Special customer interactions
- [ ] Polish NPC animations
- [x] Vending machine station: already a buildable level 4 station
- [~] Card Grading Station (level 7, $45k): customers bring a card, press E, stop the needle; grade 6-10 sets the pay; card goes home in a slab. Signed cards later

## Progression and retention
- [ ] Study progression and retention in management games (The Sims and others) and front-page Roblox games; write it up
- [ ] Visual progress that feels real (possibly remodel how the shop expands)

## World extras
- [~] Skyscraper border: 29 towers on a closed 590-stud ring (glass towers, setbacks, stone column blocks, ribbon offices) on a continuous podium, Skyline* material variants made from the shop's own Brick/Stone/Panels/Wall; Location2's parking stays hidden behind it. Daniel's original ring backed up in ServerStorage.Border_Original_20261105

## Release
- [ ] Server size (permission given)
- [ ] Repopulate the plots for multiplayer
- [ ] Game description (study front-page descriptions first), genre and subgenre, the maturity questionnaire
- [ ] Thumbnails: check tools (Figma MCP, the roblox-thumbnail skill, vault notes)
- [ ] Final ultimate checklist report to Daniel

## Codex audit follow-up

- [x] Hotbar uses its authored scaled 0.04 outline at runtime. Audit found and replaced eight fixed-size instances and seven runtime script sources. Desktop, phone and console rendering remain open.
- [~] Checkout and pack opening now exclude each other on the server. The till waits for the pack reveal to finish, then restarts the entry dwell. Fixture passed; needs a player run.
- [~] Starter walls, staff door, storefront, roof and upstairs effects verified across widths in cloned plots. Real traffic and door animation still need a fresh run.
- [ ] Capacity blocker confirmed: 60 configured slots, one claimable primary plot. Joining without a shop now shows an explicit message instead of dropping into a broken HUD. Matchmaking configuration remains open.
- [ ] Gifting UI and durable recipient/receipt delivery, nine badge IDs, cross-server and device tests, Creator Hub configuration and final release verification remain open.
