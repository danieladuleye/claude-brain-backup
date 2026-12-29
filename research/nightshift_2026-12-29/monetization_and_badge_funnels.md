# 15-Game Monetization & Badge Funnel Autopsy (2026-12-29)

**Method:** Pulled public universe metadata, full GamePass ladders (Robux prices), and full Badge win-rate funnels (`fetch_roblox_intel.py`) across 15 strategic games: 8 active ragdoll/boxing/brawler winners, 4 Tier-1 earning/breakout benchmarks (including Daniel's direct competitor `Run a Country`), and 2 dead 93% to 95%-liked boxing games.
**Raw dump:** `data/intel_15games_parsed.txt`.
**Important API caveat:** Roblox's public GamePass endpoint does NOT expose Developer Products (consumable cash packs, style rolls, fight passes, limited bundles). For `Ragdoll MMA Club` and `fight in a town`, DevProducts were verified directly from 1-fps video frames (see `combat_ragdoll_1fps_teardowns.md`).

## 1. Master 15-Game Comparison Table

| Game | PlaceId | Age | MaxP | CCU | Visits | Like % | Passes | Min / Med / Max R$ | Badges | Role in Study |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| Hyper Realistic Ragdoll | [101277003916102](https://www.roblox.com/games/101277003916102) | 61d | **1** | 100,378 | 345.0M | 91.5% | 35 | 39 / 274 / 1,999 | 1 | Ragdoll Sandbox King |
| Half Ragdoll | [123731982401408](https://www.roblox.com/games/123731982401408) | 16d | 8 | 42,714 | 23.7M | 76.0% | 8 | 49 / 89 / 4,500 | 4 | #1 Console Action Breakout |
| Ragdoll Prison | [92528719214375](https://www.roblox.com/games/92528719214375) | 27d | **1** | 21,819 | 44.1M | 63.7% | 25 | 29 / 91 / 1,399 | 10 | MDickie Hard Time Blueprint |
| Surf Giant Wave | [103768140718781](https://www.roblox.com/games/103768140718781) | 9d | 12 | 18,487 | 7.8M | 97.3% | 7 | 19 / 599 / 7,499 | 0 | 9-Day High-Like Breakout |
| Half Punch | [73547227876007](https://www.roblox.com/games/73547227876007) | 64d | 7 | 16,666 | 186.2M | 91.9% | 7 | 79 / 209 / 4,999 | 0 | #12 Console / #30 Mob Earning |
| Fight 100 Ragdolls | [100004149878976](https://www.roblox.com/games/100004149878976) | 16d | 25 (4p run) | 13,494 | 10.4M | 79.2% | 21 | 5 / 199 / 1,499 | 0 | Diner Brawl / Weapon Toybox |
| fight in a town | [8839087061](https://www.roblox.com/games/8839087061) | 1,777d | - | 9,838 | 33.1M | 93.3% | 6 (+DevP) | 120 / 649 / 799 | 8 | #28 Con / #37 Global Earning |
| Ragdoll MMA Club | [130651619661025](https://www.roblox.com/games/130651619661025) | 41d | 16 | 9,825 | 41.3M | 80.1% | 2 (+DevP) | 149 / 164 / 179 | 0 | Clean Ring Lobby / Fight Pass |
| Be a Boxing Legend | [100300201120418](https://www.roblox.com/games/100300201120418) | 72d | 8 | 9,170 | 6.5M | 95.0% | 16 | 29 / 124 / 2,499 | 15 | Live Boxing Winner |
| Run a Country | [75607901520618](https://www.roblox.com/games/75607901520618) | 11d | **3** | 8,201 | 0.89M | 85.8% | 13 | 19 / 57 / 299 | 0 | Direct `rule-a-country` Rival |
| Five Nights TD Legacy | [105214520989640](https://www.roblox.com/games/105214520989640) | 15d | 12 | 6,975 | 8.9M | 94.5% | 1 (+DevP) | 599 | 6 | 15-Day #57 US Earning |
| Ragdoll Wars! | [123701727018513](https://www.roblox.com/games/123701727018513) | 73d | **1** | 6,923 | 40.4M | 91.4% | 22 | 49 / 99 / 339 | 0 | #76 US Mobile Earning (Solo!) |
| Drill City: Chicago | [74600544691853](https://www.roblox.com/games/74600544691853) | 72d | 30 | 5,146 | 13.3M | 98.4% | 26 (11 live) | 249 / 349 / 999 | 0 | #7 Console / #31 US Earning |
| Boxing Battles | [77336225852238](https://www.roblox.com/games/77336225852238) | 474d | 20 | **52** | 36.0M | **95.5%** | 3 | 5 / 79 / 299 | 5 | 95%-Liked Dead Corpse |
| BONK! Ragdoll Boxing | [80473152446189](https://www.roblox.com/games/80473152446189) | 73d | 9 | **41** | 15.1M | **93.3%** | 2 (1 live) | 199 | 8 | 93%-Liked Dead Corpse |

## 2. The 93% to 95%-Liked Boxing Corpse Autopsy

Three boxing games launched in the exact same window or lane (`BONK! Ragdoll Boxing` Oct 17, `Be a Boxing Legend` Oct 18, `Boxing Battles` earlier). All three earned **93.3% to 95.5% likes**. Today `Be a Boxing Legend` sits at **9,170 CCU** while `BONK!` sits at **41 CCU** and `Boxing Battles` sits at **52 CCU**.

The badge funnels and pass ladders prove WHY:

### Corpse 1: `BONK! Ragdoll Boxing` ([80473152446189](https://www.roblox.com/games/80473152446189)) | 15.1M visits, 93.3% likes -> 41 CCU
- **Fatal Flaw 1 (Empty-server PvP funnel collapse):** Every single badge is Ranked PvP (`Wrap` to `Diamond`). Look at the win rate of the VERY FIRST badge (`Rookie`, reached Wrap): **0.50%** daily win rate (`20,027` awarded total across `15,125,831` visits = **0.13% of visits**!). Its loop forced players to "step on a ring pad for a quick bout while others watch" (`MaxPlayers = 9`). No solo AI opponent ladder existed to anchor Session 1.
- **Fatal Flaw 2 (Dead earning ceiling):** Only **1 live GamePass** (`2x Coins` at `199 R$`). Zero weapons, zero gyms, zero cosmetics, zero low-entry buy.
- **Fatal Flaw 3 (Stopped updating):** Last updated `2026-12-01` (4 weeks frozen).

### Corpse 2: `Boxing Battles` ([77336225852238](https://www.roblox.com/games/77336225852238)) | 36.0M visits, 95.5% likes -> 52 CCU
- **Fatal Flaw 1 (Cliff after Rebirth 1):** Badge funnel shows strong Session 1 onboarding (`Welcome 100%` -> `First Fight 100%` -> `100 Strength 87.5%` -> `1,000 Strength 52.1%` -> `First Rebirth 22.0%`), and then **the game ends**. Zero clubs, zero belts, zero world growth, zero second-order action change.
- **Fatal Flaw 2 (Tiny 3-pass store):** `x2 Money (5 R$)`, `Golden Gloves (79 R$)`, `Golden Weights (299 R$)`. Capped out at `299 R$`.
- **Fatal Flaw 3 (Stopped updating):** Last updated `2026-11-09`.

### Live Winner: `Be a Boxing Legend` ([100300201120418](https://www.roblox.com/games/100300201120418)) | 6.5M visits, 95.0% likes -> 9,170 CCU
Created **1 day after `BONK!`** and updated TODAY (`2026-12-29`):
- **Solo-First Onboarding Funnel (Best in Dataset):**
  - `Welcome to Fight Club!` (finished first lessons): **100.00%** (`3,296,887` total | `425,987` yesterday)
  - `First K.O.!` (knocked out first AI boxer): **100.00%** (`3,297,113` total | `425,991` yesterday)
  - `First Belt!` (won Rookie belt): **100.00%** (`2,299,475` total | `294,706` yesterday)
  - `Pro Boxer` (won Fighter belt): **96.50%** (`1,562,906` total | `198,339` yesterday) -> **47.4% of all first-KO players beat Belt #2!**
  - `Superstar` (10,000 fans): **14.50%** (`244,188` total | `29,888` yesterday)
  - `Squad Up` (joined Roblox group): **11.30%** (`195,158` total | `23,235` yesterday)
  - `Knockout Artist` (100 KOs): **2.60%** (`36,185` total | `5,321` yesterday)
  - `Loyal Fighter` (7 daily gifts): **0.30%** (`3,183` total | `608` yesterday -> verifiable D7 stickiness)
- **Why it beats both corpses:**
  1. **Solo AI champion ladder FIRST, optional 1v1 rings + Boxing Clubs SECOND** (`MaxPlayers = 8`). Never dies in an empty server.
  2. **16-Pass Ladder from `29 R$` to `2,499 R$`:** Multiplier steps (`2x` 29 -> `4x` 49 -> `8x` 89 -> `16x` 149 -> `32x` 249), Speed steps (`1.3x` 49 -> `1.6x` 99 -> `2x` 199), AND **8 visual progression gyms** (`Neon Night Gym 49 R$`, `Lava Pit 99`, `Ice Cave 99`, `Space Station 199`, `Gold Palace 399`, `Dragon Temple 799`, `Black Hole 999`, `Main Event Gym 2,499 R$`).

## 3. `Ragdoll Prison` Badge Funnel: Proof That Solo-First MDickie Chaos Retains Hard

Look at `Ragdoll Prison` ([92528719214375](https://www.roblox.com/games/92528719214375), 27d old, `21,819` CCU, `44.1M` visits, **`MaxPlayers = 1` Solo Story first, optional Online button**):
- `First Knockout`: **89.00%** (`11.17M` total | `535K` yesterday) -> Almost 9 in 10 daily players win a brawl right away.
- `Survived Day One`: **78.10%** (`9.43M` total | `470K` yesterday) -> Massive early session retention.
- `Made a Friend` (NPC inmate): **65.10%** (`12.21M` total | `392K` yesterday) -> NPC social loops genuinely pull players in!
- `Free at Last` (served full sentence): **33.70%** (`3.84M` total | `203K` yesterday) -> Over 1 in 3 daily players play an entire multi-day prison arc!
- `Escaped` (broke out to city): **12.10%** (`1.61M` total | `73K` yesterday) + `Paroled`: **11.00%** (`1.41M` total | `66K` yesterday) -> Multiple distinct win paths change what you do!
- `Homeowner` (bought city house): **3.10%** (`452K` total | `18.5K` yesterday) -> Deep late-game progression.

**Notice the Solo-First Shockwave:** Both `Hyper Realistic Ragdoll` (**100,378 CCU**), `Ragdoll Prison` (**21,819 CCU**), and `Ragdoll Wars!` (**6,923 CCU, #76 US Mobile Top Earning**) use **`MaxPlayers = 1`**! Solo-first guarantees zero mobile lag, zero lobby griefing in minute 1, and full physics stability, while optional Online mode handles friends later.

## 4. Two Winning Combat Monetization Architectures (Both Validated)

Every high-earning combat game in the dataset uses one of two clear monetization shapes (never the weak 2-pass `2x Coins` shape that killed `BONK!`):

### Model A: The Backpack / Toybox Weapon Ladder (21 to 35 Passes, `5 R$` to `1,999 R$`)
Players buy physical toys, weapons, and role powers that drop straight into their hotbar/backpack and visibly change how ragdolls react:
- **`Fight 100 Ragdolls` (21 passes, `5–1,499 R$`):** `Nunchucks (5)`, `Brass Knuckles (10)`, `Banana Launcher (19)`, `Revolver (29)`, `Freeze Ray (45)`, `Sledgehammer (99)`, `Shotgun (149)`, `Chainsaw (199)`, `Minigun (299)`, `Flamethrower (399)`, `Rocket Launcher (549)`, `Thunder Hammer (799)`, `Gravity Gun (1,099)`, `Plasma Katana (1,499)`.
- **`Ragdoll Prison` (25 passes, `29–1,399 R$`):** `Shiv (29)`, `Soap Bar Grenade (34)`, `Lunch Tray Launcher (41)`, `Slow-mo (45)`, `Riot Shield (45)`, `Taser (52)`, `Super Strength (57)`, `One Punch (80)`, `Wrecking Chain (103)`, `Tunnel Gun (114)`, `VIP Cell (249)`, `Guard Pass (399)`, `Creator Mode (499)`, `Kingpin (999)`, `Arsenal (1,399)`.
- **`Hyper Realistic Ragdoll` (35 passes, `39–1,999 R$`):** Packs by category (`Demolition 39`, `All Throwables 69`, `All Melee 99`, `All Powers 149`, `All Guns 179`) up to `Everything Pass (699)` and `Ultimate Pass (1,999)`.

**Takeaway for Daniel's Boxing Backpack / Weapons Idea:** Replacing rigid combo inputs with a clean **5-slot Backpack** holding gloves + physical weapons/gags directly matches the highest-converting pass ladder in modern Roblox ragdoll brawlers (`5 R$` to `1,499 R$`).

### Model B: Compact Passes + High-Ceiling DevProducts / Style Rolls / Whale Anchor
- **`fight in a town` (#28 Console / #37 Global Earning, 93.3% likes):** Only 6 passes (`Flips 120 R$`, `Extra Bunker Cash 599`, `VIP 699`, `Private Server Plus 799`). Look at its badge funnel: **`49.70%` of players landed a flip** (`3.21M` total), `40.40%` got a KO, `34.70%` hit `Suplex City`. Its real engine is **Fighting Style Rolls** (`40–1,840 R$` DevProducts) where Legendaries only add **+2% to +4% stats** (`103%` vs `100%`) so likes stay at `93.3%` while players whale for movesets and swagger!
- **`Half Punch` (#12 Console / #30 US Mobile Earning, 91.9% likes):** Only 7 passes, including expression (`Kill/KO Custom Sound 89`, `Mix & Match Gloves 199`, `Auras 220`) AND a massive whale anchor (`PERMANENT Monster 4,999 R$`). Similarly, `Half Ragdoll` has `Custom Avatar (4,500 R$)` and `Surf Giant Wave` has `Pursuit (7,499 R$)`.
- **`Drill City: Chicago` (#7 Console / #31 US Earning, 98.4% likes):** Zero cheap passes. Its 11 live passes sit strictly at `249 R$` to `999 R$` (inventory/garage capacity + `Roleplay Access 499 R$` + `Permanent Looting 999 R$`), plus a Roblox Whitelist Subscription.
- **`Five Nights TD Legacy` (15d old -> #57 US Earning, 94.5% likes):** Only 1 GamePass (`VIP 599 R$`). Revenue comes from repeatable DevProduct summons/passes + a strict liveops cadence ("weekly updates at 3 PM EST!") + event badges (`Played Christmas Event 5.4%`, `Completed Christmas Event 1.0%`).

## 5. Five Hard Numbers Worth Remembering
1. **Whale anchor passes (`1,399` to `7,499 R$`) are now standard across new hits:** `Ragdoll Prison` (`1,399`), `Fight 100 Ragdolls` (`1,499`), `Hyper Realistic Ragdoll` (`1,999`), `Be a Boxing Legend` (`2,499`), `Half Ragdoll` (`4,500`), `Half Punch` (`4,999`), `Surf Giant Wave` (`7,499`). Capping a store at `199–299 R$` leaves huge money on the table.
2. **Impulse entry passes (`5` to `29 R$`) crack the first purchase:** `Fight 100 Ragdolls` (`5 R$` Nunchucks, `10 R$` Brass Knuckles), `Run a Country` (`19 R$` Starter Pack), `Surf Giant Wave` (`19 R$`), `Be a Boxing Legend` (`29 R$`), `Ragdoll Prison` (`29 R$` Shiv).
3. **Solo-first onboarding wins Session 1:** `Be a Boxing Legend` hits `100%` First KO and `96.5%` Pro Boxer (Belt 2); `Ragdoll Prison` hits `89%` First KO and `78.1%` Day 1. `BONK!` required waiting on PvP ring pads and hit `0.50%` on Badge #1.
4. **Like % measures first-visit feel, NOT retention or revenue:** `BONK!` (`93.3%`) and `Boxing Battles` (`95.5%`) died at ~45 CCU; `Ragdoll Prison` (`63.7%`) holds `21.8K` CCU and `33.7%` full-sentence completion.
5. **Cosmetic/animation power preserves 92%+ likes while still printing Top-40 revenue:** `fight in a town` (`+2–4%` stat cap on Legendary styles, `93.3%` likes, `#28` Console / `#37` Global Earning) and `Half Punch` (`Mix & Match Gloves`, `Custom KO Sound`, `91.9%` likes, `#12` Console Earning).
