# Monetization teardowns: top-earning and fastest-growing Roblox games, December 2026

Source key used below (all read 2026-12-17):
- "Vault: X.md" = Daniel's own teardown at /home/claude/claude-brain-backup/vault/Markdown/92 - Game Library/X.md (passes pulled live from Roblox's game-passes API by his gameinfo.py, mostly on 2026-12-16; some 2026-11-26). Read-only, not edited.
- "Snapshot 12-16-2" = /home/claude/claude-brain-backup/vault/Markdown/91 - Chart Tracker/snapshots/2026-12-16-2.json, taken 2026-12-16 18:34 UTC. Top Earning rank quoted for the computer / US view ("TE-PC") and the phone / Canada view ("TE-phone"). Top Earning = "total robux spent in the last 7 days", min 5,000 daily users (sort's own info text in the snapshot).
- "RoTerminal TE 12-12" = [roterminal.co Top Earning](https://roterminal.co/charts/top-earning.md), All Locations / All Devices, taken 8:01 AM ET 2026-12-12 (top 35 only).
- "Passes API" = https://apis.roblox.com/game-passes/v1/universes/{universeId}/game-passes?passView=Full&pageSize=100 fetched via WebFetch (the tool returned stored copies with their own retrieval dates, noted per game).
- Rank caveat: the computer/US view and RoTerminal's all-device view differ a lot for phone-heavy games (Steal An Egg is TE-PC #35 but RoTerminal #4). Treat RoTerminal's all-device rank as the better money signal and the PC rank as a floor.

## Q1. What do the top games in each family sell, at what prices, and which item is the top seller?

### Takeaway
The biggest earners in the new wave run very few passes (2 to 6) at 99 to 499 R$ and make their money from consumable dev products tied to luck, time, and stealing (Steal a Brainrot server luck up to 2,999 R$ per 15 minutes; Lucky Blocks to 2,399 R$; Chop a Tree strength packs at 1,700 R$). Mid-tier games that cannot sell luck sell big-ticket permanent unlocks instead (Patrol Sim helicopter 1,799 R$, Chop a Tree dragon mount 1,999 R$).

### Cited Findings

#### Master table: rank, size and pass ladder
| Family | Game (universeId) | TE rank | CCU (date) | # priced passes | Pass price range R$ | Most expensive pass |
|---|---|---|---|---|---|---|
| Steal / defend | Steal a Brainrot (7709344486) | TE-PC #48, TE-phone #45, RoTerminal #23 | 125k (12-16) | 3 | 299 to 7,999 | Admin Commands 7,999 |
| Steal / defend | Steal An Egg (10563114921) | TE-PC #35, TE-phone #23, RoTerminal #4 | 522k (12-16); 1.08M (12-12) | 2 | 299 to 467 | X2 Growth Speed 467 |
| Steal / grow | Chop a Tree and Grow an Egg (10774649708) | TE-PC #25, RoTerminal #29 | 70k (12-16) | 9 | 199 to 1,999 | Infernal Dragon mount 1,999 |
| Grow / restock | Grow a Garden (7436755782) | TE-phone #83 | 15.7k (12-16) | 0 on sale | n/a | Premium Seed Pack (off sale) |
| Throw / snipe | Snipe For Animals (10776692342) | TE-PC #9, TE-phone #11, RoTerminal #5 | 202k (12-16); 657k (12-12) | 2 | 149 | x2 Range / x2 Money 149 |
| Throw / snipe | Throw An Egg Into Space (10775691788) | TE-PC #50, TE-phone #39, RoTerminal #32 | 68k (12-16) | 5 | 149 to 499 | Mega Lucky X20 499 |
| Throw / snipe | Throw Food For Animals (10766972131) | TE-phone #75; RoTerminal #18 | 25k (12-16); 142k (11-26) | 2 | 99 to 149 | x2 Training Power 149 |
| Build + test | Build an AI (10776505075) | TE-PC #32, TE-phone #34 | 68k (12-16) | 6 | 99 to 499 | OP Pack 499 |
| Build + test | Advanced Engine Simulator (10779609311) | not in top 93 | 15.3k | 6 | 49 to 449 | EVERY GAMEPASS 449 |
| Build + test | Bike Engine (10780711325) | not in top 93 | 22.5k | 23 priced | 5 to 699 | Skyrift bike 699 |
| Job sim | Patrol Sim (10768372261) | TE-PC #45, TE-phone #47 | 36k | 4 | 399 to 1,799 | Helicopter 1,799 |
| Job sim | Lifeguard Sim (10776249452) | not in top 93 | 13.4k | 6 | 99 to 499 | Private server controls / Cabin boat / Permanent Double XP 499 |
| Job sim | 911 operator simulator (10774761250) | not in top 93 | 20.8k | 0 | none | none |
| Lobby run | Road to Area 51 (10776816185) | TE-PC #57, TE-phone #54 | 90k | 7 | 79 to 399 | VIP 399 |
| Lobby run | 99 Nights in the Forest (7326934954) | TE-PC #56, TE-phone #62, RoTerminal #12 | 175k (12-16); 288k (12-12) | 1 | 199 | Decorator Pass 199 |
| Lobby run | Survive the Liminal Train (train game; may or may not be "The Last Train") | not checked | 16k | 14 | 29 to 1,399 | Angel Pack 1,399 |
| Lobby run | Horror One Block | not checked | 26k | 8 | 149 to 699 | Antimatter Rifle 699 |
| Roll / gacha | Anime Pixel Legends (10774764208) | TE-PC #3, TE-phone #5, RoTerminal #8 | 1.27M (inflated by alts) | 7 | 99 to 399 | 2x Drops 399 |
| Roll / gacha | Anime Champions X (10778033190) | TE-phone #29 | 9.6k | 11 | 65 to 2,499 | Super Lucky 2,499 |
| Roll / gacha | Link Start (10773025436) | TE-PC #13, TE-phone #13 | 9.9k | 2 | 99 | Vanity / SP Color 99 |
| Roll / gacha | Grimwilds (9926275858) | TE-PC #37, TE-phone #42 | 6.7k | 2 | 499 to 599 | Runekeeper's Favour 599 |
| Roll / army | Build an Army! (10777341527) | not in top 93 | 4.6k | 8 | 49 to 349 | 10x Speed / 4x Luck 349 |
| Fill / tycoon | Flood a House (10774945867) | not in top 93 | 14.9k | 10 | 9 to 599 | VIP 599 |
| Fill / tycoon | Dig the Desert (10777397124) | not in top 93 | 5.3k | 9 | 99 to 599 | Twin Archetypes 599 |
| Fill / tycoon | Clean a Pool | not checked | 26k | 13 priced | 9 to 199 | Water Minigun 199 |
| Fill / tycoon | Feed a Million People (10779812821) | not in top 93 | 8.7k | 3 | 179 to 399 | 2x Scrap 399 |
| Fill / tycoon | Zoo Builder Tycoon (10455280395) | not in top 93 | 5.3k | 11 | 99 to 399 | Golden Nurse 399 |
| Fill / tycoon | Build Your WaterPark (10778517716) | not in top 93 | 9.0k | 7 | 149 to 699 | X4 Build Height 699 |
| Defense | Musket Defender (10778151187) | not in top 93 | 7.9k | 3 | 99 to 399 | 2x Money 399 |
| Music | Jazz Band Simulator (10779613180) | not in top 93 | 5.3k | 3 | 79 to 119 | Throwables 119 |

Sources for the table: ranks and CCU from Snapshot 12-16-2 and [RoTerminal TE 12-12](https://roterminal.co/charts/top-earning.md); pass counts from the per-game rows below.

#### Per-game detail

**Steal a Brainrot**
- Passes: Admin Commands 7,999, VIP 375, 2x Money 299 (Passes API stored copy 2026-11-17) [Passes API 7709344486](https://apis.roblox.com/game-passes/v1/universes/7709344486/game-passes?passView=Full&pageSize=100)
- Server Luck: 2x 249 R$, 4x 499 R$ (requires 2x), 8x 2,999 R$ (requires 4x), each 15 minutes, server-wide, re-buying stacks another 15 minutes; article calls them "gamepasses" but they are not in the passes API, so they are consumable dev products (inferred) [u7buy, 2026-08-10/11](https://www.u7buy.com/blog/steal-a-brainrot-luck-guide/)
- Lucky Blocks: Mythic 175, Brainrot God 599, Secret 2,399 R$ in the in-game Robux Shop; Robux Lucky Blocks disabled in some regions [allthings.how, updated 2026-01-02](https://allthings.how/steal-a-brainrot-lucky-blocks-explained-costs-odds-and-best-drops)
- Single Brainrots for Robux (e.g. Noo La Polizia 499, an Epic for 29) and Doi Doi Do 29 [buffget, dated 2026-04-08 but internally inconsistent: low confidence](https://buffget.com/news/steal-a-brainrot-robux-guide-boosters-and-rare-auras)
- HUD "Shop" opens a Robux store with SHOP, GEAR, GAMEPASSES and MONEY tabs; a second purple "Robux Shop" stall sits across the conveyor belt; 41 tools sold for cash gated by rebirths, ending in Grief Shield $10B [allthings.how, updated 2026-11-10](https://allthings.how/every-steal-a-brainrot-shop-item-with-its-price-and-rebirth-requirement/)
- Base lock is 30 s base plus 10 s per rebirth (no Robux price found) [buffget](https://buffget.com/news/steal-a-brainrot-robux-guide-boosters-and-rare-auras)

**Steal An Egg**
- Only 2 passes: X2 Money 299, X2 Growth Speed 467 (eggs hatch twice as fast); dev products not public; Robux egg / luck / skip inferred, not seen [Vault: Steal An Egg.md, 2026-11-26]
- Daniel's note: "only 2 cheap passes shows monetization is in dev products" [Vault: Steal An Egg.md]

**Chop a Tree and Grow an Egg**
- 9 passes: Infernal Dragon mount 1,999; Shadow Wyvern 999; Abyss Drake 649; Quick Hatch 467; Venom Chimera 449; Double Income 399; Frost Behemoth 299; Bigger Pen 299; Storm Raptor 199. Six of nine are mounts that also boost strength ("18 MOUNTS that boost your Strength up to x100") [Vault: Chop a Tree and Grow an Egg.md, 2026-12-16]
- Dev products seen on video: strength packs ("1,700 Robux for 512x strength"), instant egg grow, hatch-timer skip, Robux to steal another player's egg ("2,000 Robux to steal it"), 10-hour egg-steal protection (paid status unclear); gifting shop items to friends [Vault: Chop a Tree and Grow an Egg.md]
- Went from uncharted to Top Earning #31 in 12 days [Vault: Chop a Tree and Grow an Egg.md]

**Grow a Garden**
- Passes API: one pass, Premium Seed Pack, off sale (stored copy 2026-12-05) [Passes API 7436755782](https://apis.roblox.com/game-passes/v1/universes/7436755782/game-passes?passView=Full&pageSize=100). So all revenue is dev products.
- Seed shop "Restock" button costs 79 R$; stock refreshes free every 5 minutes [Beebom, updated 2026-04-03](https://beebom.com/grow-a-garden-seed-shop-guide)
- Robux seed prices (older, Sept 2025): Friendship seeds Broccoli 768, Potato 839, Brussels Sprout 897, Cocomango 939 R$; Evo seeds 99 / 119 / 149 / 179 R$; Honey and event stalls offer Robux alternatives [allthings.how, updated 2025-09-29](https://allthings.how/grow-a-garden-seeds-and-seed-packs-how-to-get-every-type)
- Rare seeds are scarce by design: Beanstalk is 10M Sheckles with 0.05% chance to appear in stock [Sportskeeda, undated](https://www.sportskeeda.com/roblox-news/beanstalk-grow-garden-seed-price-rarity-harvest-value)
- Now only TE-phone #83 at 15.7k CCU (Snapshot 12-16-2): the 2025 giant has faded.

**Snipe For Animals**
- Passes: x2 Range 149, x2 Money 149, Christmas Pass Premium and Plus (no price yet) [Vault: Snipe For Animals.md, 2026-12-16]
- "Lucky Snipes": a shop consumable that auto-applies to the next shot and boosts the roll; looks like a dev product, price unverified [Vault: Snipe For Animals.md]
- Top earning climbed 70 to 11 with only two cheap passes [Vault: Snipe For Animals.md]; TE-PC #9 on 12-16 (Snapshot 12-16-2); RoTerminal #5 on 12-12 [RoTerminal](https://roterminal.co/charts/top-earning.md)

**Throw An Egg Into Space**
- Passes: Triple Throw 199, Mega Lucky X20 499, Auto Throw 199, Lucky X5 199, 2x Cash 149, Fat King Rabbit and 2x Growth (no price). Comment: "Bro spent 20k robux just to get humbled by a disco dog"; gifting requests in comments [Vault: Throw An Egg Into Space.md, 2026-12-16]

**Throw Food For Animals (wave parent)**
- 2 passes: x2 Training Power 149, x2 Cash 99; everything else must be dev products (inferred); was Top Earning #6 phone global per an 11-23 vault note [Vault: Throw Food For Animals.md, 2026-11-26]
- Clone pass counts: Throw a Seed 6 (top 799), Fish for Secret Animals 12 (349 bundle), Throw a Friend for Monsters 12 (999), Net a Fish 32 (999); wave pass types: 2x Training, 2x Luck, 2x Cash, VIP, Auto, Offline Pro, Skip Cutscenes/Reveal, slot expansions [Vault: _Wave - For Animals clones.md]

**Build an AI**
- 6 passes: OP Pack 499, VIP 249, 2x Compute 299, 2x Cash 199, Starter Pack 99, Express Delivery 99 (stored copy 2026-12-06) [Passes API 10776505075](https://apis.roblox.com/game-passes/v1/universes/10776505075/game-passes?passView=Full&pageSize=100)
- 2x Compute permanently halves model test time; passes survive a data reset; liking plus group join gives free crates and a respec [Of Zen and Computing, 2026-12-10](https://www.ofzenandcomputing.com/roblox-build-an-ai-beginners-guide/)

**Advanced Engine Simulator**
- 6 passes: EVERY GAMEPASS 449, VIP 199, 2x Cash 149, Bottomless NOS 99, Pit Crew 49, Flame Colors 49. Parts sold for Robux beside the cash price (best turbo 80 R$ in the parts shop); a "bargain" offer right after joining [Vault: Advanced Engine Simulator.md, 2026-12-16]

**Bike Engine**
- 26 passes (23 priced): Skyrift 699, Mega Pack 499, Volt Bike 349, Performance Pack 199, Surge 149, Vantex R7 Sol 149, Infinite Rocket Booster 129, VIP 129, 2x Cash 129, Rocket Booster 99, All Tools 99, Infinite Nitro 79, Cosmetic Bundle 79, Rage Helmet 79, Unlimited Objects 59, Starter Pack 39, Any Colour 35, Longer Replays 29, Underglow / Exhaust Flame / Tyre Smoke Colours 25 each, Nitro 12, Replay Speeds 5. In-game shop also sells cash and crates; paid sandbox props [Vault: Bike Engine.md, 2026-12-16]

**Patrol Sim**
- Passes: Helicopter 1,799, S.W.A.T 999, Custom Server+ 699, K9 Unit 399, Motorcycle Pack (off sale). Passes unlock whole teams, vehicles and call types, not stats. Free private servers; liveries only equip in private servers. TE #47 with 4 live passes. P2W backlash in comments ("Half of the game features behind a paywall"). Dev products not seen [Vault: Patrol Sim.md, 2026-12-16]

**Lifeguard Sim**
- On sale: Custom Lights 99, Custom clothes 249, Private server controls 499, Cabin boat 499, Offshore boat 399, Permanent Double XP 499; off sale: Helicopter, Ambulance, Call runner (stored copy 2026-11-29) [Passes API 10776249452](https://apis.roblox.com/game-passes/v1/universes/10776249452/game-passes?passView=Full&pageSize=100)
- Daniel's chart report: Lifeguard Sim, the noun-swap follower, fell to #89 in Simulation while Patrol Sim climbed [Vault: 90 - Research Inbox/2026-12-16 - Chart Report.md]

**911 operator simulator**
- Passes array empty (stored copy 2026-12-08) [Passes API 10774761250](https://apis.roblox.com/game-passes/v1/universes/10774761250/game-passes?passView=Full&pageSize=100); grew 3.6k to 20.7k CCU [Vault: 2026-12-16 - Chart Report.md]

**Road to Area 51**
- Passes: VIP 399, 2x Health 299, 2x Money 249, Pro Pack 199, Supply Pass 149, Shotgun 99, Big Backpack 79, Limited Tank (off sale). Lobby has a "UFO CRATE" stand (likely gacha, price unread), General Store and Outfitters around the truck lot [Vault: Road to Area 51.md, 2026-12-16]

**99 Nights in the Forest**
- Passes: Decorator Pass 199 on sale; Diamond Hunter Pass, Ranger Class, Medic Class off sale (stored copy 2026-12-13) [Passes API 7326934954](https://apis.roblox.com/game-passes/v1/universes/7326934954/game-passes?passView=Full&pageSize=100)
- Diamond packs 99 to 2,500 R$ (largest 700 diamonds for 2,500 R$); classes bought with diamonds (Assassin 500 diamonds) [Sportskeeda, undated](https://www.sportskeeda.com/roblox-news/how-get-diamonds-99-nights-forest). So the class gacha / class shop is funded by a premium currency dev product.

**Survive the Liminal Train**
- 14 passes: Fast Travel 29, Starter Pack 35, Slap pet & toy 39, +1 Gear Slot 39, Drama Pack 49, Driver's Seat 99, Boombox Radio 109, 2X Coins 199, Private Carriage 199, Moonlight Pass 299, Winter Pack 399, heart pack 777, Dream Pack 999, Angel Pack 1,399. Driver's Seat and Private Carriage sell status on the shared train [Vault: Survive the Liminal Train.md]

**Horror One Block**
- Passes: Antimatter Rifle 699, Golden Minigun 599, 2x Emeralds 599, Mining Laser 499, Ray Gun 499, Flamethrower 499, Space Pistol 199, VIP 149; mostly weapon passes [Vault: Horror One Block.md]

**Anime Pixel Legends**
- Passes: 2x Drops 399, VIP 199, 2x Speed 149, Bigger Bag 149, More Pet Storage 149, Skip Summon Animation 99, Instant Crest Roll 99, Hatch All (off sale). "SKIP ANIMATION: GET THE PASS" button sits on the summon banner; a "Paid x10" summon sits next to gem summons; SHOP tab on the left rail; speed toggle and AUTO on the battle HUD. CCU heavily inflated by alt / bot farms because code rewards and trading make fresh accounts worth real money [Vault: Anime Pixel Legends.md]

**Anime Champions X**
- Super Lucky 2,499, Shiny Hunter 999, Mega Storage 499, 2x Gold 399, Season 1 Premium Pass 399, VIP 349, 2x Battle XP 299, Extra Storage 149, Lucky 99, Nostalgia Mode 99, Auto Attack 65; players call it a cashgrab; daily gifts and limited holiday items [Vault: Anime Champions X.md]

**Link Start**
- Passes: Vanity 99, SP Color 99 (others off sale). TE #13 at under 10k CCU, so money likely from dev products such as race rerolls or lives (unverified) [Vault: Link Start.md]

**Grimwilds**
- Two supporter passes: Runekeeper's Favour 599, Supporter's Seal 499; race rerolls for Robux; "ptw rolls" complaint [Vault: Grimwilds.md]

**Build an Army!**
- 10x Speed 349, 4x Luck 349, 5x Speed 199, 2x Luck 199, 2x Cash 99, Faster Rolling 99, Auto Roll 49, Nuke [PERMANENT] 49 (stored copy 2026-12-15) [Passes API 10777341527](https://apis.roblox.com/game-passes/v1/universes/10777341527/game-passes?passView=Full&pageSize=100)

**Flood a House**
- VIP 599, Water Minigun (Forever) 499, Dual Water Guns 199, Unlimited Water Capacity 199, Lucky Eggs 199, Instant Hatch 199, x2 Cash 99, x2 Gems 99, Fast Rolls 49, Sprint 9. Gems second currency. Minigun appears as an in-world buyable mid-run; 2x cash offered mid-run [Vault: Flood a House.md]

**Dig the Desert**
- Twin Archetypes 599, VIP 399, x2 Cash 249, Auto Sell 249, Starter Pack 149, Expedition Pack 149, Never-Full Bag 129, x2 Dig Speed 119, Fast Machines 99. Lobby store sells passes, starter packs, archetype spins and luck; Auto Sell is pitched when the bag fills ("I know it's 200 Robux, but we need this"); group join +10% cash [Vault: Dig the Desert.md]

**Clean a Pool**
- 21 passes, many tiny: Water Minigun 199, Pool Magnet 179, Golden Watergun 149, Unlimited Capacity 99, 2x Emeralds 79, Unlimited Water 49, 2x Capacity 49, Pro Tools 29, Poolside Pass Premium 19, Starter Pack 9, 2x Coins 9, Rainbow Tools 9, Cleanup Effects 9. A physical "Robux table" of items in the world [Vault: Clean a Pool.md]

**Feed a Million People**
- 2x Scrap 399, VIP 249, Rocket Launcher 179 (stored copy 2026-12-16) [Passes API 10779812821](https://apis.roblox.com/game-passes/v1/universes/10779812821/game-passes?passView=Full&pageSize=100)

**Zoo Builder Tycoon**
- Golden Nurse 399, Big Zoo 299, Depth & Height 299, Invisible Build 249, Fast Delivery 249, Golden Keeper 1 to 4 at 199 each, Extra Nurse 149, Panda Pack 99; Panda and Bamboo garden off sale (stored copy 2026-12-08) [Passes API 10455280395](https://apis.roblox.com/game-passes/v1/universes/10455280395/game-passes?passView=Full&pageSize=100)

**Build Your WaterPark**
- X4 Build Height 699, Rainbow Magic Carpet 249, X2 Build Height 199, Teleport Tool 199, Disco Ball Tool 199, Flying Car 149, Material Tool 149 [Passes API 10778517716](https://apis.roblox.com/game-passes/v1/universes/10778517716/game-passes?passView=Full&pageSize=100)

**Musket Defender**
- 2x Money 399, Faster Restock 249, 2x Wave Speed 99, Big Piles (off sale). Store with OFFERS / MONEY / PASSES tabs, gold packs (50 / 300 / 1,000) and a crate; commenters praise it as not P2W [Vault: Musket Defender.md]

**Jazz Band Simulator**
- Throwables 119, Improvised Solos 89, VIP 79; many cosmetic stage passes off sale [Vault: Jazz Band Simulator.md]

#### Top seller per family (best evidence available)
| Family | Likely top seller | Evidence level |
|---|---|---|
| Steal / defend | Server luck (2,999 R$ for 15 min at 8x), Lucky Blocks, pay-to-steal | Prices cited; "top" is inferred from pricing and the tiny pass list |
| Throw / snipe | Luck consumables (Lucky Snipes) plus luck passes (Mega Lucky X20 499) | Inferred; Snipe earns TE top 10 with two 149 passes |
| Grow / restock | Restock (79 R$) and Robux seeds | Prices cited; ranking inferred |
| Build + test | Bundles (OP Pack 499, EVERY GAMEPASS 449) and 2x time passes (2x Compute) | Inferred |
| Job sim | Big vehicle / team unlocks (Helicopter 1,799, SWAT 999) | Inferred from TE #47 with 4 passes |
| Lobby run | Premium currency packs (99 Nights diamonds up to 2,500 R$) and weapon / VIP passes | Inferred |
| Roll / gacha | Paid summons and luck (Super Lucky 2,499, 2x Drops 399, Paid x10) | Inferred |
| Fill / tycoon | VIP, 2x cash, power tools (Water Minigun) | Inferred; none of these are in TE top 93 |

### Inferences
- Inferred: The new-wave earners (Snipe, Steal An Egg, Steal a Brainrot) all keep the pass list short and cheap, so the store looks friendly, and push heavy spending into repeatable products with no ceiling (luck timers, blocks, strength packs).
- Inferred: Where a game has no luck roll (job sims, lobby runs), the high prices sit on permanent unlocks of a whole role or vehicle instead, which caps spend per player but works at a few big tickets.
- Inferred: Bundle passes ("EVERY GAMEPASS 449", "OP Pack 499", "Mega Pack 499") are standard as the top rung in build-and-test games.

### Gaps
- No public price list for most dev products (Roblox does not expose them like passes). Steal An Egg, Snipe For Animals, Link Start, Throw Food For Animals dev product prices not found.
- Roll A Tiny Army and The Last Train: not found in the vault, the 12-16 chart snapshot, or searches; not covered. Survive the Liminal Train is used as the nearest "train" game but may not be the intended one.
- Grow a Garden Robux seed prices found are from Sept 2025 and may be stale.
- Premium payouts: no source gave a premium-payout figure for any of these games.
- No actual revenue numbers; Top Earning ranks are the only money signal.

## Q2. Consumable dev products vs one-time passes: which carries revenue in each family?

### Takeaway
In every family that ranks high on Top Earning, consumables carry revenue: the strongest evidence is games ranking in the top 10 to 35 with only 2 to 3 passes. Passes carry revenue only in families with no gacha or timer to sell into (job sims, sandbox builders), and those rank lower.

### Cited Findings
- Snipe For Animals is TE-PC #9 (Snapshot 12-16-2) and RoTerminal #5 [RoTerminal](https://roterminal.co/charts/top-earning.md) with only 2 priced passes at 149 each [Vault: Snipe For Animals.md]
- Steal An Egg is RoTerminal #4 [RoTerminal](https://roterminal.co/charts/top-earning.md) with 2 passes at 299 and 467 [Vault: Steal An Egg.md]
- Grow a Garden has zero passes on sale [Passes API 7436755782](https://apis.roblox.com/game-passes/v1/universes/7436755782/game-passes?passView=Full&pageSize=100) and sells Robux restocks [Beebom](https://beebom.com/grow-a-garden-seed-shop-guide)
- Steal a Brainrot's 3 passes vs its consumable shop: server luck 249 / 499 / 2,999 per 15 min, stackable [u7buy](https://www.u7buy.com/blog/steal-a-brainrot-luck-guide/); Lucky Blocks 175 / 599 / 2,399 [allthings.how](https://allthings.how/steal-a-brainrot-lucky-blocks-explained-costs-odds-and-best-drops)
- 99 Nights: 1 pass on sale (199) vs diamond packs up to 2,500 R$ that buy classes [Passes API 7326934954](https://apis.roblox.com/game-passes/v1/universes/7326934954/game-passes?passView=Full&pageSize=100); [Sportskeeda](https://www.sportskeeda.com/roblox-news/how-get-diamonds-99-nights-forest)
- Chop a Tree mixes both: 9 passes (6 mounts) plus strength packs (1,700 R$), instant grow, hatch skip and pay-to-steal dev products [Vault: Chop a Tree and Grow an Egg.md]
- Link Start TE #13 at under 10k CCU with two 99 R$ passes, so money presumably from rerolls / lives (unverified) [Vault: Link Start.md]
- Pass-led: Patrol Sim TE #47 with 4 big passes and no dev products seen [Vault: Patrol Sim.md]; Bike Engine's 23 priced passes and Clean a Pool's 13 priced passes did not put either in TE top 93 (Snapshot 12-16-2; [Vault: Bike Engine.md], [Vault: Clean a Pool.md])

| Family | Revenue carrier | Typical passes | Pass price range | Consumables seen |
|---|---|---|---|---|
| Steal / defend | Consumables | 2 to 3 (Chop a Tree 9) | 299 to 467 (Admin 7,999 outlier) | Server luck, lucky blocks, single units, pay-to-steal, strength packs, hatch skip |
| Throw / snipe | Consumables (inferred) | 2 parent; 5 to 12 in clones | 99 to 499 (clones up to 999) | Lucky shots |
| Grow / restock | Consumables | 0 | n/a | Restock 79, Robux seeds 99 to 939 |
| Build + test | Mixed, leaning passes | 6 (Bike Engine 23) | 5 to 699 | Parts for Robux (turbo 80), cash, crates |
| Job sim | Passes | 4 to 6 | 99 to 1,799 | None seen |
| Lobby run | Currency packs + passes | 1 to 14 | 29 to 1,399 | Diamonds 99 to 2,500; crates |
| Roll / gacha | Consumables (summons) + luck passes | 2 to 11 | 49 to 2,499 | Paid summons, rerolls |
| Fill / tycoon | Passes | 3 to 13 | 9 to 699 | Gold packs, crates (Musket) |

### Inferences
- Inferred: For a solo dev aiming at 500 to 1k CCU, the copyable ladder is: 2x Cash around 99 to 149, VIP 199 to 399, one speed / auto pass 149 to 199, one bundle 449 to 499, plus at least one repeatable consumable tied to the core roll or timer (luck boost, skip, restock).
- Inferred: Very low first-purchase items (9 to 39 R$ starter packs in Clean a Pool, Bike Engine, Liminal Train) widen the payer base but have not, on their own, lifted those games into Top Earning.

### Gaps
- Without dev product sales data, the consumable vs pass split is inferred from pass counts, prices and ranks, not measured.

## Q3. Where does the game ask for money (the moment of need)?

### Takeaway
The proven placements are on the exact screen where the player waits, fails or is about to lose something: the summon banner (skip animation), the full bag (auto sell), the hatch timer (skip / instant grow), the empty shop (restock), the zone wall (strength pack), and the steal (pay to steal or protect). Server luck adds a social pull because everyone in the server benefits.

### Cited Findings
- Anime Pixel Legends: "SKIP ANIMATION: GET THE PASS" button sits on the summon banner; "Paid x10" summon placed next to gem summons; speed and AUTO toggles on the battle HUD [Vault: Anime Pixel Legends.md]
- Dig the Desert: Auto Sell pitched when the bag fills ("I know it's 200 Robux, but we need this") [Vault: Dig the Desert.md]
- Chop a Tree: egg-grow and strength purchases come up when the player is waiting on the egg or underpowered for the next zone; Robux to steal another's egg; 10-hour steal protection [Vault: Chop a Tree and Grow an Egg.md]
- Grow a Garden: Restock 79 R$ button on the seed shop, where rare seeds appear at tiny odds (Beanstalk 0.05%) [Beebom](https://beebom.com/grow-a-garden-seed-shop-guide); [Sportskeeda](https://www.sportskeeda.com/roblox-news/beanstalk-grow-garden-seed-price-rarity-harvest-value)
- Steal a Brainrot: Robux shop reachable from the HUD and a physical "Robux Shop" stall across the conveyor where brainrots spawn [allthings.how](https://allthings.how/every-steal-a-brainrot-shop-item-with-its-price-and-rebirth-requirement/); server luck boosts the whole server for 15 minutes [u7buy](https://www.u7buy.com/blog/steal-a-brainrot-luck-guide/)
- Snipe For Animals: Lucky Snipes auto-apply to the next shot (bought right before the roll) [Vault: Snipe For Animals.md]
- Advanced Engine Simulator: parts for Robux shown next to the cash price in the parts shop; a "bargain" offer right after joining [Vault: Advanced Engine Simulator.md]
- Flood a House: Water Minigun offered as an in-world buyable while playing; 2x cash offered mid-run [Vault: Flood a House.md]
- Clean a Pool: a physical "Robux table" in the world [Vault: Clean a Pool.md]
- Road to Area 51: UFO CRATE, General Store and Outfitters in the lobby around the truck lot (between runs) [Vault: Road to Area 51.md]
- Patrol Sim: liveries equip only in (free) private servers [Vault: Patrol Sim.md]
- Build an AI: free crates and a respec for liking and group join; passes survive data reset [Of Zen and Computing](https://www.ofzenandcomputing.com/roblox-build-an-ai-beginners-guide/)
- Gifting: Chop a Tree supports gifting shop items to friends [Vault: Chop a Tree and Grow an Egg.md]; players request gifts in Throw An Egg Into Space comments [Vault: Throw An Egg Into Space.md]
- Limited-time: Snipe has Christmas Pass Premium / Plus pending [Vault: Snipe For Animals.md]; Liminal Train sells Winter Pack 399 and Moonlight Pass 299 [Vault: Survive the Liminal Train.md]; Anime Champions X Season 1 Premium Pass 399 [Vault: Anime Champions X.md]

### Inferences
- Inferred: Lobby-run games (Road to Area 51, 99 Nights) sell between runs, not mid-run; loop games with timers sell mid-loop. A solo dev should put a prompt on every timer and every capacity wall.
- Inferred: Server-wide consumables (server luck) turn one payer into a crowd benefit, which also keeps non-payers in that server; this is the most copyable "social" monetization in the list.

### Gaps
- Exact UI layouts and prompt timings were not visible for most games (Daniel's notes say he could not see layouts for several). VIP server prices were not found for any game except that Patrol Sim's are free.

## Q4. What do weaker copies in the same family do wrong on monetization?

### Takeaway
Weaker copies widen the pass wall (6 to 32 passes, up to 999 R$) instead of building a consumable tied to the core roll, lock core content behind passes (P2W backlash), or put money on cosmetics / private-server toys that nobody needs mid-loop. None of the wide-pass clones reached Top Earning.

### Cited Findings
- For Animals wave: parent kept 2 passes and held 141k CCU on 11-26; clones went to 6 to 12 passes (Friend and Secret: 12, up to 999 R$; Net a Fish: 32) [Vault: _Wave - For Animals clones.md]. Noun-swap clones then lost 80 to 99% of players within about three weeks (Throw a Seed 30.4k to 1.9k; Shoot Arrows 24.8k to 1.3k) [Vault: _Wave - For Animals clones.md]
- Lifeguard Sim (job-sim follower) priced cosmetics and private-server controls (Custom Lights 99, Custom clothes 249, Private server controls 499) and fell to #89 in Simulation, while Patrol Sim reached TE #47 [Passes API 10776249452](https://apis.roblox.com/game-passes/v1/universes/10776249452/game-passes?passView=Full&pageSize=100); [Vault: 2026-12-16 - Chart Report.md]; [Vault: Patrol Sim.md]
- 911 operator simulator has no passes at all at 20.8k CCU [Passes API 10774761250](https://apis.roblox.com/game-passes/v1/universes/10774761250/game-passes?passView=Full&pageSize=100) (money left on the table: inferred)
- Patrol Sim's paywalled teams drew "Half of the game features behind a paywall" comments [Vault: Patrol Sim.md]; Anime Champions X's 2,499 luck pass plus season pass drew "cashgrab" comments and anger that spending in the old game was abandoned ("I spent 14 K robux on AC and its just gone now") [Vault: Anime Champions X.md]
- Anime Pixel Legends: tradeable units plus huge code rewards made fresh accounts worth real money, causing alt / bot farms that inflate CCU [Vault: Anime Pixel Legends.md]
- Grimwilds and Link Start sell supporter / vanity passes only, yet still chart, which suggests their rerolls carry revenue (unverified) [Vault: Grimwilds.md]; [Vault: Link Start.md]
- Bike Engine's 26-pass wall (down to 5 R$) and Clean a Pool's 21 passes (down to 9 R$) are not in TE top 93 (Snapshot 12-16-2; [Vault: Bike Engine.md]; [Vault: Clean a Pool.md])

### Inferences
- Inferred: The fix for a copy is not more passes but one consumable with no cap that fires at the core moment (luck before a roll, skip on a timer, protect before a steal).
- Inferred: Avoid locking whole roles or game areas behind high prices unless the free game is already complete; it gets ranked money but costs likes.
- Inferred: Tradeable premium items plus big free code rewards invite alt farming; a solo dev should not combine them.

### Gaps
- No direct revenue data for the weak clones, so "monetization mistake" vs "game died for loop reasons" cannot be separated cleanly. The For Animals clones mostly died because they were noun swaps (Daniel's wave note), so pass width is a contributing factor at most (inferred).
