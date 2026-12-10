---
tags: [roblox, card-shop, checklist, release, report]
status: report to Daniel. [x] done and compiled in Edit (NOT playtested), [!] needs Daniel, [ ] still open
reviewed: 2026-11-06
---

# My Soccer Card Empire: ultimate checklist (2026-11-05/06)

Nothing below has been playtested; every script compiles in Edit. Playtest the till, the build-up start and the grading station first.

## Bugs fixed
- [x] Counter bag growing huge and blocking the till. Streaming delivered bag parts mid pop-in, and the relative ScaleTo "restore" blew them up 20x. Now every part is posed from its own saved rest size, and the bag streams as one Atomic model.
- [x] Packs can't be opened while at the counter.
- [x] Re-entering the till right after Exit (0.65s dwell plus a 3s grace period).
- [x] "Open Second Floor" pad not refreshing, and upstairs pads missing.
- [x] Floor-2 stairs can't be built on.
- [x] Counter card root part transparent.
- [x] Customer arm twitch (time-smoothed reach IK).
- [x] Admin panel: thinner tabs, one scrolling Packs list (ScrollSizing), and a new Commands page.
- [x] Notifications stay visible with a menu open; they no longer slide away.
- [x] Display and Gold Case stock no longer pokes through the glass: every slot has a MaxHeight and stock scales to fit.

## New: tycoon build-up start (Daniel's request)
- [x] A new player starts on the bare floor. Pads stand where each piece goes:
  - Build Conveyor and Build Counter (FREE)
  - Walls (+roof) $150
  - Windows and Doors $400
  - Shop Sign and awning $900
- [x] Pieces rise out of the floor when bought. Locked pieces are fully gone: invisible, no collision or touch, prompts and screens off.
- [x] No packs until the conveyor exists; no customers until the counter exists; no till zone without the counter.
- [x] Normal upgrade pads appear once the conveyor and counter are up.
- [x] Old saves get everything pre-built. New locations come ready-made.
- [x] Tutorial is two short orders longer: "Build your conveyor", then "Build your counter", arrows on the pads with praise and a chime.
- [x] `!buildall` / `!resetbuild` to test.

## World
- [x] Skyscraper border: 29 towers in a closed ring at radius 590. Glass towers, setbacks, stone column towers and ribbon offices on a continuous podium, using Skyline* MaterialVariants made from the shop's Brick/Stone/Panels/Wall. The original ring is in ServerStorage.Border_Original_20261105.
- [x] Shelves rebuilt as real wall shelves: a low cabinet tier plus a set-back eye-level board, stock on both tiers, joints snapped flush. Glass Shelf is the premium white, glass and brass version.
- [!] Decor needs MESHES from Codex (not parts): Plant, Lamp, Fountain, Champion Statue, Trophy Stand, Bench, Rug, Trash Can.

## NPCs and life
- [x] Workers greet you: they turn, wave and say a "Hey boss!" line, once a minute each.
- [x] Greeter greets every customer (radius 18) with a wave, and welcomes visiting players by your name.
- [x] Upstairs floor workers on every open floor greet shoppers coming up.
- [x] Play table: two customers sit on facing stools, take turns slapping real cards on the felt, the winner bounces and says GG, and both pay.
- [x] Held cards: a real 4-card stack in both hands at the chest; the best card faces you.

## Stations
- [x] Vending Machine: already a buildable level 4 station.
- [x] Card Grading Station (level 7, $45k): customers bring a card, you press E and stop the needle. Grades 6-10 set the pay (up to x2.2), and the card leaves in a slab.
- [ ] Signed cards (later).

