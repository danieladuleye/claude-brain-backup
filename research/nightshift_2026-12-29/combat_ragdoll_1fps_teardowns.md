# 1-FPS Frame-by-Frame Gameplay Teardowns (6 Priority Games, 2026-12-29)

**Method:** Extracted real gameplay at 1 frame per second into timestamped 3x3 contact sheets (`extract_frames.py`), then visually inspected every sheet alongside public Roblox API telemetry (`fetch_roblox_intel.py`). Every UI element, price, and HUD detail below was directly observed on frames (not guessed from descriptions).

---

## 1. `Run a Country` ([75607901520618](https://www.roblox.com/games/75607901520618)) | 11d, 8,201 CCU, 85.8% likes, Console U&C #17
- **Why studied:** Launched 2026-12-18 (one day before Daniel's `Start Your Own Country!` was approved). Direct competitor to `rule-a-country`.
- **Sources:** Public API intel (`intel_15games_parsed.txt`), `media/run_a_country_thumb01.png`, `thumb02.png`, YouTube gameplay [oQcZ6CklPu4](https://www.youtube.com/watch?v=oQcZ6CklPu4) (`media/run_a_country_sheet01.jpg`, `sheet03.jpg`).
- **Fantasy & Packaging:** "You just became President. Run a country from your Oval Office desk." Zero text on thumbnails: angry Bacon Hair president signing a giant golden scroll with a gold fountain pen (thumb 1), and walking down Air Force One's red carpet flanked by 6 sunglasses Secret Service agents (thumb 2).
- **First 45 Seconds (Observed at 1 FPS):**
  - `00m15s to 00m20s`: Quick inauguration cutscene WITH a bottom-right `[>> SKIP]` button. Player's avatar walks up a grand red carpet between Secret Service guards while cheering citizens hold `"WE LOVE YOU!"` signs.
  - `00m21s to 00m23s`: Camera pans into an open-air Oval Office overlooking the player's entire island town. A framed portrait of the player's own avatar hangs on the wall. The circular rug reads `PRESIDENT · [COUNTRY NAME]` around their flag.
  - `00m33s to 00m36s`: Player sits at the desk. A Farmer walks up asking to fund a farm. Approving spends `-$120`, pops a celebratory `SMART!` badge, and **smoothly pans the camera over the live island** to show `Farm | Construction started! Ready in 8 seconds` building physically in 3D.
  - `00m37s to 00m41s`: Next visitor (`tuff · Student`) steps up: `"Can we have NO HOMEWORK for a whole week? Pleeeease?"` Bottom bar has ONLY three buttons: green **`YES`**, red **`NO`**, and an orange rocket **`LAUNCH!`** button right above `NO` to physically yeet annoying visitors out of the office.
- **Core Loop Table:**

| Step | What Changes | How It Feeds the Dream |
|---|---|---|
| Approve / Reject / Launch visitor at desk | Cash, Happiness %, Population, GDP | Instant presidential power with zero walking chore |
| Camera swoops to island construction | New physical building (Farm, Hospital, Stadium, Space Program) spawns in 8s | Immediate visible growth of your own nation |
| Laws, Speeches, Wars & Riots | City reacts; angry citizens riot and kick you out | Real stakes and fail-state drama |

- **HUD Cleanliness:** Top bar has ONLY 4 compact pills (`$1,650 GDP`, `$380 Cash`, `100 Citizens`, `60% Happiness`). Right rail has ONLY `SHOP` + 1 event timer. Zero text clutter.
- **Monetization (13 GamePasses, `19 R$` to `299 R$`):** `Starter Pack (19)`, `2nd Country (25)`, `Name Your Country (29)`, `Pro Starter Pack (39)`, `3rd Country (39)`, `Fast Builders (45)`, `Giant Statue of You (69)`, `Golden House & Army (69)`, `Double Taxes (69)`, `Air Force One (99)`, `Nuclear Silo (99)`, `All Passes (299)`.
- **Weak Spots (Inference):** Store caps at `299 R$` (low whale ceiling compared to `999–2,499 R$` benchmarks). Desk decision loop could get repetitive if late-game wars and laws do not change what you do physically.

---

## 2. `Be a Boxing Legend` ([100300201120418](https://www.roblox.com/games/100300201120418)) | 72d, 9,170 CCU, 95.0% likes
- **Why studied:** The single clearest live boxing winner in Daniel's exact genre (`95.0%` likes, `100%` first-KO badge rate, `96.5%` second-belt rate).
- **Sources:** Public API intel, `media/be_a_boxing_legend_thumb01.png`, YouTube guide [oXtpxgL3iUs](https://www.youtube.com/watch?v=oXtpxgL3iUs) (`media/be_a_boxing_legend_sheet01.jpg`, `sheet03.jpg`).
- **Fantasy & Packaging:** "Start as a nobody in a brick gym, win 6 belts, become a famous boxing legend." Thumb 1: forced-perspective giant red boxing glove punched straight toward the camera in a flash-lit arena (zero text). Thumb 2: clean `1 VS 1` red vs. blue showdown.
- **First 30 Seconds (Observed at 1 FPS):**
  - `00m04s to 00m09s`: Everything lives inside **ONE compact brick gym** (`MaxPlayers = 8`). Center: red-and-black boxing ring. Wall 1: `PUNCHING BAG` with an unmistakable glowing 3D sign (`SAND BAG | EACH PUNCH +7.4 -> +17 | BUY NEW BAG $250 | 5 R$`) and `TREADMILL` right beside it.
  - `00m07s to 00m09s`: Right beside the bag hangs a live **`GYM STYLES`** wall display cycling `NEON NIGHT` and `ICE CAVE` with a `CHANGE STYLE` button right in the 3D world. That is how it sells its 8 Gym passes (`49 R$` to `2,499 R$`) without burying them in a menu.
  - `00m07s to 00m28s`: Above the gym hangs a live **`LOCAL NEWS`** TV screen dynamically putting the player's avatar and name on TV (`"MERLLEEEEE · NEW KID · 18 FANS · WHO IS THIS NEW KID?"`, fake fan reactions `"@TinyGloves29: THAT K.O. WAS CRAZY!"`, and pre-fight polls `"NEXT FIGHT: BRUISER BO · FANS VOTE: WHO WINS?"`).
  - `00m11s to 00m30s`: Back wall holds the `RANKED` promoter desk, a 6-slot `MY BELTS` trophy case, and `MOST KOS` leaderboard. Top-center HUD has ONLY 3 buttons: `Gym`, `NEXT FIGHT: BRUISER BO`, `Shop`. Bottom-center shows a clean `ROOKIE` belt progress bar (`0/4`).
- **Core Loop Table:**

| Step | What Changes | How It Feeds the Dream |
|---|---|---|
| Hit bag / run treadmill (1 room) | Strength rises (`+7.4` -> `+17` per punch) | Fast, zero-confusion start |
| Click top-center `NEXT FIGHT` | Fight solo AI champ for 6 belts | Solo-proof progression (100% First KO, 96.5% Belt 2) |
| Win fights -> Fans & Local News | Fans pay passive `$8/min`; TV news hypes your name | Makes you FEEL famous in the world |
| Optional 1v1 rings, Clubs, Gym Styles | Visual gym transform + seasonal Silverback pet | Social flex + high-ticket earning (`49–2,499 R$`) |

- **Monetization (16 GamePasses, `29 R$` to `2,499 R$`):** Cash multipliers (`2x 29`, `4x 49`, `8x 89`, `16x 149`, `32x 249`), Speed (`1.3x 49`, `1.6x 99`, `2x 199`), and **8 Gym Skins** (`Neon Night 49` up to `Main Event Gym 2,499 R$`).
- **Weak Spots:** Classic simulator stat loop (punch bag -> bigger number) is shallow mechanically; adding ragdoll physics or weapon/glove variety could beat it on pure fight feel.

---

## 3. `Ragdoll MMA Club` / "RAGDOLL FIGHT CLUB" ([130651619661025](https://www.roblox.com/games/130651619661025)) | 41d, 9,825 CCU, 80.1% likes
- **Why studied:** Held `9.8K` CCU over 41 days (`+13%` vs Dec 4, likes rose `77.8% -> 80.1%`) with only 2 public GamePasses because its real monetization lives in DevProducts.
- **Sources:** Public API intel, YouTube walkthrough [-FQr6f3rZBk](https://www.youtube.com/watch?v=-FQr6f3rZBk) (`media/ragdoll_mma_club_sheet01.jpg`, `sheet02.jpg`, `sheet04.jpg`).
- **First 55 Seconds (Observed at 1 FPS):**
  - `00m47s to 00m55s`: **Zero walking lobby.** You spawn directly into a dark spotlight UFC octagon with your fighter shadowboxing center-screen (and occasionally tripping/slumping with ragdoll physics comedy at `00m53s`). Left stack: giant red **`FIGHT >>`** button, then 2x2 grid (`RANKED`, `ONLINE`, `CAREER`, `Fighter`, `Leaderboard`, `MISSIONS`). Top-right: `$1,000 +`, `SHOP >>`, `FIGHT PASS TIER 0`.
  - `00m29s to 00m37s` (Shop Tour):
    - Two anime-inspired Legendary Fighter Bundles (`239 R$` each): `WILD GRIN` (Straw Hat + Inferno Aura) and `Golden Fury` (Super Gold + Spikes + Aura), each granting `+6 LEVELS MUSCLE` and `+2 LEVELS ALL MOVES`.
    - 100-tier **`FIGHT PASS` (`179 R$`)**: `"A REWARD EVERY 3 WINS | WINGS, SKINS & CHAMPION CRATES"`.
    - **`Starter Pack` (`107 R$`, One Per Player)**: `$5,000 CASH + 2 CHAMPION + 2 PRO CRATES + VIP Gloves`.
    - **Regional compliance (`00m35s–36s`):** Paid `CHAMPION CHEST` / `PRO CRATE` automatically display `NOT AVAILABLE IN YOUR REGION` where paid random lootboxes are restricted, while in-game cash `Gym Crate ($1,000)`, `DAILY CARDS (x20 FOOTWORK)`, and **`JOKERS` wildcards** (`300 Jokers 59 R$`, `1000 Jokers 167 R$`, `"1 JOKER = 1 CARD, ANY MOVE OR STAT"`) remain buyable everywhere.
    - **Value framing on cash packs (`00m37s`):** `$5,000` labeled `"= 21 FIGHT WINS"`, `$15,000` `"= 63 FIGHT WINS"`. Instant price comprehension.
  - `00m48s to 00m50s`: **`FREE GIFTS`** modal shows ONLY 3 clean vertical cards (`EVERY 5 MIN -> $100`, `EVERY 15 MIN`, `EVERY 45 MIN -> Crate`), with coins physically flying into the top-right cash counter.
- **Core Loop Table:**

| Step | What Changes | How It Feeds the Dream |
|---|---|---|
| Hit giant `FIGHT >>` from live octagon | Immediate 1v1 ragdoll bout (Career / Ranked / Online) | Under 5 seconds to first punch |
| Earn wins & cash -> Open Gym Crates / Daily Cards | Upgrade specific moves and muscle stats | Clear fighter build growth |
| Every 3 wins -> Fight Pass tier | Unlocks wings, skins, champion crates | Constant short-term chase goal |

- **Weak Spots:** Only 2 public GamePasses (`2x Cash 149 R$`, `VIP 179 R$`) means public API scanners miss 90% of its store. Heavy stat-level bonuses in paid bundles (`+6 muscle`) likely explain why likes sit at `80.1%` vs `fight in a town`'s `93.3%`.

---

## 4. `fight in a town` ([8839087061](https://www.roblox.com/games/8839087061)) | 9,838 CCU, 93.3% likes, #28 Console / #37 Global Earning
- **Why studied:** Proves how a sub-10K CCU street brawler hits Top-30/40 Top Earning while keeping `93.3%` likes and ultra-clean dark-glass UI.
- **Sources:** Public API intel, YouTube guide [VYilGg0YnN4](https://www.youtube.com/watch?v=VYilGg0YnN4) (`media/fight_in_a_town_sheet01.jpg`, `sheet02.jpg`, `sheet04.jpg`).
- **First 55 Seconds (Observed at 1 FPS):**
  - `00m29s to 00m35s`: Ultra-minimal dark-glass left rail (`SHOP`, `REWARDS`, `INVENTORY`, `GANGS`, `SETTINGS`, `KEYBINDS`, `HOW TO PLAY` with a collapsible `<` arrow). Bottom-center micro bar shows only stance and speed (`WALKING · 8 studs/s`). Zero visual noise.
  - `00m29s to 00m35s` (Shop): Top row sells `FLIPS` GamePass (`96 R$` discounted from `499 R$`, live API now `120 R$`, `"Wanna do backflips and stuff?"`) and `2X CASH` 30-min boost (`80 R$`). Below sit **Fighting Style Rolls** (`1 Roll 40 R$`, `6 Rolls 160 R$`, `13 Rolls 280 R$`, `35 Rolls 640 R$`) and **Lucky Rolls** (`1 = 120 R$`, `6 = 480 R$`, `13 = 800 R$`, `35 = 1,840 R$`), plus `GIFT A PLAYER` tab and transparent `VIEW ODDS` disclosure.
  - `00m36s to 00m55s` (Inventory -> Styles): Displays live 3D stance previews and exact 4-stat tooltips on hover:
    - `Trashy Fighter` (Common): `100% / 100% / 100% / 100%`
    - `Skilled Fighter` (Uncommon, 87.3%): `100% / 100% / 100% / 100%`
    - `Peek A Boo` (Rare, 10.5%): `101% / 102% / 100% / 101%`
    - `Kung Fu` (Epic, 2.1%): `102% / 103% / 101% / 102%`
    - `Street Fighter` (Legendary, 0.1%): `103% / 104% / 102% / 103%`
- **The Key Discovery (Observed Fact):** Legendary fighting styles give only **+2% to +4% stats**, NOT pay-to-win stat bloat! Players whale up to `1,840 R$` per pack purely for **new animation movesets, swagger, and rarity flex**, which keeps the like ratio at **93.3%**!
- **Badge Funnel Proof:** `You played... (67.4%)` -> `Landed your first flip (49.7%!)` -> `Knocked someone out (40.4%)` -> `Suplex City (34.7%)` -> `Created a gang (1.0%)` -> `Found tha code (0.6%, secret bunker heist)`.
- **Weak Spots:** Open town map is heavier to build than a single room/arena; new players without a friend can get jumped early.

---

## 5. `Ragdoll Prison` ([92528719214375](https://www.roblox.com/games/92528719214375)) | 27d, 21,819 CCU, `MaxPlayers = 1` Solo-First
- **Why studied:** Literal MDickie *Hard Time* energy translated cleanly onto modern Roblox, holding `21.8K` CCU and `33.7%` full-sentence completion.
- **Sources:** Public API intel, YouTube playthrough [LAg_-8qCPGQ](https://www.youtube.com/watch?v=LAg_-8qCPGQ) (`967K` views, `media/ragdoll_prison_sheet01.jpg`, `sheet02.jpg`, `sheet03.jpg`).
- **First 60 Seconds (Observed at 1 FPS):**
  - `00m25s`: Opens immediately on an orange-header **`INMATE INTAKE CARD`**: `INMATE NO. A-1791`, `CONVICTED OF: Grand theft auto`, `SENTENCE: 4 days`, `FACILITY: Irongate State Penitentiary`, `"Survive your sentence... or break out."` -> **`BEGIN SENTENCE`**. Instant roleplay premise in 2 seconds.
  - `00m34s`: Tiny 3-option strictness prompt inside the cell (`Easy / Normal (Recommended) / Extreme`).
  - `00m35s to 00m42s`: Compact cellblock. Bottom-left has a tiny translucent control legend (`LMB Punch`, `Hold LMB Grab`, `F Guard`, `Z Ragdoll`, `E Interact`, `Q Drop/Give`, `R Threaten`). Bottom-center has a crisp **5-slot Backpack** (`Fists` in slot 1, pickable items in slots 2 to 5). Bottom-right shows an **anatomical body-part silhouette** (head/arms/torso/legs + BPM heart rate + `Blood / Stamina / Hydration / Energy`).
  - `00m36s to 00m52s`: Neighbor NPC (`Phil`) calls out through the bars (`"Psst. New guy. Got a sec?"`). Player punches the cell bars, **breaks his own wrist**, his avatar yells `"I broke my wrist!"`, the silhouette arm flashes orange, and a crisp top-center contextual tip appears: `TIP: BAD INJURY | Broken bones don't heal on their own. See the doctor in the infirmary (east wing)`. Creator loses his mind laughing (`967K` views).
- **Core Loop Table:**

| Step | What Changes | How It Feeds the Dream |
|---|---|---|
| Intake Card -> Spawn in cell (`MaxPlayers=1`) | Assigned crime, sentence days, NPC cellmate | Zero-lag solo MDickie roleplay from second 1 |
| Daily prison schedule (meals, yard, work, fights) | Injuries, NPC friendships/rivalries, contraband | Every day generates emergent comedy clips |
| Serve time / Parole / Escape over the wall | Enter Bayport city (jobs, cars, house, heists) | Huge Stage 2 world change (`33.7%` finish sentence!) |

- **Monetization (25 GamePasses, `29 R$` to `1,399 R$`):** Funny hotbar toys (`Shiv 29`, `Soap Bar Grenade 34`, `Lunch Tray Launcher 41`, `Taser 52`, `One Punch 80`, `Tunnel Gun 114`) + role passes (`Private Lawyer 249`, `VIP Cell 249`, `Guard Pass 399`, `Creator Mode 499`, `Kingpin 999`, `Arsenal 1,399`).
- **Weak Spots:** `63.7%` likes (up from `58.9%` on Dec 16). Physics edge cases, complex controls on mobile, or strict guard penalties likely drive dislikes (inference).

---

## 6. `Fight 100 Ragdolls` ([100004149878976](https://www.roblox.com/games/100004149878976)) | 16d, 13,494 CCU, 79.2% likes
- **Why studied:** Brand-new 16-day breakout proving compact venue prop-brawling ("pick up any chair/pan/backpack and smash ragdolls") + a 21-weapon GamePass ladder (`5–1,499 R$`).
- **Sources:** Public API intel, YouTube gameplay [F5bUm4wyQF4](https://www.youtube.com/watch?v=F5bUm4wyQF4) (`media/fight_100_ragdolls_sheet01.jpg`, `sheet03.jpg`).
- **First 60 Seconds (Observed at 1 FPS):**
  - `00m35s to 00m43s` (Lobby): Clean 1-to-4 player green floor pads (`THE DINER`, `THE SCHOOL | STARTING 13s | 3/4 JOINED`). Bottom-center has ONLY 3 buttons: `CLASSES`, green `PLAY`, `WEAPONS`.
  - **Best Conversion Widget Observed Tonight (`00m35s` AND `00m54s–01m01s`):** Top-right sits ONE compact dark progress card visible in BOTH lobby and active combat: **`REVOLVER | 102/175 KNOCKOUTS` + green `[GET NOW 29 R$]` button**. Players watch the next weapon unlock fill up live with every KO, with a frictionless one-tap instant unlock option right underneath.
  - `00m53s to 01m01s` (First-Person Brawl): Loading tip is 6 words (`TIP: Grab a dummy that's down and throw it`). Spawns in a compact school hall (`252/252 LEFT` top-center) with first-person fists, floating `+75 HEALTH` pickups, and hockey sticks / backpacks / wet-floor signs scattered on the floor. Bottom-center has a clean **2-slot hotbar** (`Fists` + grabbed prop). Mobile right thumb has ONLY 4 circular icons (`Punch`, `Grab`, `Special`, `Jump`).
- **Monetization (21 GamePasses, `5 R$` to `1,499 R$`):** Ultra-low impulse ladder (`Nunchucks 5`, `Brass Knuckles 10`, `Banana Launcher 19`, `Revolver 29`) scaling through power fantasy toys (`Chainsaw 199`, `Minigun 299`, `Flamethrower 399`, `Rocket Launcher 549`, `Gravity Gun 1,099`, `Plasma Katana 1,499`).
- **Weak Spots:** Only 79.2% likes (`20,100` favorites on `10.4M` visits = low `1.9` fav/1k visits). Wave-clearing 252 dummies in one room risks repetition once the novelty of throwing chairs wears off unless bosses/arenas meaningfully switch up the rules.
