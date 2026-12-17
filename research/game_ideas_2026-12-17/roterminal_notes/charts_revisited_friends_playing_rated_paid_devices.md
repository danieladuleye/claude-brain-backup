# roterminal.co charts: Top Revisited, Fun with Friends, Top Playing Now, Top Rated, Top Paid Access, plus device and country views (Dec 2026)

Scope notes for the report writer:
- All chart pages are the roterminal.co Markdown copies, scope "All Locations, All Devices". Each chart lists exactly 35 games, so no chart exceeded the 50-game cap.
- Chart snapshot times (from the page text and WebFetch retrieved_at): Top Revisited 9:50 AM ET Dec 15, 2026 ([source](https://roterminal.co/charts/top-revisited.md)); Fun with Friends 2:55 AM ET Dec 16, 2026 ([source](https://roterminal.co/charts/fun-with-friends.md)); Top Playing Now 2:56 AM ET Dec 17, 2026 ([source](https://roterminal.co/charts/top-playing-now.md)); Top Rated 1:40 AM ET Dec 12, 2026 ([source](https://roterminal.co/charts/top-rated.md)); Top Paid Access 12:30 PM ET Dec 12, 2026 ([source](https://roterminal.co/charts/top-paid-access.md)). Several of these were "stored copy" snapshots served by WebFetch's cache, so the chart columns are 1 to 5 days older than the game pages.
- Game pages (https://roterminal.co/g/{universeId}.md) were mostly read at about 2:58 to 3:08 AM ET on Dec 17, 2026. Where WebFetch served an older stored copy, the row says so (for example "stored Dec 12"). A few `.md` pages returned client_error; for those I read the HTML page at https://roterminal.co/g/{id} instead, which is noted.
- Everything in the tables is "measured" from the cited roterminal.co page unless a cell says "inferred". "-" means the page did not show that field.
- Core loop: no game page read here describes its gameplay except two (GloryBound and Basketball: Zero, quoted below). Every other game is "loop unverified". I did not infer loops from titles.
- Owner column: roterminal.co studio links come in three shapes: `/studio/p{id}-{name}`, `/studio/u/{id}-{name}` and `/studio/{groupId}-{name}`. The `u/` page for Busterbrown17 links to a Roblox user profile (roblox.com/users/40555714), so `u/` = a single Roblox user account ([source](https://roterminal.co/studio/u/40555714-busterbrown17.md)). The plain numeric form matches Roblox group ids. The `p` form is not explained by the site; two different games (Deepwoken and Rogue Lineage; Azure Latch and Anime Card Battles; Steal An Egg and Anime Pixel Legends) share one `p` page, so `p` appears to be keyed to one owner person across games (inferred). I could not open a `p` studio page (client_error on /studio/p359752057-samirdevs.md), so "solo vs studio" below is only "user-owned (p or u)" vs "group-owned", which does not prove team size.
- Raw one-line extracts for every page are saved beside this file in `_raw_profiles.txt`.

## Key question 1: Per-game profiles for every game on the five charts

### Takeaway
I profiled about 115 unique games from their own roterminal.co pages: all 35 on Top Rated, all 35 on Fun with Friends, 27 of 35 on Top Revisited (all except 7 mega-games; Anime Final Quest is shared with Top Rated), the 8 newest Top Playing Now entries, and 16 of the 35 Top Paid Access games (5 of them also on Top Revisited). A few pages failed to load. The 500 to 1k CCU band shows up mostly on **Top Rated** and **Top Revisited**. Those slots go to user-owned simulation and RPG games that are 6 months to 7 years old, rated 97 to 99% on Top Rated (84 to 97% on Top Revisited), and that mostly update weekly or more. **Fun with Friends** and **Top Playing Now**, by contrast, are filled with 1 to 2 month old viral co-op and horror games holding 2k to 1.1M players, and most of those are already well off their peaks.

### Cited Findings

Loop text found on game pages (the only two):
- GloryBound page text: "Survival to round 100, an endless island for squads of 4 and..." (truncated on page). Stored copy Nov 28, 2026. [Source](https://roterminal.co/g/10768652372.md)
- Basketball: Zero page text: "Choose a class with unique abilities and compete on the court using AURA". Stale stored copy retrieved Oct 16, 2026. [Source](https://roterminal.co/g/7028566528)

Other site facts used throughout:
- roterminal.co: "Most numbers change every few minutes, and daily numbers once a day." [Source](https://roterminal.co/llms-full.txt) (stored copy Dec 15, 2026)
- Free update history is 7 days on the Free API plan; game pages often list only the last few updates, so "updates listed" counts below are a floor, not a total. [Source](https://roterminal.co/llms-full.txt)
- Example updates page: Capybara Evolution's /updates.md lists 13 scheduled Roblox "event" entries from Mar 22, 2025 to Sep 21, 2025, and gives the cadence as "Saturdays around 11 AM ET". So /updates.md shows announced events, not every publish. [Source](https://roterminal.co/g/6925369391/updates.md) (Dec 17, 2026 3:07 AM ET)

#### 1A. Top Rated (35 games, chart at 1:40 AM ET Dec 12, 2026; "Best liked by players")
Columns: chart rank, game (universe id), chart CCU (Dec 12), page CCU now, 7-day / 30-day daily average, listed peak (date), created, visits, rating (votes), favorites, genre, owner page, last update and cadence, momentum. Sources: game pages https://roterminal.co/g/{id}.md read Dec 17, 2026 about 2:58 to 3:00 AM ET unless noted.

| # | Game (id) | Chart CCU | Now | Avg 7d / 30d | Peak | Created | Visits | Rating (votes) | Favs | Genre | Owner | Last update / cadence | Momentum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Chicken Farm (10209534490) | 6,427 | 3,807 | 5,292 / 4,776 | 21,929 Oct 3, 2026 | May 23, 2026 | 145.7M | 99% (1.22M) | 433,887 | Simulation | Skandi Studios, user (p) | Dec 16; Sat ~12:30 PM ET; 6 updates Dec 11 to 16 (Christmas Event) | Steady -6.1% |
| 2 | GloryBound (10768652372) | 3,444 | 22,464 (stored Nov 28) | - | - | Sep 29, 2026 | 47.5M | 99% (620,747) | 330,740 | RPG | GloryBound Community, no studio link | Nov 27; 10 updates listed | Growing +48% |
| 3 | Basketball: Zero (7028566528) | 3,726 | 5,087 (stale, Oct 16) | 8.3K 7d | 53.1K Oct 3 | "2 years ago" | 1.155B | 98% | 2.2M | - (sports) | "Current.", user (p) | limited-item drops (Oct 9, Oct 10) | Steady -2.64% |
| 4 | Anime Dice (10708913337) | 1,845 | 841 | 1,612 / 7,340 | 103K Oct 25, 2026 | Aug 14, 2026 | 187.5M | 99% (803,098) | 216,767 | Simulation | More & More Games, group | Nov 30; Sundays ~3 PM ET | Declining -60% |
| 5 | Missiles vs Cities (10249209189) | 211 | 174 | 220 / 269 | 2.88K Oct 3, 2026 | May 30, 2026 | 63.6M | 99% (911,271) | 374,077 | Simulation | veedio gaems, user (p) | Dec 8; none listed | Steady -7.8% |
| 6 | FLASHPOINT (4785982047) | 853 | 462 | 899 / 894 | 5.55K Oct 3, 2026 | Jun 19, 2023 | 233.2M | 98% (1.71M) | 3.20M | Action | Varis Studios, user (p) | Dec 15; Sat ~11 AM ET | Steady -0.3% |
| 7 | Steal a Superpower! (10770228857) | 2,390 | 1,341 | 1,924 / 4,687 | 48.4K Nov 14, 2026 | Oct 10, 2026 | 21.4M | 99% (598,576) | 606,785 | Simulation | 11 R$ Productions, group | Dec 15; 5 listed Dec 11 to 14 | Falling -26% |
| 8 | Jule's RNG (5800312217) | 191 | 224 | 216 / 171 | 456 Dec 13, 2026 | Mar 26, 2024 | 107.3M | 99% (1.01M) | 986,616 | Simulation | Jule Games, user (p) | Dec 15 | Growing +21% |
| 9 | Container RNG (7703544118) | 124 | 81 | 115 / 99 | 732 Sep 29, 2026 | May 14, 2025 | 86.5M | 98% (1.09M) | 1.53M | Simulation | Exply Studios, user (p) | Dec 1 | Growing +21% |
| 10 | Anime Final Quest (7798947148) | 1,563 | 1,616 | 2,349 / 957 | 5.9K Dec 12, 2026 | May 29, 2025 | 159.5M | 99% (824,998) | 321,144 | RPG | user (p) lodwnzera | Dec 13; updates Dec 1, 2, 12 | Breaking out +120% |
| 11 | Pickaxe Tycoon (10081194651) | 539 | 398 | 459 / 409 | 1.41K Nov 7, 2026 | Apr 25, 2026 | 54.6M | 99% (529,520) | 206,174 | Simulation | Popular Marketplace, user (p) | Jul 23, 2026 (no update in ~5 months) | Growing +22% |
| 12 | My Giant Sandwich (10368005384) | 162 | 99 | 107 / 136 | 2.44K Oct 3, 2026 | Jun 21, 2026 | 41.7M | 99% (559,145) | 201,070 | Simulation | Goofy Sandwiches, user (p) | Jul 28, 2026 | Steady +6.5% |
| 13 | Break your Bones (7848646653) | 434 | 238 | 366 / 425 | 1.83K Oct 24, 2026 | Jun 5, 2025 | 137.3M | 98% (959,723) | 359,404 | Simulation | High Effort Projects, group | Nov 27; Fridays | Steady -1.9% |
| 14 | Garden Tower Defense (7703614594) | 7,780 | 4,235 | 6,449 / 6,052 | 30.6K Dec 12, 2026 | May 14, 2025 | 854.8M | 98% (1.46M) | 496,554 | Strategy (#11 of 19) | Garden Defenders, user (p) | Dec 16; Sat ~8 AM ET | Steady +4.4% |
| 15 | My Wood Farm (10253446435) | 141 | 92 | 146 / 158 | 2.79K Oct 11, 2026 | May 31, 2026 | 24.0M | 99% (472,955) | 116,149 | Simulation | Did I Axe, user (p) | Dec 11; Fridays | Steady -7.5% |
| 16 | Catch And Tame! (9091133975) | 755 | 446 (stored Dec 2) | - | - | Nov 2, 2025 | 471.4M | 98% (1.26M) | 1.29M | Simulation | Manta Games, no link | Dec 2; 10 updates Nov 8 to Dec 2 | Steady -2.3% |
| 17 | +1 Speed Monkey Escape (10144280947) | 2,895 | 2,008 | 3,405 / 2,924 | 19.4K Oct 3, 2026 | May 9, 2026 | 669.2M | 98% (2.11M) | 12.72M | - | 100% ALGO SHOT, user (p) | Nov 28; Sat ~1 PM ET | Growing +21% |
| 18 | +1 Drain Water Per Click (10561352230) | 301 | 111 | 227 / 293 | 4.62K Oct 2, 2026 | Jul 24, 2026 | 47.5M | 99% (464,233) | 1.80M | Simulation | Wrestling Elephant Studio, user (p) | Dec 9; Fri ~12 PM ET (weekly Oct 9, 16, 23) | Steady -7.4% |
| 19 | Run a Restaurant! (9970645639) | 3,273 | 2,517 | 3,126 / 3,209 | 11.9K Oct 4, 2026 | Mar 31, 2026 | 143.4M | 99% (561,485) | 800,219 | Simulation (#183 of 222) | Burnt Toast Labs!, user (p) | Dec 13; Sat ~1 PM ET | Steady -4.7% |
| 20 | Build A Ring Farm (10039338037) | 87 | 52 | 63 / 64 | 1.49K Oct 10, 2026 | Apr 15, 2026 | 232.7M | 98% (810,761) | 2.48M | Simulation | Gamecreates, user (p) | Oct 27, 2026 | Growing +9.2% |
| 21 | Haze Seas (2644656496) | 451 | 568 | 663 / 545 | 1.78K Oct 25, 2026 | Jun 6, 2021 | 311.7M | 98% (1.86M) | 4.53M | RPG | [HS] Haze Studios, group | Dec 16; Saturdays | Growing +44% |
| 22 | Anime Card Collection (9362896961) | 1,460 | 1,346 | 1,586 / 1,825 | 8.08K Oct 24, 2026 | Dec 15, 2025 | 168.3M | 98% (609,174) | 225,853 | Simulation | Crew Simulators, user (p) | Dec 15; Sat ~1 PM ET | Falling -8.2% |
| 23 | Vanguards: Embers of Justice (5578556129) | 1,415 | 820 | 1,207 / 5,573 | 84.5K Oct 12, 2026 | Jan 28, 2024 | 2.11B | 97% (2.69M) | 2.02M | Strategy | Kitawari, group | Dec 15; 3 updates Dec 11 to 15 | Declining -35% |
| 24 | Anime Dimensions (2655311011) | 8,238 | 7,107 | 7,735 / 4,020 | 12.4K Oct 31, 2026 | Jun 11, 2021 | 1.45B | 98% (2.44M) | 3.43M | RPG (#6 of 20) | Albatross Games, user (p) | Dec 14 | Breaking out +150% |
| 25 | +1 Aura Per Click (10067258922) | 2,624 | 1,173 | 1,693 / 1,700 | 6.33K Oct 24, 2026 | Apr 21, 2026 | 124.2M | 99% (421,579) | 8.00M | Simulation | Aura Software, user (p) | Dec 8; Saturdays (Updates 8 to 11 weekly Sep 28 to Oct 17) | Steady -1.8% |
| 26 | Capybara Evolution (6925369391) | 277 | 113 | 220 / 189 | 730 Dec 12, 2026 | Dec 15, 2024 | 164.0M | 98% (872,874) | 710,971 | Simulation | user (p) xfrozen | Dec 12; Sat ~11 AM ET | Growing +22% |
| 27 | Oil Empire (8786713187) | 420 | 342 | 422 / 511 | 4.09K Nov 8, 2026 | Sep 23, 2025 | 125.6M | 98% (684,192) | 308,363 | Simulation | My Pump Game, user (p) | Dec 6; Sun ~3 PM ET | Steady -7.3% |
| 28 | Dig to Escape (9145063979) | 4,182 | 2,419 | 3,562 / 3,658 | 12.1K Oct 10, 2026 | Nov 10, 2025 | 636.6M | 98% (1.19M) | 680,084 | Survival (#76 of 85) | Breakout Funs, user (p) | Oct 9, 2026; Sundays | Steady -3.7% |
| 29 | SpongeBob Tower Defense (6594435384) | 423 | 229 | 328 / 1,252 | 30.4K Oct 16, 2026 | Sep 24, 2024 | 695.4M | 98% (1.59M) | 2.92M | - | Krabby Krew, user (p) | Dec 14; Holiday Event scheduled Fri Dec 18 | Declining -69% |
| 30 | Blue Heater 2 (5803093656) | 209 | 62 | 202 / 179 | 1.44K Oct 13, 2026 | Mar 27, 2024 | 26.1M | 98% (569,356) | 462,053 | RPG | Frank Development, user (p) | Dec 10 | Growing +10% |
| 31 | Greedy Growers (10440833423) | 455 | 257 | 312 / 320 | 6.11K Sep 28, 2026 | Jul 3, 2026 | 106.7M | 98% (756,565) | 343,437 | Simulation | Banjo Lady Games, user (p) | Dec 12; Fridays | Growing +16% |
| 32 | Dungeon Hunters (8937254139) | 492 | 270 | 347 / 396 | 5.35K Oct 8, 2026 | Oct 13, 2025 | 238.3M | 98% (514,284) | 1.83M | RPG | The Evac Syndicate, user (p) | Dec 8 | Falling -13% |
| 33 | Craft Food (9155036056) | 671 | 320 | 526 / 868 | 2.95K Nov 7, 2026 | Nov 12, 2025 | 119.8M | 99% (429,940) | 290,305 | Simulation | user (p) winter | Nov 30 | Falling -17% |
| 34 | Sell Ores (10336278580) | 403 | 251 | 341 / 396 | 11.6K Oct 3, 2026 | Jun 15, 2026 | 50.1M | 99% (340,693) | 1.30M | Simulation | The Ore Drillers, user (p) | Nov 22 | Steady +3.4% |
| 35 | Build Your Backrooms (10376944238) | 780 | 514 | 732 / 853 | 9.99K Oct 12, 2026 | Jun 22, 2026 | 77.0M | 98% (643,817) | 399,750 | Simulation | Wind Sun Moon [WSM], user (p) | Dec 15; Oct 4 "New Biome & Monsters" | Growing +9.1% |

Session length where the page gave it: Chicken Farm ~11 min, GloryBound ~12, Basketball: Zero 16 (stale), Garden TD ~6, +1 Speed Monkey ~7, Run a Restaurant ~19, Anime Dimensions ~32, Dig to Escape ~7. [Sources: game pages above]

#### 1B. Top Revisited (35 games, chart at 9:50 AM ET Dec 15, 2026; "Players come back the most")
Source for each row: https://roterminal.co/g/{id}.md read Dec 17, 2026 about 3:00 to 3:03 AM ET. Anime Final Quest is #29 here (profiled in 1A).

| # | Game (id) | Chart CCU | Now | Avg 7d / 30d | Peak | Created | Visits | Rating (votes) | Favs | Genre | Owner | Last update / cadence | Momentum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | After The Flash: Dustbowl (10298332836) | 209 | 251 | 320 / 112 | 893 Dec 11, 2026 | Jun 9, 2026 | 323,957 | 95% (1,975) | 5,909 | Roleplay & Avatar Sim | Flashstorm, user (p) | Dec 16; 3 updates Dec 12 to 16 | Breaking out +424% |
| 2 | Bewitched (4163096213) | 822 | 496 | 1,158 / - | 4.3K Nov 22, 2026 | Dec 6, 2022 | 5.78M | 88% (9,491) | 16,048 | Action | user (p) bvriarx | Dec 16; 6 updates Dec 13 to 16 | Falling -32% vs same day last week |
| 3 | Dandy's World (5569032992) | 142,412 | - | - | - | - | - | - | - | - | BlushCrunch Studio | not profiled (mega game) | - |
| 4 | Anime Adventures (3183403065) | 83,164 | - | - | - | - | - | - | - | - | Gomu | not profiled (mega game) | - |
| 5 | Sakura Stand (3256689155) | 6,458 | 3,644 | 4,702 / 1,268 | 11.1K Dec 12, 2026 | Jan 14, 2022 | 329.8M | 79% (202,912) | 292,203 | RPG (#15 of 20) | Sakura Society, user (p) | Dec 16; 10 updates listed, 3 in 2 days | Breaking out +1329% |
| 6 | CANDELA (9393491457) | 358 | 1,031 | 741 / - | 2.23K Oct 25, 2026 | Dec 20, 2025 | 18.2M | 90% (12,257) | 42,292 | - | NewWave, Studios, group | Dec 16; 4 updates Dec 11 to 16 | Falling -16% |
| 7 | Critical Tower Defense (1937412040) | 1,684 | 1,037 | 1,331 / 564 | 2.35K Dec 12, 2026 | Aug 12, 2020 | 80.8M | 89% (70,190) | 123,260 | Strategy | jirattthee, user (u) | Dec 15; 8 updates listed | Breaking out +74% |
| 8 | Fisch (5750914919) | 155,828 | - | - | - | - | - | - | - | - | Fisching | not profiled (mega game) | - |
| 9 | Village Survival (10770688503) | 302 | 373 | 337 / 87 | 1.85K Nov 2, 2026 | Oct 17, 2026 | 604,282 | 86% (2,890) | 15,208 | Roleplay & Avatar Sim | Realistics Studios, group | Dec 12 | Breaking out +4120% |
| 10 | Adopt Me! (383310974) | 330,433 | - | - | - | - | - | - | - | - | Uplift Games | not profiled (mega game) | - |
| 11 | NovelAI (10023352575) | 166 | 170 | 377 / 398 | 900 Oct 11, 2026 | Apr 11, 2026 | 7.72M | 75% (8,128) | 92,391 | Simulation | FaultlineStudio, user (p) | Oct 26, 2026 | Steady -2.0% |
| 12 | (Christmas) BABYMONSTER Card Collection V.2 (10767851418) | 158 | 66 | 112 / - (60d 140) | 422 Oct 31, 2026 | Sep 24, 2026 | 1.23M | 88% (1,275) | 3,529 | Simulation | Monstiez World, user (p) | Dec 16 | Growing +8.4% |
| 13 | Azure Latch (6945584306) | 8,149 | 4,337 | 9,172 / 8,861 | 61.8K Nov 8, 2026 | Dec 20, 2024 | 636.9M | 97% (1.70M) | 690,514 | Sports & Racing (#8 of 20) | [B:S] Azure Latch Team, user (p) | Dec 13 | Steady -1.0% |
| 14 | Tower Defense X: BETA (3541611379) | 6,420 | 3,586 | 5,735 / 4,163 | 17.7K Dec 12, 2026 | Apr 30, 2022 | 445.9M | 94% (360,096) | 349,244 | Strategy (#13 of 19) | user (p) gdilives | Dec 13; 4 updates Dec 12 to 13 | Breaking out +94% |
| 15 | Forsaken (6331902150) | 55,230 | - | - | - | - | - | - | - | - | Forsaken Dev Team | not profiled (mega game) | - |
| 16 | Raycity RB (10772794231) | 3,123 | 1,937 | 1,932 / 2,048 | 4.42K Dec 1, 2026 | Oct 24, 2026 | 5.89M | 97% (3,627) | 21,171 | Sports & Racing | SBY Studio, group | Dec 16; 9 updates listed | Steady -4.1% |
| 17 | UNTITLED RPG GAME (8570876289) | 2,037 | 3,131 | 2,066 / 1,261 | 5.41K Dec 13, 2026 | Aug 28, 2025 | 65.3M | 81% (27,918) | 25,780 | RPG (#16 of 20) | Lunar's Studio., group | Dec 16; 10 updates listed, 3 in 2 days | Breaking out +52% |
| 18 | (1RB) SOUTH $1DE (10769505318) | 916 | 531 | 649 / 586 | 2.68K Oct 29, 2026 | Oct 5, 2026 | 2.00M | 85% (1,770) | 993 | - | South Production, group | Dec 14; 4 updates Dec 12 to 14 | Growing +28% |
| 19 | Rebirth Champions: Ultimate (7178032757) | 5,698 | 4,967 | 5,762 / 5,622 | 8.58K Dec 11, 2026 | Feb 1, 2025 | 260.5M | 97% (239,213) | 155,091 | Simulation (#82 of 221) | Powerful Studio, user (p) | Dec 12; "Update 91" scheduled Fri Dec 18 2 PM ET | Growing +14% |
| 20 | Bloodlines (1946714362) | 2,616 | 3,439 | 3,968 / 4,356 | 17.1K Oct 25, 2026 | Aug 16, 2020 | 80.6M | 82% (64,798) | 189,012 | RPG | -Bloodlines-, user (p) | Nov 29, 2026; paid access (read from the HTML page) | Steady -6.1% |
| 21 | Grave/Digger (6190071862) | 1,106 | 863 | 1,184 / 1,216 | 2.98K Oct 4, 2026 | Jun 29, 2024 | 76.2M | 88% (99,340) | 241,072 | Shooter | Archeximus, user (u) | Dec 14; 3 updates Dec 11 to 14 | Steady -4.5% |
| 22 | Rogue Lineage (1087859240) | 734 | 730 | 792 / 817 | 2K Nov 13, 2026 | Mar 29, 2019 | 387.8M | 84% (142,353) | 348,793 | RPG | user (p) rag (same page as Deepwoken) | Dec 12; paid access | Growing +18% |
| 23 | Cloud City (10770118502) | 370 | 114 | 541 / 305 | 1.24K Dec 12, 2026 | Oct 10, 2026 | 1.26M | 81% (310) | 389 | Sports & Racing | santi_Noob8, user (u) | Dec 15; 4 updates Dec 11 to 15 | Breaking out +103% |
| 24 | BEAR (1157126388) | 2,890 | 1,377 | 3,732 / 3,226 | 59.3K Oct 30, 2026 | May 21, 2019 | 373.9M | 90% (364,842) | 1.19M | Survival | Cheedaman, user (u) | Dec 14; 6 updates Dec 13 to 14 | Breaking out +78% |
| 25 | Forest Market (10371156562) | 4,359 | 3,102 | 4,136 / 4,019 | 14.5K Nov 15, 2026 | Jun 21, 2026 | 16.1M | 95% (34,322) | 208,262 | Social (#4 of 11) | Project Dukun, group | Dec 13; ~118 min average visit | Steady +2.0% |
| 26 | Merge Shop (9948575164) | 1,030 | 679 | 1,083 / 1,297 | 11.6K Oct 10, 2026 | Mar 27, 2026 | 67.3M | 96% (159,105) | 271,623 | Puzzle | mPhase, user (p) | Dec 12; Sat ~11 AM ET | Falling -23% |
| 27 | Steal An Egg (10563114921) | 780,434 | 454,562 (stored Dec 15) | 692,920 / 721,564 | 12.4M Oct 3, 2026 | Jul 25, 2026 | 13.29B | 91% (4.98M) | 11.1M | Simulation | user (p) ben (same page as Anime Pixel Legends) | Dec 14; Sat ~10 AM ET | Steady -1.1% |
| 28 | Deepwoken (1359573625) | 2,093 | 1,496 | 2,775 / 3,268 | 12.4K Oct 31, 2026 | Oct 12, 2019 | 1.67B | 86% (482,080) | 1.05M | RPG | Monad Studios East, user (p) rag | Dec 11; paid access | Falling -8.9% |
| 29 | Anime Final Quest (7798947148) | 2,606 | see 1A | | | | | | | | | | |
| 30 | +1 DMG Per Revive (10171934713) | 881 | 782 | 860 / 886 | 2.27K Oct 17, 2026 | May 15, 2026 | 28.8M | 96% (68,536) | 935,325 | Simulation | Big Lemon Game Studio, group | Dec 12; Fridays | Steady +5.5% |
| 31 | Jujutsu Shenanigans (3508322461) | 99,822 | - | - | - | - | - | - | - | - | Jujutsu Shenanigans! | not profiled (mega game) | - |
| 32 | Tower Creator (3289847355) | 367 | 208 | 415 / 407 | 1.26K Nov 14, 2026 | Jan 26, 2022 | 33.0M | 81% (20,119) | 44,987 | Simulation | Boring Tower Studio, group | Dec 12 | Steady +3.8% |
| 33 | (ANNIVERSARY) Outcome Memories v0.2 (5039839070) | 3,764 | 2,072 | 5,299 / 5,074 | 14.3K Oct 6, 2026 | Aug 28, 2023 | 383.0M | 88% (359,400) | 542,893 | Survival | Team Red Ring, group | Dec 15; 6 updates Dec 14 to 15 | Steady +7.0% |
| 34 | Practical Basketball (7529591378) | 9,944 | 30,231 (stored Dec 12) | - | 147K Oct 30, 2026 | released Oct 30, 2026 | 192.8M | 92% (187,948) | 216,493 | Sports & Racing (#2 of 22) | Practical's Games, user (p) | Dec 6; 10 updates listed | Falling -9.4% |
| 35 | Anime Card Battles: Rebirth (10092619788) | 958 | 875 | 877 / 664 | 1.51K Oct 3, 2026 | Apr 27, 2026 | 16.0M | 97% (25,368) | 10,711 | Simulation | ACBX Team, user (p) boss-studio (same page as Azure Latch) | Dec 14 | Growing +28% |

Average visit lengths given: Sakura Stand ~17 min, Azure Latch ~18, TDX ~16, Rebirth Champions ~73, Bloodlines ~30, Forest Market ~118, Outcome Memories ~17, Deepwoken ~8, Practical Basketball ~22. [Sources: game pages above]

#### 1C. Fun with Friends (35 games, chart at 2:55 AM ET Dec 16, 2026)
Source per row: https://roterminal.co/g/{id}.md, read Dec 17, 2026 about 3:04 to 3:06 AM ET unless marked "stored".

| # | Game (id) | Chart CCU | Now | Avg 7d / 30d | Peak | Created | Visits | Rating (votes) | Favs | Avg visit | Genre | Owner | Updates / last | Momentum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1v1 Minigame Duel (10765526558) | 3,756 | 3,644 | 5,254 / 3,874 | 8.3K Dec 12 | Sep 7, 2026 | 13.1M | 80% (9,796) | 318,860 | ~15 min | Party & Casual | Lunasol Games, group | 5, Dec 13 to 15 | Growing +28% |
| 2 | DON'T TRUST YOUR FRIENDS (10773898062) | 13,443 | 14,435 | 16,292 / - | 33,229 Dec 16 | Oct 30, 2026 | 11.6M | 86% (13,577) | 154,946 | ~15 min | Survival | KAJA Survivals, user (p) | 7, last Dec 16 | Growing +34% |
| 3 | Mulberry County Horror (9297902951) | 5,880 | 6,617 (stored Dec 15) | 3,208 / 1,013 | 14.1K Dec 14 | Dec 4, 2025 | 32.8M | 87% (191,877) | 439,388 | ~21 min | Adventure | Jackool Studios, group | 7, Dec 12 to 14 | Breaking out +835% |
| 4 | Ink. (10777195569) | 1,531 | 1,380 | 2,689 / - | 5.27K Dec 13 | Nov 16, 2026 | 3.02M | 85% (2,560) | 37,266 | ~10 min | Survival | RnchStudios, group | 7, last Dec 15 | Breaking out +641% |
| 5 | BIG BAD WOLF (10770473856) | 2,226 | 1,674 | 4,123 / 2,615 | 8.06K Dec 6 | Oct 11, 2026 | 18.5M | 75% (10,236) | 113,569 | ~6 min | Survival | BIGGEST BADDEST WOLF, group | Dec 12, 15 | Steady -1.5% |
| 6 | Hideout (10774617307) | 18,091 | 19,262 | 21,628 / - | 39K Dec 13 | Nov 4, 2026 | 18.4M | 88% (19,872) | 196,379 | ~23 min | Adventure | SleepyGiant Games, user (p) | 10, three on Dec 16 | Breaking out +86% |
| 7 | PINKIE PROMISE (10769634720) | 2,995 | 2,749 | 5,749 / 11,262 | 74K Nov 23 | out Oct 16, 2026 | 69.4M | 92% (143,094) | 565,849 | ~21 min | Adventure | Party Cannon Studios, user (p) | Dec 12, 14 | Falling -26% |
| 8 | MOUSE (10769420234) | 4,476 | 3,947 | 10,483 / 13,266 | 36.1K Nov 15 | Oct 4, 2026 | 90.0M | 85% (53,936) | 278,743 | ~11 min | Puzzle | Myriagone, user (u) | 10, last Dec 16 | Steady -4.9% |
| 9 | Horror Stories (10774954920) | 39,513 | 39,614 (stored Dec 16) | 53,781 / - | 95.2K Dec 12 | Nov 6, 2026 | 78.9M | 97% (382,478) | 4.60M | ~12 min | Adventure | TheBlackout Group, user (p) | 6, last Dec 15 | Growing +45% |
| 10 | Bro Vs Bro (10771015863) | 3,098 | 2,920 | 5,032 / 3,250 | 13.3K Dec 5 | Oct 15, 2026 | 10.2M | 80% (8,918) | 51,843 | ~15 min | Party & Casual | Busterbrown17, user (u) | 7, last Dec 15 | Steady -2.4% |
| 11 | Pump Lot Anomaly (10772011031) | 7,754 | 5,024 | 4,118 / - | 10.8K Dec 12 | Oct 19, 2026 | 3.07M | 96% (1,232) | 7,153 | ~16 min | Survival | queue966, user (u) | 10, three on Dec 16 | Breaking out +120% |
| 12 | 13 Days to Escape (10769941703) | 11,706 | 12,303 (HTML, stored Nov 23) | - | 42,291 24h high | Oct 16, 2026 | 41.0M | 83% (39,597) | 135,819 | ~14 min | Survival | RoDark Studios | 10, last Nov 22 | Steady +4.7% |
| 13 | Do Not Stop. (10772946647) | 2,812 | 4,829 (stored Dec 2) | - | - | Oct 25, 2026 | 69.6M | 87% (90,462) | 558,460 | ~6 min | Survival | not stated | 10, last Nov 30 | Declining -32% |
| 14 | DONT SLIP (10776720353) | 14,050 | 13,993 (stored Dec 12) | - | 19.5K Dec 11 | Nov 14, 2026 | 7.32M | 90% (15,338) | 57,056 | ~9 min | Survival | Wakeap Studio, user (p) | 10, three on Dec 11 | Breaking out +4767% |
| 15 | Criminal Simulator (10769851460) | 15,213 | 25,846 (stored Dec 12) | - | 46.2K Dec 6 | Oct 13, 2026 | 66.5M | 94% (155,931) | 790,403 | ~21 min | Simulation | Pigged Out Studios, group | 10, last Dec 11 | Growing +24% |
| 16 | Road to Area 51 (10776816185) | 68,317 | 91,966 (stored Dec 15) | 73,069 / - | 144K Dec 13 | Nov 15, 2026 | 70.1M | 94% (56,088) | 226,148 | ~13 min | Adventure | user (p) vgmsgame | 10, last Dec 14 | Breaking out +522 to 612% |
| 17 | Find The Anomaly (10774254581) | 8,659 | 11,993 (stored Dec 3) | - | 18,267 24h high | Nov 1, 2026 | 18.1M | 88% (18,933) | 548,073 | ~7 min | Survival | Rick X Coda | 10, last Dec 2 | Breaking out +2207% |
| 18 | Button Battles (10771111717) | 2,081 | 1,439 | 4,189 / 5,478 | 17.1K Dec 5 | Oct 15, 2026 | 33.8M | 90% (42,329) | 1.13M | ~42 min | Party & Casual | Triumphant Jeamus, user (p) | 1, Dec 12 | Declining -38% |
| 19 | Scary Shawarma Kiosk: the ANOMALY (8539298853) | 3,644 | 15,277 (stored Nov 29) | - | - | Aug 24, 2025 | 1.34B | 90% (438,147) | 1.90M | ~9 min | Survival | kharbor_ykt | 10, last Nov 28 | Growing +40% (Nov 29) |
| 20 | Survive Overnight in a Mega Store (7058980030) | 3,594 | 3,319 | 4,759 / 5,123 | 29.5K Oct 25 | Jan 8, 2025 | 688.0M | 95% (758,274) | 1.16M | ~29 min | Survival | Velstorm, user (p) | last Nov 12 | Steady -2.4% |
| 21 | 100 Miles Down the River (10770526777) | 9,208 | 48,357 (stored Dec 5) | - | 72,447 24h high | Oct 12, 2026 | 57.9M | 96% (123,523) | 1.21M | ~19 min | Survival | goin with the flow | 10, last Dec 5 | Falling -13% |
| 22 | 100 Days at Sea (9167377564) | 14,894 | 12,109 | 14,688 / 17,524 | 41.7K Nov 15 | Nov 14, 2025 | 484.5M | 97% (751,917) | 11.08M | ~18 min | Survival | Stranded Devs, user (p) | Fridays ~7 PM ET; last Dec 11 | Falling -15% |
| 23 | DONT SPLASH (10771421858) | 8,087 | 7,331 | 9,577 / 16,649 | 167K Nov 1 | Oct 17, 2026 | 421.6M | 84% (214,119) | 856,377 | ~7 min | Obby & Platformer | Bacon Theory | 3, Dec 12 to 16 | Falling -8.8% |
| 24 | A desrt (7398552394) | 5,069 | 10,493 (stored Dec 16) | 7,794 / 5,883 | 28.1K Oct 30 | Mar 18, 2025 | 311.0M | 90% (173,570) | 461,336 | ~17 min | Adventure | DarkCodes studio, group | 5, Dec 12 to 14; usually Fridays | Breaking out +80% |
| 25 | 3008 (1000233041) | 10,301 | 8,700 | 10,118 / 10,506 | 25.9K Oct 25 | Jan 20, 2019 | 3.37B | 92% (2.21M) | 5.89M | ~20 min | Survival | uglyburger0, user (u) | Dec 15 | Falling -12% |
| 26 | Sweep The Moon (10772543706) | 2,816 | 2,915 (HTML) | 4,673 / 7,731 | 53.3K Nov 8 | Oct 23, 2026 | 28.6M | 98% (291,649) | 183,467 | ~23 min | Simulation | DomBlox Games, user (p) | 3, Dec 13 to 15 | Falling -18% |
| 27 | RUNAWAYS (7585140258) | 2,456 | 2,067 | 4,119 / 4,453 | 42.1K Oct 3 | Apr 22, 2025 | 195.5M | 96% (487,281) | 802,861 | ~8 min | Action | supercat games, user (p) | Dec 11 | Steady +0.2% |
| 28 | DON'T BRAKE (10777400233) | 6,804 | 6,602 (stored Dec 11) | - | 14K Dec 6 | Nov 17, 2026 | 34.7M | 93% (10,997) | 266,267 | ~3 min | Survival | DyNz, user (u) | 10, three on Dec 11 | Breaking out +627% |
| 29 | Dead Rails (7018190066) | 23,693 | 19,783 (stored Dec 2) | - | - | Jan 1, 2025 | 6.69B | 93% (3.65M) | 6.21M | ~17 min | Adventure | RCM Games | 10, last Nov 26 | Growing +9.6% |
| 30 | Bibi & Didi Obby (10769075057) | 2,612 | 2,013 | 4,101 / 5,687 | 12.7K Nov 27 | Oct 2, 2026 | 39.1M | 89% (14,925) | 1.04M | ~6 min | Obby & Platformer | Blocks Creations, group | 4, Dec 12 to 15 | Falling -28% |
| 31 | Eat 1 Million Cookies (10775760200) | 2,191 | 3,869 (stored Dec 16) | 4,137 / 2,085 | 10.7K Dec 12 | Nov 10, 2026 | 6.95M | 98% (46,601) | 248,906 | ~12 min | Simulation | user (p) dedicatted | 6, Dec 12 to 14 | Breaking out +69% |
| 32 | Spot and Mark! (10520829450) | 1,770 | 1,839 | 4,369 / 4,015 | 7.93K Nov 7 | Jul 17, 2026 | 87.8M | 93% (67,784) | 139,566 | ~17 min | Party & Casual | Brightblade Studios, user (p) | last Dec 7 | Growing +17% |
| 33 | Fix the Planet (10773427049) | 2,317 | 4,417 (stored Dec 15) | 2,460 / - | 6.38K Dec 13 | Oct 27, 2026 | 1.26M | 88% (4,588) | 21,500 | ~27 min | Simulation | Planet Fixers, user (p) | 3, Dec 10 to 12 | Breaking out +682% |
| 34 | Name Them All (10774657974) | 6,497 | 6,535 (stored Dec 15) | 9,754 / 8,461 | 17.3K Nov 28 | Nov 4, 2026 | 30.6M | 81% (11,551) | 113,160 | ~11 min | Party & Casual | Word Play, user (p) | 8, last Dec 14 | Falling -12% |
| 35 | Clean The Bugs (10773059991) | 2,791 | 6,194 (stored Dec 3) | - | 8,487 24h high | Oct 31, 2026 | 16.97M | 88% (11,949) | 50,318 | ~16 min | Simulation | Retro Library | 10, last Dec 2 | Steady -6.1% |

#### 1D. Top Playing Now (35 games, chart at 2:56 AM ET Dec 17, 2026)
Chart list with CCU at chart time ([source](https://roterminal.co/charts/top-playing-now.md)): 1 Anime Pixel Legends 1,314,851; 2 Steal An Egg 559,838; 3 Adopt Me! 407,359; 4 Blox Fruits 250,890; 5 Brookhaven RP 211,079; 6 Snipe For Animals 154,285; 7 RIVALS 137,177; 8 99 Nights in the Forest 117,345; 9 Fisch 97,572; 10 Murder Mystery 2 95,455; 11 Bee Swarm Simulator 87,281; 12 Dandy's World 75,439; 13 Fish It! 73,644; 14 Anime Adventures 71,250; 15 Roburbia 70,786; 16 Chop a Tree and Grow an Egg 68,653; 17 Throw An Egg Into Space 63,845; 18 Road to Area 51 59,273; 19 Pet Simulator 99! 57,158; 20 Toilet Tower Defense 54,971; 21 Jujutsu Shenanigans 51,108; 22 Steal a Brainrot 48,649; 23 Hyper Realistic Ragdoll 46,019; 24 Steal an Anime Pack 43,551; 25 The Strongest Battlegrounds 42,563; 26 Evade 38,484; 27 Anime Crusaders X 37,932; 28 Sol's RNG x Ado 37,739; 29 Violence District 36,999; 30 Catalog Avatar Creator 36,105; 31 Build a Bakery 35,430; 32 Build an AI 35,183; 33 Horror Stories 34,529; 34 Native Southerner (คนใต้�,นทีฟ) 34,144; 35 Dress To Impress 34,002.

I profiled the newest entrants. Older mega-games and some mid-size ones were not profiled; they are listed under Gaps.

| Game (id) | Now (page) | Avg 7d / 30d | Peak | Created | Visits | Rating (votes) | Favs | Avg visit | Genre | Owner | Updates | Momentum | Page timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anime Pixel Legends (10774764208) | 1,106,163 | 782,239 / 206,239 | 1.54M Dec 11 | Nov 5, 2026 | 156.2M | 93% (154,793) | 114,955 | ~64 min | RPG | FairsGames, user (p) ben, same page as Steal An Egg | 10, last Dec 12 | Breaking out +1039% | stored Dec 15 12:19 PM ET |
| Steal An Egg (10563114921) | 454,562 | 692,920 / 721,564 | 12.4M Oct 3 | Jul 25, 2026 | 13.29B | 91% (4.98M) | 11.1M | ~15 min | Simulation | user (p) ben | Sat ~10 AM ET | Steady -1.1% | stored Dec 15 8:05 PM ET |
| Snipe For Animals (10776692342) | 168,527 | 204,869 / - | 1,171,059 Dec 12 | Nov 14, 2026 | 178.0M | 96% (186,198) | 3.49M | ~19 min | Simulation | Marde Studios, group | Sat ~8 AM ET; 10 listed | Growing +28 to 33% | stored Dec 16 |
| Roburbia (10323282681) | 70,634 | 61,919 / 26,462 | 89.5K Dec 13 | Jun 13, 2026 | 56.1M | 91% (79,813) | 574,931 | ~25 min | Roleplay & Avatar Sim | Lumen Studio, group | 10, three on Dec 16 | Breaking out +131% | Dec 17 3:00 AM ET |
| Chop a Tree and Grow an Egg (10774649708) | 61,404 | 44,886 / 13,241 | 114K Dec 12 | Nov 4, 2026 | 29.5M | 98% (182,439) | 218,780 | ~20 min | Simulation | CloudyHouse Studio, group | 10, three on Dec 15 | Breaking out +366% | stored Dec 16 |
| Throw An Egg Into Space (10775691788) | 82,504 | 65,953 / - | 297K Dec 12 | Nov 10, 2026 | 71.4M | 95% (54,542) | 1.96M | ~16 min | Simulation | Port Studioz, group | 10, last Dec 15 | Breaking out +64% | stored Dec 15 |
| Hyper Realistic Ragdoll (10773618503) | 88,614 | - | 201K Nov 14 | Oct 29, 2026 | 193.5M | 92% (184,381) | 532,425 | ~16 min | Simulation | Emo Playworks, user (p) | 10, last Dec 9 | Steady +6.3% | stored Dec 12 |
| Build an AI (10776505075) | 49,459 | 42,052 / - | 86.9K Dec 13 | Nov 13, 2026 | 18.2M | 88% (31,977) | 92,863 | ~25 min | Simulation | dog go brrrrr, user (p) | 10, last Dec 15 | Breaking out +452 to 490% | stored Dec 15 |

Also on this chart and profiled above: Road to Area 51, Horror Stories (1C); Dandy's World, Fisch, Adopt Me!, Anime Adventures, Jujutsu Shenanigans (chart rows only, 1B). [Sources: game pages and chart above]

#### 1E. Top Paid Access (35 games, chart at 12:30 PM ET Dec 12, 2026)
Chart list with CCU at chart time ([source](https://roterminal.co/charts/top-paid-access.md)): 1 Bloodlines 5,952; 2 Deepwoken 3,720; 3 FIRE & EMS: Berkshire 152; 4 Eternal 90; 5 Fallen Survival 2,136; 6 Rogue Lineage 595; 7 Project Flight / Alpha 792; 8 Lethal Force 47; 9 Baltic Bus Simulator / EARLY ACCESS 128; 10 Edenville 77; 11 IRONCLAD 101; 12 VOXEL DESTRUCT 2 EARLY ACCESS 271; 13 After The Flash: Dustbowl 489; 14 Bloxugan 103; 15 Combined Arms 64; 16 Warrior Cats: Lake Territory 160; 17 Aurenvale 80; 18 Streamlined 124; 19 Bikelife Miami 3 20; 20 (COMING SOON) Project Wheelie 36; 21 Nowhere Railways Early Access 127; 22 AdrenaLane 14; 23 Landing Experiments: Plane Crash Sandbox 21; 24 Formula Velocity / Early Access 28; 25 Convince the CRAZY Idol to let you free 44; 26 Equistride 44; 27 Village Survival TESTING 20; 28 Bounty 6; 29 Deliver Packages! 4; 30 Siren's Wake 9; 31 Chat with AI Emiko! 2; 32 Wheelie Road 2; 33 EdgeWorks 0; 34 Equestria Vale 2; 35 Dune Drivers 2.

Profiled from game pages (Dec 17, 2026 about 3:03 to 3:06 AM ET). None of the game pages show a price.

| Game (id) | Now | Avg 7d / 30d | Peak | Created | Visits | Rating (votes) | Favs | Genre | Owner | Last update | Momentum |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bloodlines (1946714362) | 3,439 | 3,968 / 4,356 | 17.1K Oct 25 | Aug 16, 2020 | 80.6M | 82% (64,798) | 189,012 | RPG | user (p) arkhamdeluxe | Nov 29 | Steady -6.1% |
| Deepwoken (1359573625) | 1,496 | 2,775 / 3,268 | 12.4K Oct 31 | Oct 12, 2019 | 1.67B | 86% (482,080) | 1.05M | RPG | user (p) rag | Dec 11 | Falling -8.9% |
| FIRE & EMS: Berkshire (10773753345) | 59 | 121 / 96 | 361 Dec 13 | Oct 29, 2026 | 374,177 | 90% (960) | 6,800 | Roleplay & Avatar Sim | Wildworks Interactive, user (p) | Dec 16 | Steady +0.1% |
| Eternal (5818442577) | 24 | 77 / - | 1.19K Nov 13 | Mar 30, 2024 | 230,681 | 91% (1,587) | 8,989 | RPG | user (p) luu | Dec 14 | Declining -72% |
| Fallen Survival (3747388906) | 501 | 1,075 / 1,216 | 5.16K Oct 9 | Jul 14, 2022 | 52.3M | 85% (58,323) | 310,805 | Action | Chunk Studios, group | Dec 11 | Steady -1.8% |
| Rogue Lineage (1087859240) | 730 | 792 / 817 | 2K Nov 13 | Mar 29, 2019 | 387.8M | 84% (142,353) | 348,793 | RPG | user (p) rag | Dec 12 | Growing +18% |
| Project Flight / Alpha (2350840700) | 235 (HTML) | 459 / 558 | 2.42K Nov 12 | Feb 5, 2021 | 77.6M | 92% (167,442) | 434,739 | Simulation | Project Flight, group | Dec 9 | Steady -6.7% |
| Baltic Bus Simulator / EARLY ACCESS (10282569694) | 29 | 68 / 52 | 188 Nov 27 | Jun 6, 2026 | 321,181 | 84% (1,742) | 12,531 | Simulation | Vision Development Interactive, group | Dec 10 | Steady +6.2% |
| IRONCLAD (10769793118) | 57 | 79 / - | 200 Dec 16 | Oct 7, 2026 | 99,244 | 93% (547) | 3,499 | Action | [ IRONCLAD ], group | Dec 15 | Growing +33% |
| After The Flash: Dustbowl (10298332836) | 251 | 320 / 112 | 893 Dec 11 | Jun 9, 2026 | 323,957 | 95% (1,975) | 5,909 | Roleplay & Avatar Sim | Flashstorm, user (p) | Dec 16 | Breaking out +424% |
| Bloxugan (2254119010) | 114 | 99 / 84 | 281 Dec 15 | Dec 31, 2020 | 1.93M | 93% (4,277) | 31,288 | - | user (p) sparkatic | Dec 15 | Growing +23% |
| Combined Arms (10452420697) | 19 | 50 / 54 | 232 Oct 3 | Jul 5, 2026 | 1.51M | 95% (6,059) | 38,491 | Simulation | user (p) robertmy6 | Nov 29 | Steady +3.5% |
| Warrior Cats: Lake Territory (9881334755) | 68 | 120 / 159 | 1.52K Oct 19 | Mar 14, 2026 | 2.18M | 98% (23,856) | 64,187 | Roleplay & Avatar Sim | WarriorCatsRP, user (p) | Dec 8 | Falling -10% |
| Aurenvale (5383076404) | 11 | 35 / 35 | 198 Oct 2 | Dec 9, 2023 | 6.19M | 82% (10,979) | 66,807 | Roleplay & Avatar Sim | Aurenvale, group | Dec 9 (seasonal updates Oct 2, Dec 2) | Steady +2.2% |
| Streamlined (659118871) | 43 | 79 / 51 | 397 Dec 6 | May 17, 2018 | 4.45M | 93% (21,538) | 88,262 | Simulation | Streamlined, group | Dec 13 | Steady +4.0% |
| Village Survival (10770688503) | see 1B (the page says free; the chart lists "Village Survival TESTING") | | | | | | | | | | |

### Inferences
- Top Rated is effectively a like-ratio chart, not a player-count chart. All 35 are at 97 to 99%, with 340k to 2.7M votes. At chart time, 21 of 35 had fewer than 1,000 players: Missiles vs Cities, FLASHPOINT, Jule's RNG, Container RNG, Pickaxe Tycoon, My Giant Sandwich, Break your Bones, My Wood Farm, Catch And Tame!, +1 Drain, Build A Ring Farm, Haze Seas, Capybara Evolution, Oil Empire, SpongeBob TD, Blue Heater 2, Greedy Growers, Dungeon Hunters, Craft Food, Sell Ores and Build Your Backrooms. (Inferred from the 1A table.)
- Top Rated by genre (my count from the genre field): 22 Simulation, 6 RPG, 2 Strategy, 1 Action, 1 Survival, plus 3 with no genre listed (Basketball: Zero, +1 Speed Monkey Escape, SpongeBob TD). By owner: at least 28 of 35 link to a user-type (p) page rather than a group. (Inferred tally.)
- Top Revisited mixes mega-games with small niche communities: After The Flash at 209 CCU, NovelAI 166, BABYMONSTER 158, Cloud City 370, Tower Creator 367, CANDELA 358 and Village Survival 302. Revisit rank does not need a high rating; ratings on this chart run 75 to 97%. (Inferred.)
- Fun with Friends is a chart of brand-new games. 25 of 35 were created in October or November 2026, and 2 more in July and September 2026. Survival, Adventure and Party & Casual make up about 29 of 35. Ratings are noticeably lower, 75 to 98% with many in the 80s. (Inferred tally from 1C.)
- Owner concentration: one `p` owner page (p10751598093-ben) is linked from both Anime Pixel Legends (1.1M CCU) and Steal An Egg (455k). One page (p151239872-rag) covers both Deepwoken and Rogue Lineage. That suggests a few owners run several chart games. (Inferred; the studio pages could not be opened to confirm.)

### Gaps
- Not profiled from game pages, because of the fetch budget and because they sit far outside a 500 to 1k CCU target: Dandy's World, Anime Adventures, Fisch, Adopt Me!, Forsaken, Jujutsu Shenanigans, Blox Fruits, Brookhaven RP, RIVALS, 99 Nights in the Forest, Murder Mystery 2, Bee Swarm Simulator, Fish It!, Pet Simulator 99!, Toilet Tower Defense, Steal a Brainrot, Steal an Anime Pack, The Strongest Battlegrounds, Evade, Anime Crusaders X, Sol's RNG x Ado, Violence District, Catalog Avatar Creator, Build a Bakery, Native Southerner, Dress To Impress. Only their chart-row data is available here.
- Top Paid Access games not profiled. Page fetch failed: Lethal Force and Edenville (server_error), VOXEL DESTRUCT 2 (client_error). Not attempted because of budget, all under 130 CCU at chart time: Bikelife Miami 3, Project Wheelie, Nowhere Railways, AdrenaLane, Landing Experiments, Formula Velocity, Convince the CRAZY Idol, Equistride, Bounty, Deliver Packages!, Siren's Wake, Chat with AI Emiko!, Wheelie Road, EdgeWorks, Equestria Vale, Dune Drivers.
- Basketball: Zero's game page was only available as an Oct 16, 2026 stored copy, so treat it as stale. Several Fun with Friends pages were stored copies 1 to 3 weeks old (13 Days to Escape Nov 23; Scary Shawarma Kiosk Nov 29; Do Not Stop., Dead Rails Dec 2; Find The Anomaly, Clean The Bugs Dec 3; 100 Miles Down the River Dec 5).
- Studio pages (/studio/p...) could not be opened, so team size, solo vs studio and the owner's other games are unverified, except Busterbrown17 (u page: 2 games, Bro Vs Bro and Conquer The Universe).
- I read /updates.md for only one game (Capybara Evolution). Elsewhere, cadence comes from the game page's "updates usually come out" line and its short list of recent updates.
- Core loops are unverified for every game except GloryBound and Basketball: Zero.

## Key question 2: How chart contents change by device (phone, computer, console, tablet) and by country

### Takeaway
I could not get device or country chart views from roterminal.co within the constraints. The website's chart pages ignore `?country=&device=`, and country-prefixed slugs fail. Device and country filters are documented only on the `/api/v1` endpoints, and the one call I tried to an `/api/v1/charts/...` URL was blocked by this session's permission system. So the per-device comparison of Top Trending, Up-and-Coming and Top Earning, and the list of games that appear on only one device type, were **not produced**.

### Cited Findings
- The charts index says the charts are "tracked daily by RoTerminal across 60 countries and 7 device types". It lists 9 charts: top-earning, top-trending, up-and-coming, most-popular, top-revisited, fun-with-friends, top-playing-now, top-rated, top-paid-access. It names no device types and gives no URL pattern for filters. [Source](https://roterminal.co/charts.md) (3:40 PM ET Dec 16, 2026)
- The API chart-placements endpoint `GET https://roterminal.co/api/v1/games/{game}/charts` takes `country` (two letters such as JP, BR, US, or a country name) and `device`, default `all`, with allowed values `all`, `computer`, `phone`, `entry_phone`, `tablet`, `entry_tablet`, `console`, `vr`. Quote: "`phone` and `tablet` are Roblox's Standard Phone and Tablet" and "`entry_phone` and `entry_tablet` its Entry-level ones". That is 7 device types plus `all`. The example request uses a Bearer API key. [Source](https://roterminal.co/docs/api/games-charts.md)
- The charts-list API doc shows device IDs "all", "computer", "phone" and country codes "US", "BR", "ID" in its example, and says there are 60 countries. The full lists are elided. [Source](https://roterminal.co/docs/api/charts-list.md)
- The CLI syntax is `roterminal charts [<chart>] [--country <cc>] [--device <d>]`, and a country chart is named with a prefix, e.g. `charts jp-up-and-coming`. [Source](https://roterminal.co/llms-full.txt)
- Website behaviour tested:
  - `https://roterminal.co/charts/top-trending.md?country=US&device=phone` returned the worldwide chart, labelled "All Locations, All Devices" (2:57 AM ET Dec 17, 2026), so the parameters are ignored. [Source](https://roterminal.co/charts/top-trending.md?country=US&device=phone)
  - `https://roterminal.co/charts/us-top-trending.md` and `https://roterminal.co/charts/jp-up-and-coming.md` both failed with client_error.
  - The HTML chart page has no country or device selector; "All Locations, All Devices" is static text. [Source](https://roterminal.co/charts/top-trending) (stored Dec 12, 2026)
  - `https://roterminal.co/charts/top-rated?game=10209534490` shows no per-country or per-device placements. [Source](https://roterminal.co/charts/top-rated?game=10209534490)
- API rate tiers: no key gives 50 calls a day and 10 game histories a day per IP; Free 500 a day; Pro 2,000; Studio 5,000; Business 20,000. [Source](https://roterminal.co/llms-full.txt)
- For context, the worldwide all-device versions of the three charts named in the brief were read: Top Trending (2:57 AM ET Dec 17, 2026), Up-and-Coming (8:36 AM ET Dec 15, 2026) and Top Earning (8:01 AM ET Dec 12, 2026). Their tables are in the raw fetch results. Up-and-Coming is almost entirely games created in November and December 2026 holding 1k to 230k CCU, e.g. TROLL Hug Stairs 6,517, Perfect Driveway 3,148, GOOF 4,556, Clean The Ice 980, Steal an Egg Everything Is Free 1,080. [Source](https://roterminal.co/charts/up-and-coming.md); [Source](https://roterminal.co/charts/top-earning.md); [Source](https://roterminal.co/charts/top-trending.md?country=US&device=phone)

### Inferences
- The only way to see device and country chart views on roterminal.co appears to be the API, keyed or limited no-key, or the logged-in web app. A follow-up with the user's permission (or Daniel's own free API key) could pull `device=phone|computer|console|tablet` and `country=US` for top-trending, up-and-coming and top-earning in 12 calls, well inside the free 50 a day. (Inferred.)
- Since Daniel prioritizes phone, note that Roblox splits phones into "Standard" and "Entry-level". A device-specific analysis should compare `phone` vs `entry_phone` too, not only phone vs computer. (Inferred from the parameter list.)

### Gaps
- No device-level or country-level chart data at all; I have no list of games that appear only on one device type. Reason: website pages do not expose the filters; the `/api/v1` chart call was denied by the session's permission system; and the brief barred paid API calls and other routes.
- The full list of the 60 country codes is not shown in the free docs.

## Key question 3: Which genres and loops earn retention (Top Revisited, Top Rated) versus pure spikes

### Takeaway
The steadiest games, with 7-day average close to 30-day average and a modest peak-to-average ratio, are progression simulations and RPGs with long sessions and weekly or faster updates. Examples: Rebirth Champions: Ultimate, Run a Restaurant!, Garden Tower Defense, Forest Market, Azure Latch, FLASHPOINT, Haze Seas, Rogue Lineage, +1 DMG Per Revive. The biggest spikes are novelty co-op, horror and obby games, and gimmick anime or TD launches, that lost 85 to 99% from their peak within 1 to 2 months. Examples: DONT SPLASH, PINKIE PROMISE, Sweep The Moon, Anime Dice, Vanguards, SpongeBob TD.

### Cited Findings
Steady holders (7-day avg roughly equal to 30-day avg), from game pages read Dec 17, 2026:
- Rebirth Champions: Ultimate: avg 5,762 (7d) vs 5,622 (30d), peak only 8.58K, ~73-minute average visit, counting up to "Update 91". [Source](https://roterminal.co/g/7178032757.md)
- Run a Restaurant!: 3,126 vs 3,209, peak 11.9K Oct 4, ~19 min, Saturday updates. [Source](https://roterminal.co/g/9970645639.md)
- Garden Tower Defense: 6,449 vs 6,052, Saturday updates. [Source](https://roterminal.co/g/7703614594.md)
- Forest Market: 4,136 vs 4,019, ~118-minute average visit, #4 of 11 Social games. [Source](https://roterminal.co/g/10371156562.md)
- Azure Latch: 9,172 vs 8,861, ~18 min. [Source](https://roterminal.co/g/6945584306.md)
- FLASHPOINT: 899 vs 894, created Jun 2023, Saturday updates, 3.2M favorites. [Source](https://roterminal.co/g/4785982047.md)
- Rogue Lineage: 792 vs 817, created 2019, paid access. [Source](https://roterminal.co/g/1087859240.md)
- +1 DMG Per Revive: 860 vs 886, Friday updates. [Source](https://roterminal.co/g/10171934713.md)
- Build Your Backrooms: 732 vs 853, created Jun 2026. [Source](https://roterminal.co/g/10376944238.md)
- Grave/Digger: 1,184 vs 1,216. [Source](https://roterminal.co/g/6190071862.md)
- Pickaxe Tycoon: 459 vs 409, with no update since Jul 23, 2026. [Source](https://roterminal.co/g/10081194651.md)
- 3008: 10,118 vs 10,506, created 2019. [Source](https://roterminal.co/g/1000233041.md)

Spike-and-fade cases (peak vs now), from game pages read Dec 17, 2026:
- DONT SPLASH: peak 167K Nov 1, 2026, now 7,331, 30-day average 16,649, ~7-minute visits, created Oct 17, 2026. [Source](https://roterminal.co/g/10771421858.md)
- Anime Dice: peak 103K Oct 25, 2026, now 841; 7-day average 1,612 vs 30-day 7,340; down 60% week over week. [Source](https://roterminal.co/g/10708913337.md)
- Vanguards: Embers of Justice: peak 84.5K Oct 12, 2026, now 820; 7-day 1,207 vs 30-day 5,573. [Source](https://roterminal.co/g/5578556129.md)
- PINKIE PROMISE: peak 74K Nov 23, now 2,749. [Source](https://roterminal.co/g/10769634720.md)
- Sweep The Moon: peak 53.3K Nov 8, now 2,915. [Source](https://roterminal.co/g/10772543706)
- Steal a Superpower!: peak 48.4K Nov 14, now 1,341. [Source](https://roterminal.co/g/10770228857.md)
- SpongeBob Tower Defense: peak 30.4K Oct 16, now 229, down 69% on the week. [Source](https://roterminal.co/g/6594435384.md)
- MOUSE: peak 36.1K Nov 15, now 3,947. [Source](https://roterminal.co/g/10769420234.md)
- Button Battles: peak 17.1K Dec 5, now 1,439, down 38%. [Source](https://roterminal.co/g/10771111717.md)

Update frequency on Top Revisited. Many revisit-chart games published several updates in the 5 days before Dec 17: Sakura Stand 10 listed with 3 in 2 days; UNTITLED RPG GAME 10; Raycity RB 9; Critical Tower Defense 8; Bewitched 6; BEAR 6; Outcome Memories 6; CANDELA 4; After The Flash 3. [Sources: game pages in 1B, e.g. Sakura Stand, UNTITLED RPG GAME, Critical TD]

Session-length extremes from the pages: Forest Market ~118 min, Rebirth Champions ~73, Anime Pixel Legends ~64, Button Battles ~42, Anime Dimensions ~32, Bloodlines ~30, Survive Overnight ~29 (long). DON'T BRAKE ~3, BIG BAD WOLF ~6, Do Not Stop. ~6, Bibi & Didi Obby ~6, Garden TD ~6, DONT SPLASH ~7 (short). [Sources: respective game pages above]

### Inferences
- A practical "spike index" is listed peak divided by 30-day average. Steady games sit around 1.5 to 5: Rebirth Champions 1.5, Run a Restaurant 3.7, Chicken Farm 4.6, Garden TD 5.1, FLASHPOINT 6.2 (its peak was a single Oct 3 day). Fading spikes sit at 10 to 25: DONT SPLASH ~10, Anime Dice ~14, Vanguards ~15, SpongeBob TD ~24. Watch for 7-day average falling well below 30-day average. (Inferred arithmetic from cited figures.)
- Many listed peaks fall on Oct 3, 2026: Chicken Farm, Missiles vs Cities, FLASHPOINT, +1 Speed Monkey Escape, My Giant Sandwich, Sell Ores, Basketball: Zero, RUNAWAYS, Combined Arms, Anime Card Battles: Rebirth, Steal An Egg. That suggests a platform-wide traffic event or a data artifact on that date, so those peaks should not be read as game-specific. (Inferred.)
- For a 500 to 1k CCU target, the closest comparables found are FLASHPOINT (~900 steady, user-owned, weekly Saturday updates, 98% rating), Rogue Lineage (~800, paid), +1 DMG Per Revive (~870, Friday updates), Anime Card Battles: Rebirth (~877), Build Your Backrooms (~730 to 850), Haze Seas (~550 to 660), SOUTH $1DE (~590 to 650), Merge Shop (~1,100 to 1,300, falling), Bewitched (~1,158 7-day), Critical TD (1,331 7-day, breaking out), CANDELA (~741) and Fallen Survival (~1,075 to 1,216, paid). They are mostly RPG or progression simulation, 5 months to 7 years old. (Inferred grouping.)
- Retention correlates with frequent updates (weekly or multiple per week) and long sessions more than with genre labels. The high-rated incremental "+1 per click" or farm games (My Wood Farm, Build A Ring Farm, My Giant Sandwich) hold 50 to 160 CCU despite 99% ratings and millions of favorites, so a high like ratio alone does not deliver 500+. (Inferred.)

### Gaps
- Core loops are unverified, so I cannot tie retention to specific loop mechanics from roterminal.co pages alone.
- roterminal.co gives no retention metric (D1/D7). "Top Revisited" ranking logic is not documented on the page beyond "Players come back the most".

## Key question 4: What Top Paid Access games charge and how many players they hold

### Takeaway
Paid-access games are a thin market. On Dec 12, 2026 only 7 of the 35 held 200 or more players: Bloodlines 5,952, Deepwoken 3,720, Fallen Survival 2,136, Project Flight 792, Rogue Lineage 595, After The Flash 489, VOXEL DESTRUCT 2 271. 19 held under 130, and the bottom 6 held 0 to 6. roterminal.co does not show prices. Third-party articles from 2021 to 2024 give Deepwoken 400 Robux and Rogue Lineage 200 Robux, but these may be out of date.

### Cited Findings
- Chart CCU for all 35 as listed in 1E. [Source](https://roterminal.co/charts/top-paid-access.md) (12:30 PM ET Dec 12, 2026)
- The chart has no price column; none of the 16 game pages read shows a price field. [Source](https://roterminal.co/charts/top-paid-access.md); e.g. [Bloodlines page](https://roterminal.co/g/1946714362)
- Steady paid holders: Bloodlines 7-day 3,968 / 30-day 4,356, ~30-minute visits, 82% rating [source](https://roterminal.co/g/1946714362); Deepwoken 2,775 / 3,268 [source](https://roterminal.co/g/1359573625.md); Fallen Survival 1,075 / 1,216 [source](https://roterminal.co/g/3747388906.md); Rogue Lineage 792 / 817 [source](https://roterminal.co/g/1087859240.md); Project Flight 459 / 558 [source](https://roterminal.co/g/2350840700).
- Paid-access genres: hardcore RPG (Bloodlines, Deepwoken, Rogue Lineage, Eternal); sim and vehicle (Project Flight, Baltic Bus Simulator, Streamlined, Combined Arms, racing and bike titles); roleplay communities (FIRE & EMS: Berkshire, Warrior Cats: Lake Territory, Aurenvale, equestrian titles); and many "Early Access" or "TESTING" builds (Baltic Bus, VOXEL DESTRUCT 2, Nowhere Railways, Formula Velocity, Village Survival TESTING). [Sources: chart and game pages in 1E]
- Paid games' ratings run 82 to 98%. Several have tiny vote counts: IRONCLAD 547 votes, FIRE & EMS 960, Eternal 1,587. [Sources: game pages in 1E]
- Price, third-party: "Deepwoken ... coming in at just 400 Robux, which is around five bucks" (published Dec 20, 2021, updated Jan 15, 2024). [Source](https://www.gfinityesports.com/roblox/is-deepwoken-free-2023-guides-codes-and-more)
- Price, third-party: Rogue Lineage "200 Robux", Deepwoken "400 Robux", and several smaller paid titles at 25 to 35 Robux (published Feb 14, 2021, updated May 15, 2024). [Source](https://www.thegamer.com/roblox-best-paid-access-games-robux-worth-it/)

### Inferences
- Paid access works as a revenue model for long-lived hardcore communities that already have demand (Deepwoken, Rogue Lineage and Bloodlines all date from 2019 to 2020). It also works as a beta or early-access gate, but there it holds tens of players, not hundreds. For a solo dev aiming at 500 to 1k CCU, paid access looks like a ceiling, not a growth path. (Inferred.)
- Same-owner signal: Deepwoken and Rogue Lineage share one owner page, so two of the top six paid games come from one owner. (Inferred from shared studio link.)

### Gaps
- No current (Dec 2026) Robux prices for any Top Paid Access game. roterminal.co does not show them, and I did not fetch Roblox store pages.
- 19 paid games not profiled; page fetch failures for Lethal Force, Edenville and VOXEL DESTRUCT 2.