## HUD and feel
- [x] Weather pill, top right: the current weather plus "Ends in" or "<next> in". Daniel repositioned it himself.
- [x] Weather reveal rework: a tinted screen wash, spinning rays, "for Xm" duration, and the icon flies into the pill. Duplicate toast removed.
- [x] Juicy menu open: every menu drops in tilted, overshoots and settles (~0.28s); Build only scales.
- [x] XP fly-to-bar popup on every XP gain; gains close together merge.
- [x] Custom hotbar replaces Roblox's backpack: game-styled slots, 1-9, click/tap, L1/R1, held slot gold and lifted.
- [x] Settings: Tips, NPC Chat, XP Popups, Shadows, Weather Sky (on top of Music, SFX, UI Motion, Low Effects). The list scrolls.
- [x] Proximity prompt v2 (Card Game Thing look): dark key circle with layered shadows, translucent pill, gold rim, gold hold ring, spring pop, click/tap, console glyphs. The old ShopPrompts is disabled, not deleted.
- [x] Index review: consistent with Shop and Rewards (house style), left as is.

## Tutorial and tips
- [x] "Click/Tap to open your pack" shows a tapping finger with click ripples (new TutorialKit `Gesture`).
- [x] Phone step forces the phone visible so the pointer reaches it.
- [x] TutorialKit `Tip()`: a "Heads up" card, queued, shown once per player (saved), with its own ScreenGui. Tips:
  - first shop close (reopen with the top button or the sign outside)
  - idle with money (press Build)
  - empty shelves
  - first weather
  - next affordable build piece

## Admin
- [x] Commands page in the admin panel, plus new commands:
  - `!xp`, `!level`, `!floors`, `!nextcustomer`, `!rush`, `!openshop` / `!closeshop`, `!endday`
  - `!autoadmin`, `!autoevent`, `!buildall`, `!resetbuild`
  - forced customer kinds
- [x] Auto admin: every 15-25 min, a server-only free event (2x Luck, Customers or Sales for 5 min, a DJ party, or a Silver pack rain). Never global, never while an admin event is running.
- XP comes from:
  - each sale's XP (till, stations, cashier)
  - 2 per pack opened
  - end of day: 20 + 2 per happy customer

  The level-up simulate command is `!levelupfx [level]`.

## Monetization (all created on Roblox)
- [x] Bank of Cash 3728686374 (R$1999), 2x Cash 3728686377 (R$49), 2x Luck 3728686379 (R$49).
- [x] Server Luck 3728697430 (R$99): x2 luck for everyone in the server for 15 min, announced with the buyer's name.
- [x] Gifting: a GIFT toggle on the shop's top bar, then a player picker (friends first). Pass gifts use twin products:
  - VIP 3728697434
  - Double Cash 3728697439
  - Lucky Packs 3728697443
  - Max Tips 3728697446
  - Big Hands 3728697448
  - Promoter 3728697452
  - Better Flyers 3728697456

  Cash and boosts gift directly. Receipts are deduped against the buyer, and if the recipient left, the gift goes to the buyer.
- [!] Badges: the code is ready (BadgeAwards plus PackCards.Badges: Welcome, First Sale, Icon Pull, Level 10, Moving On Up), but the ids are 0. The Open Cloud key lacks the badge scope. Either add `legacy-universe.badge:write` to the key, or make the 5 on Creator Hub and paste the ids into PackCards.Badges.
- [!] I overwrote an older ServerScriptService.BadgeAwards (1425 chars) without reading it first. Recover the old one from the last saved/published version (File > Version History) if it had real badge ids.

## Images for Codex (where they go)
**Full brief with context, style and slot paths: [[2026-11-06 - Soccer Card Empire - Codex Image Brief]].** The short list below is the old version; there are 9 badges now, not 5.
- Shop > ActionRow > CustomerRush > ImageLabel: a crowd of customers rushing in.
- Shop > ActionRow > CallWeather > ImageLabel: a weather cloud with a rainbow or sun.
- Shop > ActionRow2 > NewStock > ImageLabel: a stack of delivery boxes.
- Shop > ActionRow2 > ServerLuck > ImageLabel: a big clover over a group of players (it currently borrows the 2x Luck icon).
- Badge art, 512x512: Welcome, First Sale, Icon Pull, Level 10, Moving On Up.
- Grading Station build-menu preview: none needed (live 3D preview).
- Weather icons in CardShop.WeatherIcons: RAINBOW and AURORA still use stand-in icons.

## Release
- [x] Plots repopulated (Plot2-6 plus per-home Location2 shells; done in parallel by Daniel/Codex). No solid overlaps between neighbours.
- [!] Server size: set to 6 on Creator Hub (Places > Configure > Server Fill > Max Players). The API key has no place scope, and the built-in browser isn't signed in to Roblox.
- [!] Description, genre and questionnaire: text below; paste it on Creator Hub.
- [!] Thumbnails: tools exist (roblox-thumbnail skill and the vault notes; the Figma MCP needs the plugin window open). Not made yet.
- [ ] Progression study write-up: still to write. The tycoon build-up start is the first visual-progress change.

### Description (paste)
Build your own card shop from the bare floor and turn it into a soccer card empire!

- Rip packs and pull rare and mutated soccer cards
- Stock your shelves and serve customers at the till yourself
- Build it up piece by piece: conveyor, counter, walls, windows, then whole new floors
- Hire staff, add arcade machines, card tables and a grading station
- Weather events boost mutations: Golden Hour, Diamond Skies, Blood Moon and more
- Gift passes and cash to your friends

Like the game for more updates!

### Genre / subgenre
Simulation > Tycoon (Roblox's genre list puts tycoons under Simulation).

### Maturity questionnaire (answers that match the game)
- Violence: none. Blood: none (the "Blood Moon" weather is just a red sky).
- Crude humor, language, romance, drugs, alcohol, gambling: none.
- Paid random items: NO. Packs are bought with in-game cash only; Robux never buys a random pull.
- Free-form user creation: no. Text chat: Roblox default, with filtered admin messages.
- Expected rating: Minimal.

## Review pass over Codex/ChatGPT's work (2026-11-06, Claude)
- [x] Pass card gift buttons: rebuilt to Tackle's real layout. A square Gift button sits above a full-width price button; it used to be a tiny box squashed beside the price.
- [x] Removed my old GIFT toggle and picker, and their DockClient code. That code waited on the removed picker and would have stopped the whole shop from wiring up.
- [x] Gift recipient picker restyled into our HUD language:
  - navy slot rows with the top-lit gradient and dark lip
  - avatar well with a gold rim
  - stacked white name, light-blue @username
  - bigger gift button
- [x] GiftDelivery (Codex) reviewed. It's sound: the intent is saved before purchase, a ledger pins each receipt to one recipient, and the mailbox delivers to offline recipients. I added a 15-minute expiry on abandoned "pending" intents; without it, a buyer who disconnected mid-checkout could never gift that pass again.
- [x] Grading (Codex made it server-timed): closed a NEW double-pay hole. A second Stop within the 0.6s slab delay paid again; now there's one stop per card.
- [x] ShopSize: Codex fixed the cached-transparency bug, but the identical bug existed for CanCollide. Bought walls could have come back walk-through. Fixed the same way (uses ShopBuild's saved collide).
- [x] Leaderboards restyled from beige to our look:
  - coloured top-lit header per board (Money green, Packs orange, Sales blue, Pull purple)
  - heavy white text with black strokes
  - navy rows, with gold, silver and bronze medals for ranks 1-3
  - colours pre-softened for the colour correction
  - the duplicate floating title is hidden
- [x] Indoor furniture: removed the last Universal variants (grading station). Wood parts now use CardShopCabinetWood, the rest plain SmoothPlastic.
- [x] Created 2x Offline Earnings: 3728761465, R$25. It's wired into PackCards.OfflineDoubleProductId, so the button can show now.
- [x] Compile sweep: 148 live scripts, 0 errors.
- [!] Still open:
  - live two-player gift purchase test
  - badges (ids 0)
  - Creator Hub settings: server size, description, genre, questionnaire
  - fresh-save FTUE playtest
  - mobile profiling
  - the rbxassetid://203785492 warning

## Pass 3 (2026-11-06, Claude)
- [x] Settings > Codes row rebuilt. The Redeem button said "On" (cloned from a toggle). Now:
  - the code box is a dark field with a black outline and white text, matching the HUD
  - label, field and button sit on one line, with the status underneath
  - result colours are bright green and bright red so they read on the dark panel
- [x] Shelf price tags: transparent background, white heavy name plus green price, both outlined. Upper tags sit flat on the shelf lip, so they no longer reach the board above; lower tags sit in front of the drawers and handles.
- [x] Music is now a shuffled playlist of 11 licensed calm tracks (6 APM bossa nova, 5 DistroKid lofi/chill). No repeats until the whole deck has played, a 1.6s fade-in, it pauses during DJ parties, and it skips any track that fails to load.
- [x] Menu animation redone after studying "game"'s PanelAnimation:
  - open: the frame springs up from below; the colour bar drops in from above; the content rises in a stagger
  - close: a snapshot copy snaps down and shrinks, so the real frame hides instantly and toggle logic never breaks
  - Reduced Motion still disables it
- [x] Premium boost: +10% on every sale for Premium members (PlayerData.SaleMultiplier).
  - The chip uses the Premium logo from the Free Icon Pack, uploaded as image 122366063968179.
  - For non-members the chip is dimmed and tapping it opens PromptPremiumPurchase.
  - Buying Premium mid-session updates the bonus straight away.
- [x] Group rewards for "apple and sonion" (614869627, owned by yo_aduns):
  - tap the group chip: PromptJoinAsync, then a server-verified one-time claim (15 of your best pack in cash)
  - +5% on every sale while you're a member
  - the server double-checks with GetGroupsAsync, because IsInGroupAsync is stale right after joining
  - a post-tutorial tip invites players 8s after they finish
- [!] Thumbnail: staged in workspace._ThumbnailStage. Couldn't capture because a playtest was running. Delete the folder when done.

### Gameplay description (for the game page / pitch)
You start with an empty floor and a dream: become the biggest soccer card dealer in town. Build your shop piece by piece, starting with the conveyor and counter, then walls, windows and a big sign out front. Packs roll in on your conveyor. Rip them open for a chance at rare Icon cards and glowing mutated cards, or stock them sealed. Fill your shelves, then step behind the till to serve customers yourself: bag their items, take their card or cash, and watch the tips roll in. Every sale grows your empire. Hire cashiers, stockers and a greeter, and add arcade machines, card tables where customers battle each other, and a grading station where you rate cards yourself. Open a second and third floor, then a whole new location. Special weather (Golden Hour, Diamond Skies, Blood Moon) supercharges mutations, so time your pack openings. Climb the global leaderboards, gift passes to friends, and build the ultimate soccer card empire.

### Thumbnail prompt (for an image model)
3D Roblox-style render, bright cartoony lighting, 16:9. A classic Roblox "bacon hair" avatar (orange-brown swoopy hair, blocky R15 body, simple smiling face) in a sharp dark navy suit, white shirt and blue tie, stands centre-frame in a confident Tony Stark pose: arms stretched wide to the sides, palms up, chin slightly raised. Two glossy soccer trading cards float fanned above each palm, with shiny gold and blue borders and visible player art. Behind him is a fully built cream-and-white two-storey card shop with big glass windows, shelves of colourful card packs inside, a red-and-white striped awning and a bold "CARD SHOP" sign. Low hero angle looking slightly up, a few sparkles and card particles in the air, a soft blue sky with puffy clouds and a city skyline in the far background. Saturated, clean, high-contrast Roblox front-page thumbnail style. No text.

### Lost-task audit (from every message since 2026-11-05)
Done: everything in the 11-05 lists, plus the tycoon build-up, Codex review fixes, settings codes, price tags, playlist, menu anim, Premium and group rewards.

Not done, still owed:
1. Badges: ids are 0 (the key lacks the badge scope).
2. Creator Hub: server size 6, description, genre, maturity questionnaire (the browser isn't signed in to Roblox).
3. Signed cards: deferred by Daniel.
4. Progression and retention study write-up (management games, Sims-style).
5. Thumbnail capture: staged, waiting for the playtest to end.
6. Codex's open list, to verify in a playtest:
   - first-pack mid-tier card
   - checkout tutorial advancing when customers leave
   - till proximity prompt and tray glow
   - bounded queue
   - cars yielding
   - fresh-save FTUE
   - mobile profiling
7. The rbxassetid://203785492 warning.
