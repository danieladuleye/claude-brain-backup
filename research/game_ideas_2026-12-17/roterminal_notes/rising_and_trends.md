# Fastest-rising Roblox games and naming trends on roterminal.co (mid December 2026)

Method and caveats (read first):
- All data comes from roterminal.co, fetched only with WebFetch (Dec 17, 2026 session). Many answers were served from stored copies, so each page has its own timestamp. These are listed per item. "Measured" means it was read on the cited page. "Inferred" means it is my reasoning.
- Rising 24h list: page timestamp Dec 16, 2026, 2:55 AM New York time (retrieved_at 2026-12-16 07:55 UTC, stored copy). Rising 7d list: page timestamp Dec 16, 2026, 5:24 PM NY (retrieved_at 2026-12-16 22:24 UTC, stored copy). Trends: Dec 16, 2026, 10:41 AM NY (retrieved_at 2026-12-16 15:41 UTC, stored copy).
- The 24h list was captured at 2:55 AM New York time, which is mid-afternoon in Thailand and Indonesia. That likely explains why so many Thai and Indonesian games appear on it (inferred). For example, Ban Don had 441 players on its page at 3:37 PM ET but a 24h peak of 8,630 ([Ban Don page](https://roterminal.co/g/10780795358.md)).
- The ids shown are RoTerminal's ids from its /g/ links. They are not Roblox place ids. For example, the Symphony Orchestra page links to Roblox place 120009540834199 ([page](https://roterminal.co/g/10772237634.md)).
- Game pages show players now, 24h peak, peak since tracking began, favorites, like % and votes, visits, average visit length, last updated, up to 10 update timestamps (no notes), and sometimes badges, a 7-day daily average and week-over-week change. **No game page I read had a gameplay description.** So every core loop below is "loop unverified" unless badge names point to one, and those cases are marked inferred.
- `/g/{id}/updates.md` for Jazz Band Simulator listed no individual updates or notes ([updates page](https://roterminal.co/g/10779613180/updates.md), as of 3 AM ET Dec 17). So I did not fetch updates pages for the other games. The update counts and date ranges come from each game page's Updates section, which is capped at 10 entries.
- Not fetched or failed: game pages for Save the Krusty Krab (client_error) and about 38 others not attempted (marked "page not fetched"). Every studio page whose URL starts with `/studio/p...` failed with client_error (stellar, life-blox, wildes, bugtrainerjed, aden). One fetch hit the fetch service's shared rate limit. That limit belongs to the fetch service, not the site.
- Several WebFetch answers said the page "contained formatting instructions." The quoted text matched my own extraction prompt or the fetch tool's own wrapper text, so I took it as a tool artifact. I followed nothing from any page.
- Fav/1k means favorites per 1,000 visits, computed from the two figures on each page (inferred metric, using measured inputs).

## Q1. Every game on the Rising 24h and 7d lists: profile and classification

### Takeaway
The 100 slots hold 92 unique games. About 70 are under 60 days old. Players are concentrating in a few lanes: Thai and Indonesian local-life sims, physics and ragdoll sandboxes, horror/anomaly survival, "build/roll an army", music and job sims, and engine/vehicle sims. Among new games, the steadiest climbers pair a high like rate (above 88%) with long sessions (15 min or more) and keep updating, for example Feed a Million People, Musket Defender, Roll A Tiny Army, SUWANA, Village Incremental, Pull a Potato and Build an Army!. The clearest spikes either sit well below a recent peak or combine low like % with short sessions: CALAMITY EA, +1 Build a Queen, Bomb Soccer Goalie!, Realistic Ragdoll Elevator, Advanced Engine Simulator, and obby but you shrink every stage.

### Cited Findings

Classification key (inferred): **climber** = new game at or near its peak, like rate 80% or higher, steady 7-day growth or many updates. **spike** = big jump with players far below a recent peak, or low like %, short sessions or low fav/1k. **rebound** = a game made more than about 90 days ago climbing back.

#### Rising 24h ([source](https://roterminal.co/rising.md), Dec 16 2:55 AM NY). Columns: name | id | now vs 24h earlier | change | genre | made | studio (all measured from the list)

| # | Game | id | Now / earlier | Chg | Genre | Made | Studio |
|---|---|---|---|---|---|---|---|
| 1 | Save the Krusty Krab | 10768625767 | 5,696 / 416 | +1269% | Survival | Oct 9, 2026 | Krabby Krew |
| 2 | Survive Your Drawing in Area 51 | 10781922682 | 4,710 / 508 | +827% | Survival | Dec 9, 2026 | Frostquill |
| 3 | KPop Demon Hunters | 9303771057 | 3,073 / 382 | +704% | Action | Dec 5, 2025 | Netflix x Twin Atlas |
| 4 | Siren Head: INVASION | 10781159079 | 4,202 / 626 | +571% | Action | Dec 4, 2026 | Dark x Clofe |
| 5 | Save Army and Defend | 10778812042 | 2,952 / 949 | +211% | Survival | Nov 24, 2026 | Pure Stream |
| 6 | Ban Don | 10780795358 | 5,918 / 1,952 | +203% | Simulation | Dec 3, 2026 | Gakcool |
| 7 | River Hunter | 10774769300 | 14,860 / 5,087 | +192% | Adventure | Nov 15, 2026 | Mitangsuangchin |
| 8 | Baan Din Dee | 10776654694 | 5,103 / 1,910 | +167% | Simulation | Nov 14, 2026 | KURAMSHOP28 |
| 9 | SUWANA | 10776601124 | 9,902 / 4,067 | +143% | Action | Nov 14, 2026 | SUWANA |
| 10 | Build Your WaterPark | 10778517716 | 4,246 / 1,803 | +135% | Simulation | Nov 22, 2026 | anton25131 |
| 11 | Jazz Band Simulator | 10779613180 | 3,822 / 1,631 | +134% | Entertainment | Nov 28, 2026 | gumballsnakeman |
| 12 | Gyeonil School | 10597249359 | 5,092 / 2,233 | +128% | Action | Jul 30, 2026 | ARKVERSE-studio |
| 13 | Shinobi Origins | 10773435967 | 2,529 / 1,110 | +128% | RPG | Oct 27, 2026 | Anime Core Studio |
| 14 | Realistic Ragdoll Elevator | 10779180032 | 4,036 / 1,780 | +127% | Simulation | Dec 7, 2026 | 67 CCU PRETTY PLEASE |
| 15 | Would You Rather: Glow Up Tower | 10781140455 | 3,057 / 1,354 | +126% | Obby & Platformer | Dec 8, 2026 | Tower Analytics |
| 16 | Feed a Million People | 10779812821 | 4,149 / 1,935 | +114% | Simulation | Nov 29, 2026 | Carousel Games |
| 17 | The Last Train | 10778675848 | 4,827 / 2,273 | +112% | Adventure | Nov 23, 2026 | TRAINWRECK COWBOYS |
| 18 | MAHANAKHON RACING | 10771935715 | 3,409 / 1,624 | +110% | Simulation | Oct 19, 2026 | MAHANAKHON RACING |
| 19 | Be a teacher! | 10781957975 | 2,601 / 1,252 | +108% | Simulation | Dec 6, 2026 | Vast Studios! |
| 20 | Proof: Cryptid Cam | 10773557013 | 2,563 / 1,235 | +108% | Survival | Oct 28, 2026 | LittleB Studio |
| 21 | tunnel war | 10777924598 | 2,802 / 1,412 | +98% | Shooter | Nov 19, 2026 | SheriffTaco |
| 22 | Bike Engine | 10780711325 | 11,849 / 6,004 | +97% | Simulation | Dec 3, 2026 | BikeNG |
| 23 | Crash Course Laboratory | 10775042641 | 2,364 / 1,219 | +94% | Sports & Racing | Nov 6, 2026 | Quad Damage Studios |
| 24 | Realistic Hand RP Without VR | 2754593977 | 2,672 / 1,399 | +91% | Simulation | Jul 18, 2021 | Blox Universe |
| 25 | CASER - Open Cases & Upgrade Your Skins! | 10764840185 | 2,842 / 1,496 | +90% | Simulation | Sep 2, 2026 | GLY Studios |
| 26 | portal tag | 10776217266 | 4,020 / 2,157 | +86% | Action | Nov 12, 2026 | USHER OF A NEW ERA STUDIOS |
| 27 | The Pran | 10775368313 | 6,627 / 3,635 | +82% | Survival | Nov 8, 2026 | E-San Studio |
| 28 | Zoo Builder Tycoon | 10455280395 | 3,532 / 1,983 | +78% | Simulation | Jul 5, 2026 | kongedragen1 |
| 29 | Phonk Admin Grab Tower | 10775452438 | 4,471 / 2,530 | +77% | Obby & Platformer | Nov 8, 2026 | Towers Perchance |
| 30 | Tukang Parkir Simulator | 10778275078 | 8,411 / 4,966 | +69% | Simulation | Nov 21, 2026 | Arifido |
| 31 | Juragan Kosan | 10778968252 | 2,721 / 1,675 | +62% | Simulation | Nov 25, 2026 | Nacong Studios |
| 32 | Symphony Orchestra Simulator | 10772237634 | 4,375 / 2,714 | +61% | Action | Oct 21, 2026 | merpug01 |
| 33 | Anime Guardians X / Time Chamber | 5912620016 | 2,466 / 1,535 | +61% | Strategy | Apr 25, 2024 | Zero Developer Studio |
| 34 | +1 Speed Keyboard For Eggs | 10766775543 | 2,738 / 1,739 | +57% | Simulation | Sep 17, 2026 | Studios Gros Melon |
| 35 | MX Game | 10787081581 | 3,707 / 2,419 | +53% | Sports & Racing | Dec 13, 2026 | cute cats fan club |
| 36 | Saimai Town | 10780708770 | 4,472 / 2,935 | +52% | Action | Dec 3, 2026 | SAIMAI TEAM |
| 37 | Pump Lot Anomaly | 10772011031 | 7,754 / 5,123 | +51% | Survival | Oct 19, 2026 | queue966 |
| 38 | Grimwilds | 9926275858 | 5,595 / 3,715 | +51% | RPG | Mar 22, 2026 | Goated Industries |
| 39 | Bomb Soccer Goalie! | 10777620294 | 2,560 / 1,710 | +50% | Sports & Racing | Nov 18, 2026 | Goalies Only |
| 40 | Sneaky Thief | 10774788635 | 3,448 / 2,317 | +49% | Simulation | Nov 5, 2026 | Hidden Atelier |
| 41 | TEAM GRANDMA ESCAPE! (TEAMWORK OBBY) | 4998493959 | 2,802 / 1,889 | +48% | Obby & Platformer | Aug 17, 2023 | Despicable Obbies |
| 42 | Bed Battles | 10777878094 | 6,262 / 4,252 | +47% | Action | Nov 19, 2026 | BloxPixel Games |
| 43 | Steal a Brainrot | 7709344486 | 108,702 / 74,142 | +47% | Simulation | May 15, 2025 | BRAZILIAN SPYDER |
| 44 | BuildBlox | 22830173 | 4,246 / 2,900 | +46% | Utility & Other | Oct 27, 2012 | (fish-symbol name) |
| 45 | Real Physics Destruction | 10778296594 | 6,707 / 4,626 | +45% | Simulation | Nov 21, 2026 | Overbottled Studios |
| 46 | Native Southerner (Thai title) | 10775400864 | 49,027 / 34,094 | +44% | Simulation | Nov 22, 2026 | Native Southerner |
| 47 | Real Plane Damage | 10778312932 | 24,012 / 16,786 | +43% | Simulation | Nov 21, 2026 | Real Rally Racing |
| 48 | Ragdoll Spawner | 10776138104 | 2,750 / 1,950 | +41% | Simulation | Nov 12, 2026 | praygaming |
| 49 | Claws in Suits! | 10772115246 | 26,269 / 18,635 | +41% | Simulation | Oct 20, 2026 | Tha Cool Cats |
| 50 | Reverse Tower Defense | 10780237328 | 4,988 / 3,551 | +40% | Strategy | Dec 1, 2026 | Void Squad |

#### Rising 7d ([source](https://roterminal.co/rising.md?range=7d), Dec 16 5:24 PM NY). Same columns; now vs 7 days earlier

| # | Game | id | Now / earlier | Chg | Genre | Made | Studio |
|---|---|---|---|---|---|---|---|
| 1 | obby but you shrink every stage | 4227209361 | 48,590 / 635 | +7552% | Obby & Platformer | Dec 27, 2022 | Unrealith |
| 2 | Ragdoll Prison | 10780320827 | 23,587 / 653 | +3512% | Simulation | Dec 1, 2026 | Ragdoll Prison Game |
| 3 | CALAMITY EA | 10787103821 | 5,222 / 145 | +3501% | RPG | Dec 13, 2026 | Sushi Deluxe Studios |
| 4 | Mulberry County Horror | 9297902951 | 9,538 / 384 | +2384% | Adventure | Dec 4, 2025 | Jackool Studios |
| 5 | Bomb Soccer Goalie! | 10777620294 | 5,167 / 312 | +1556% | Sports & Racing | Nov 18, 2026 | Goalies Only |
| 6 | Bike Engine | 10780711325 | 18,866 / 1,147 | +1545% | Simulation | Dec 3, 2026 | BikeNG |
| 7 | Voxel Building Sandbox | 10779549999 | 4,560 / 300 | +1420% | Simulation | Nov 28, 2026 | Build Interactive |
| 8 | Sakura Stand | 3256689155 | 4,775 / 330 | +1347% | RPG | Jan 14, 2022 | Sakura Society |
| 9 | Make a Story! | 10780718533 | 8,238 / 588 | +1301% | Adventure | Dec 3, 2026 | Make a Story! |
| 10 | Pull a Potato | 10775666172 | 3,814 / 317 | +1103% | Simulation | Nov 10, 2026 | ErEr Games |
| 11 | My Sushi Factory | 10778841837 | 4,006 / 350 | +1045% | Simulation | Nov 27, 2026 | how i become a millionaire in 30 days |
| 12 | Grow a Fruit to Fight! | 10771123244 | 5,533 / 500 | +1007% | Simulation | Oct 15, 2026 | Mazur games |
| 13 | +1 Upgrade Per Kill PVP | 10779881666 | 3,945 / 415 | +851% | Action | Nov 29, 2026 | Blockiest Studios |
| 14 | Animon | 9936837729 | 5,325 / 590 | +803% | RPG | Mar 25, 2026 | Mt. Mon |
| 15 | Half Blade | 10779723683 | 7,495 / 880 | +752% | Action | Nov 29, 2026 | And A Head! |
| 16 | Kamehameha Simulator | 2310818804 | 5,301 / 642 | +726% | Action | Jan 19, 2021 | SPACEDUDZ |
| 17 | Build Your Anime Team | 10775800555 | 2,853 / 354 | +706% | Party & Casual | Nov 10, 2026 | Eternal Sovereign |
| 18 | +1 Build a Queen | 10779765335 | 4,906 / 620 | +691% | Simulation | Nov 29, 2026 | Ego Playworks |
| 19 | Build an Army! | 10777341527 | 3,877 / 549 | +606% | Simulation | Nov 17, 2026 | Build the strongest Military |
| 20 | portal tag | 10776217266 | 8,214 / 1,169 | +603% | Action | Nov 12, 2026 | USHER OF A NEW ERA STUDIOS |
| 21 | Jump Showdown | 6275120808 | 7,060 / 1,040 | +579% | Action | Jul 16, 2024 | Jimpee's Cabin |
| 22 | Name, City, Animal (Arabic title) | 10779767290 | 4,572 / 696 | +557% | Party & Casual | Nov 29, 2026 | RobloxTime. |
| 23 | Ragdoll Restaurant | 10779094138 | 10,592 / 1,716 | +517% | Simulation | Nov 29, 2026 | DELTA |
| 24 | Musket Defender | 10778151187 | 7,008 / 1,169 | +499% | Simulation | Nov 21, 2026 | DubDevs |
| 25 | Fish Evolve | 10775510971 | 7,026 / 1,184 | +493% | Survival | Nov 9, 2026 | AlvaroWarrior |
| 26 | Jazz Band Simulator | 10779613180 | 6,885 / 1,237 | +457% | Entertainment | Nov 28, 2026 | gumballsnakeman |
| 27 | Crash Course Laboratory | 10775042641 | 4,690 / 885 | +430% | Sports & Racing | Nov 6, 2026 | Quad Damage Studios |
| 28 | Project Intercept | 10773183245 | 4,068 / 798 | +410% | Action | Oct 26, 2026 | WeMakeGame! |
| 29 | Advanced Engine Simulator | 10779609311 | 10,834 / 2,151 | +404% | Simulation | Nov 28, 2026 | puels |
| 30 | Santa's Little Helper | 10779392528 | 5,619 / 1,149 | +389% | Simulation | Nov 27, 2026 | Santa's little helper |
| 31 | Moped Drag | 10291735332 | 3,258 / 677 | +381% | Simulation | Jun 8, 2026 | rxdgarageX |
| 32 | Sneaky Thief | 10774788635 | 9,218 / 2,101 | +339% | Simulation | Nov 5, 2026 | Hidden Atelier |
| 33 | Assassin for Animals | 10776756889 | 2,788 / 648 | +330% | Simulation | Nov 14, 2026 | +1 Games Club |
| 34 | Village Incremental | 10775824081 | 3,737 / 888 | +321% | Simulation | Nov 10, 2026 | Polys Inc. |
| 35 | Bed Battles | 10777878094 | 6,595 / 1,580 | +317% | Action | Nov 19, 2026 | BloxPixel Games |
| 36 | Peroxide | 3419284255 | 3,620 / 911 | +297% | RPG | Mar 13, 2022 | [Peroxide] |
| 37 | Jurassic Blocky | 4130569984 | 4,287 / 1,114 | +285% | Action | Nov 24, 2022 | Jurassic Blocky |
| 38 | One Block Horrors But Gun | 10781071412 | 9,463 / 2,465 | +284% | Survival | Dec 5, 2026 | Sillycool Studios |
| 39 | VORAX Tentacle Monster Playground | 10777489131 | 3,172 / 846 | +275% | Simulation | Nov 18, 2026 | dthrbx |
| 40 | Do Not Fart. | 10772560459 | 5,777 / 1,545 | +274% | Survival | Oct 23, 2026 | El Psy Kongrooo |
| 41 | Roll A Tiny Army | 10775558664 | 2,961 / 829 | +257% | Simulation | Nov 9, 2026 | WildByte Interactive Studios |
| 42 | Real Plane Damage | 10778312932 | 19,181 / 5,414 | +254% | Simulation | Nov 21, 2026 | Real Rally Racing |
| 43 | Anime Pixel Defense | 10776693015 | 19,750 / 5,762 | +243% | Strategy | Nov 14, 2026 | Piggies in a Pod |
| 44 | Tame A CatBoy! | 10778389839 | 5,946 / 1,766 | +237% | Simulation | Nov 22, 2026 | SweetMochi |
| 45 | Hide To Hatch | 10778590053 | 2,741 / 827 | +231% | Simulation | Nov 22, 2026 | churubustusplays |
| 46 | Ragdoll Tycoon | 10777266754 | 5,356 / 1,639 | +227% | Simulation | Nov 16, 2026 | LIFE IS A HIGHWAY STUDIOS |
| 47 | Build Your Friends! | 10771081301 | 2,664 / 849 | +214% | Party & Casual | Oct 15, 2026 | Alert Fun Club |
| 48 | For Glory (Ragdoll Gladiators) | 10778957500 | 3,371 / 1,101 | +206% | Action | Nov 25, 2026 | Performative Turtles |
| 49 | Universal Tower Defense Z | 7488190691 | 2,686 / 896 | +200% | Strategy | Apr 4, 2025 | Universal Tower Defense [UTD] |
| 50 | 13 Days to Escape | 10769941703 | 17,334 / 6,300 | +175% | Survival | Oct 16, 2026 | RoDark Studios |

#### Game-page profiles (measured from each /g/{id}.md page; timestamp per row; Fav/1k computed)

Format: page time (ET) | now | 24h peak | peak since tracking | favorites | like % (votes) | visits | avg visit | updates shown | badges | Fav/1k | loop | class (inferred)

- **Survive Your Drawing in Area 51** ([page](https://roterminal.co/g/10781922682.md), Dec 16 3:36 PM, retrieved 2026-12-16 20:36 UTC stored): 9,693 | 10,040 | 10K on Dec 16 | 3,043 | 79% (1,119) | 939,566 | ~13 min | 10, Dec 12 to Dec 16 | Into the Bunker, It's Alive!, Monster Hunter, Scribble Strikes, Gear Up, Lights Out | 3.2 | loop unverified (badges and title suggest you draw a creature that comes alive in an Area 51 bunker, inferred) | **climber (8 days old, at peak), with spike risk from low fav/1k**
- **Siren Head: INVASION** ([page](https://roterminal.co/g/10781159079.md), Dec 16 3:37 PM, stored): 5,509 | 8,724 | 8.72K Dec 16 | 65,725 | 82% (586) | 901,638 | ~15 min | 10, Dec 11 to Dec 16 | First Siren, Siren Silenced, Become The Monster, Made It To Sunrise, Siren Slayer | 72.9 | loop unverified (badges suggest survive the night against Siren Head or play as the monster, inferred) | **climber**
- **Save Army and Defend** ([page](https://roterminal.co/g/10778812042.md), Dec 17 2:58 AM, live): 4,414 | 5,086 | 5.09K Dec 16 | 37,884 | 75% (475) | 656,227 | ~18 min | 2, Dec 13 to Dec 15 | none | 57.7 | loop unverified | **climber**
- **Ban Don** ([page](https://roterminal.co/g/10780795358.md), Dec 16 3:37 PM, stored): 441 (US daytime) | 8,630 | 8.63K Dec 16 | 1,515 | 94% (347) | 1,023,050 | ~16 min | 10, Dec 13 to 16 | none | 1.5 | loop unverified | **climber (Thai-hours game, huge daily swing)**
- **River Hunter** ([page](https://roterminal.co/g/10774769300.md), Dec 17 2:58 AM, live): 4,570 | 17,955 | 33.8K on Dec 4 | 11,942 | 90% (5,949) | 19,838,770 | ~23 min | 10, Dec 12 to Dec 16 | none | 0.6 | loop unverified | **past peak. The 24h gain is the daily cycle; the 24h peak is about half the Dec 4 peak (inferred decay).**
- **SUWANA** ([page](https://roterminal.co/g/10776601124.md), Dec 17 3:00 AM, live): 4,906 | 11,172 | peak Dec 16 | 6,442 | 96% (4,583) | ~1.98M | ~21 min | several beta releases Dec 11 to Dec 16 | 7-day daily average 3,121, Dec 16 at 2.5 times a usual day, +472% vs same day last week, about 85,695 new players in 24h | 3.3 | loop unverified | **climber**
- **Build Your WaterPark** ([page](https://roterminal.co/g/10778517716.md), Dec 16 3:36 PM, stored): 6,415 | 10,078 | 10.1K Dec 16 | 5,706 | 64% (2,104) | 1,445,850 | ~16 min | 10, Dec 11 to Dec 16 | Welcome !, Completed Tutorial, 10K Money, Millionaire, Billionaire | 3.9 | loop unverified (money-milestone badges suggest a tycoon, inferred) | **climber with weak rating (spike risk)**
- **Jazz Band Simulator** ([page](https://roterminal.co/g/10779613180.md), Dec 16 3:36 PM, stored): 6,151 | 8,590 | 8.59K Dec 15 | 47,938 | 92% (8,132) | 2,173,785 | ~15 min | 2, Dec 11 to Dec 12 | none | 22.1 | loop unverified | **climber**
- **Realistic Ragdoll Elevator** ([page](https://roterminal.co/g/10779180032.md), Dec 16 3:37 PM, stored): 2,137 | 4,501 | 5,349 Dec 15 | 61,483 | 57% (493) | 1,033,742 | ~12 min | 10, Dec 12 to Dec 15 | Welcome to Crane Tower; Floor 25; Floor 50; Floor 75; Floor 100 | 59.5 | loop unverified (badges suggest riding an elevator up 100 floors of a crane tower, inferred) | **spike (below peak, 57% likes)**
- **Feed a Million People** ([page](https://roterminal.co/g/10779812821.md), Dec 16 10:39 AM, stored): 7,622 | 7,622 | 7.62K Dec 16 | 12,459 | 94% (5,151) | 698,524 | ~20 min | 10, Dec 10 to Dec 15 | Welcome!, First Bowl, Soup's On | 17.8 | loop unverified (badges suggest cooking soup to feed people, inferred) | **climber**
- **The Last Train** ([page](https://roterminal.co/g/10778675848.md), Dec 16 3:36 PM, stored): 3,774 | 7,978 | 7.98K Dec 16 | 27,235 | 73% (347) | 1,190,417 | ~14 min | 8, Dec 10 to Dec 16 | All Aboard!, Halfway to Eden, Hunter Down! | 22.9 | loop unverified (badges suggest a train journey to "Eden" with a hunter threat, inferred) | **climber**
- **Be a teacher!** ([page](https://roterminal.co/g/10781957975.md), Dec 16 3:36 PM, stored): 7,324 | 9,401 | 9.4K Dec 16 | 3,122 | 88% (486) | 1,096,741 | ~9 min | 10, Dec 11 to Dec 15 | none | 2.8 | loop unverified | **climber with low fav/1k and short sessions (spike risk)**
- **tunnel war** ([page](https://roterminal.co/g/10777924598.md), Dec 16 3:37 PM, stored): 4,272 | 5,347 | 5.35K Dec 16 | 8,010 | 91% (10,826) | 1,158,218 | ~13 min | 1 (Dec 9) | none | 6.9 | loop unverified | **climber**
- **Bike Engine** ([page](https://roterminal.co/g/10780711325.md), Dec 14 5:05 PM, stored): 12,351 | 14,512 | 14.5K Dec 14 | 24,863 | 82% (2,401) | 6,462,706 | ~5 min | 10, Dec 11 to Dec 14 | none | 3.8 | loop unverified | **climber in players, but 5-minute sessions are a churn flag (inferred)**
- **Crash Course Laboratory** ([page](https://roterminal.co/g/10775042641.md), Dec 17 2:58 AM, live): 2,914 | 6,126 | 6.13K Dec 16 | 6,476 | 65% (2,038) | 2,441,358 | ~10 min | 7, Dec 11 to Dec 15 | none | 2.7 | loop unverified | **climber with weak rating**
- **Tukang Parkir Simulator** ([page](https://roterminal.co/g/10778275078.md), Dec 17 2:58 AM, live): 9,204 | 10,205 | n/a | 49,641 | 93% (534) | 1,320,701 | ~15 min | 10, latest Dec 17 1:27 AM | progression badges Jukir Resmi 246,376 earned, Kunci Pertama 83% step, Anak Buah Ucup 25%, Juragan Plaza 3.9%, Sultan Parkir 2.4%; 7-day average 1,757; Dec 16 was 5.7 times a usual day; +2,039% vs same day last week; #38 of 222 Simulation | 37.6 | loop unverified (title means "Parking Attendant Simulator"; badges move from official attendant to "plaza boss" to "parking sultan", inferred job-progression) | **climber (very early surge)**
- **Symphony Orchestra Simulator** ([page](https://roterminal.co/g/10772237634.md), Dec 4 10:47 AM, stored copy is old): 5,363 | 8,784 | n/a | 334,862 | 95% (53,070) | 17,632,866 | ~12 min | 10, Nov 28 to Dec 3 | none | 19.0 | loop unverified | **climber (established; the page is 12 days old)**
- **Pump Lot Anomaly** ([page](https://roterminal.co/g/10772011031.md), Dec 17 3:00 AM, live): 5,024 | 8,890 | 10.8K Dec 12 | 7,153 | 96% (1,232) | 3,070,306 | ~16 min | 10, Dec 14 to Dec 16 | 7-day average 4,118 | 2.3 | loop unverified | **climber, plateauing**
- **Bomb Soccer Goalie!** ([page](https://roterminal.co/g/10777620294.md), Dec 17 2:56 AM, live): 2,116 | 8,483 | 9.27K Dec 15 | 62,224 | 66% (2,822) | ~4.97M | ~5 min | 9, Dec 11 to Dec 16, latest "2v2 Upd" | "Breaking out", +1734% WoW; 90% of new players earn First Win, about 0.5% reach Legend | 12.5 | loop unverified (soccer goalkeeper with bombs, from title, inferred) | **spike (66% likes, 5-minute sessions)**
- **Sneaky Thief** ([page](https://roterminal.co/g/10774788635.md), Dec 15 3:04 PM, stored): 7,904 | 8,298 | 8.3K Dec 15 | 12,888 | 88% (3,922) | 3,088,921 | ~16 min | 5, Dec 9 to Dec 14 | Welcome Burglar, First Score, Clean Getaway, Womp Womp, Lights Out, Class Act; 7-day average 2,727 | 4.2 | loop unverified (badges suggest stealth burglary, inferred) | **climber**
- **Real Physics Destruction** ([page](https://roterminal.co/g/10778296594.md), Dec 17 live): 7,485 | 15,937 | 15.9K Dec 16 | 35,799 | 72% (2,125) | 2,669,761 | ~15 min | 10, Dec 13 to Dec 16 | First collapse, First blast, Flattened, Level 5, Half an hour, Main Road down | 13.4 | loop unverified (badges suggest a destruction sandbox with levels, inferred) | **climber**
- **Native Southerner** ([page](https://roterminal.co/g/10775400864.md), Dec 17 3:00 AM, live): 33,680 | 58,908 | 79.4K Dec 12 | 264,645 | 96% (20,681) | 33,253,903 | ~22 min | 10, Dec 14 to Dec 16 | 7-day average 37,171, +71% vs 21,703 | 8.0 | loop unverified | **climber (Thai, already far above Daniel's target band)**
- **Real Plane Damage** ([page](https://roterminal.co/g/10778312932.md), Dec 12 3:48 AM, stored): 15,435 | 16,628 | 16.6K Dec 12 | 12,930 | 87% (3,406) | 4,008,864 | ~14 min | 10, Dec 9 to Dec 12 | +1336% WoW | 3.2 | loop unverified | **climber**
- **Claws in Suits!** ([page](https://roterminal.co/g/10772115246.md), Dec 15 10:39 PM, stored): 27,732 | 27,802 | 27.8K Dec 15 | 3,530 | 99% (1,384) | 1,417,278 | ~18 min | 1 (Dec 14) | none | 2.5 | loop unverified | **climber**
- **Reverse Tower Defense** ([page](https://roterminal.co/g/10780237328.md), Dec 15 1:44 AM, stored): 3,631 | 4,098 | 4.1K Dec 14 | 4,257 | 90% (1,891) | 1,177,526 | ~11 min | 10, Dec 10 to Dec 14 | Wildheart, Dunewalker, Maestro, Puppet, Icebreaker, Speedrunner; 7-day average 1,203 | 3.6 | loop unverified (title suggests attacking a tower defense, inferred) | **climber. The studio page showed 17,356 playing at 3:01 AM ET Dec 17 ([studio](https://roterminal.co/studio/14061029-void-squad.md)), a fresh surge.**
- **obby but you shrink every stage** ([page](https://roterminal.co/g/4227209361.md), Dec 14 5:19 PM, stored): 21,479 | 30,791 | 30,791 Dec 14 | 5,947 | 62% (1,260) | 3,265,016 | ~13 min | 9, Dec 9 to Dec 14 | Stage 50, 100, 150; 7-day average 2,330; +4133% WoW | 1.8 | loop unverified (obby where the player shrinks each stage, from title, inferred) | **rebound (a 2022 game in a viral spike)**
- **Ragdoll Prison** ([page](https://roterminal.co/g/10780320827.md), Dec 11 3:31 PM, stored): 4,082 | 4,947 | 4.95K Dec 11 | 2,252 | 50% (719) | 675,190 | ~13 min | 10, Dec 9 to Dec 11 | Survived Day One, First Knockout, Made a Friend, Free at Last, First Shift, Paroled | 3.3 | loop unverified (badges suggest a ragdoll prison life loop: survive days, fight, work shifts, earn parole, inferred) | **climber in players (23,587 on the 7d list) but a 50% rating = spike risk**
- **CALAMITY EA** ([page](https://roterminal.co/g/10787103821.md), Dec 17 2:59 AM, live): 138 | 7,766 | 7.77K Dec 16 | 7,355 | 95% (3,657) | 308,426 | ~5 min | 2, Dec 13 to Dec 16 | none | 23.8 | loop unverified | **spike (an early-access launch event, inferred)**
- **Voxel Building Sandbox** ([page](https://roterminal.co/g/10779549999.md), Dec 17 2:59 AM, live): 4,902 | 6,963 | 6.96K Dec 16 | 213,926 | 61% (224) | 2,034,166 | ~17 min | 2, Dec 11 to Dec 12 | none | 105.2 | loop unverified | **climber. The very high favorites against few votes suggest a favorite-for-reward prompt (inferred).**
- **Make a Story!** ([page](https://roterminal.co/g/10780718533.md), Dec 14 5:05 PM, stored): 12,483 | 12,829 | 12.8K Dec 14 | 44,982 | 69% (7,078) | 2,896,713 | ~10 min | 8, Dec 9 to Dec 14 | Once Upon a Time (572,767 earned in a day), Between the Lines (451,071), Seal Collector, Keeper of the Light; studio shown as The Woods Company | 15.5 | loop unverified | **climber**
- **Pull a Potato** ([page](https://roterminal.co/g/10775666172.md), Dec 15 6:39 AM, stored): 3,291 | 3,334 | 3.33K Dec 15 | 24,405 | 98% (6,032) | 604,389 | ~23 min | 2, Dec 9 to Dec 14 | none | 40.4 | loop unverified | **climber**
- **My Sushi Factory** ([page](https://roterminal.co/g/10778841837.md), Dec 17 2:59 AM, live): 2,073 | 4,531 | 4,531 Dec 16 | 6,325 | 81% (580) | 1,392,895 | ~17 min | 2, Dec 13 to Dec 14 | none | 4.5 | loop unverified | **climber**
- **+1 Upgrade Per Kill PVP** ([page](https://roterminal.co/g/10779881666.md), Dec 17 2:59 AM, live): 4,353 | 9,330 | 9.33K Dec 16 | 38,532 | 56% (2,722) | 2,380,244 | ~15 min | 9, Dec 11 to Dec 15 | Level 10/25/50 | 16.2 | loop unverified | **spike risk (56% likes)**
- **Half Blade** ([page](https://roterminal.co/g/10779723683.md), Dec 16 10:42 AM, stored): 8,429 | 9,863 | 10.2K Dec 13 | 9,516 | 81% (6,753) | 2,819,326 | ~12 min | 10, Dec 10 to Dec 15 | none | 3.4 | loop unverified | **climber, plateauing**
- **+1 Build a Queen** ([page](https://roterminal.co/g/10779765335.md), Dec 17 2:58 AM, live): 2,216 | 5,772 | 10.2K Dec 14 | 15,815 | 85% (3,643) | 5,788,591 | ~8 min | 5, Dec 12 to Dec 16 | none | 2.7 | loop unverified | **spike (24h peak is 57% of the Dec 14 peak)**
- **Build an Army!** ([page](https://roterminal.co/g/10777341527.md), Dec 17 2:59 AM, live): 4,516 | 6,783 | 6.79K Dec 15 | 87,157 | 92% (2,609) | 2,020,976 | ~19 min | 3, Dec 11 to Dec 15 | none | 43.1 | loop unverified | **climber**
- **Musket Defender** ([page](https://roterminal.co/g/10778151187.md), Dec 16 10:42 AM, stored): 10,013 | 11,287 | 12.2K Dec 12 | 97,932 | 91% (9,582) | 2,779,955 | ~25 min | 10, Dec 14 to Dec 16 | You showed up..., Got one..., Wave 10, 10 minutes in..., 1,000 undead..., The flag fell... | 35.2 | loop unverified (badges suggest wave defense against undead with muskets, inferred) | **climber**
- **Ragdoll Restaurant** ([page](https://roterminal.co/g/10779094138.md), Dec 12 10:32 PM, stored): 11,929 | 17,859 | 17.9K Dec 12 | 14,521 | 87% (3,097) | 2,896,647 | ~14 min | 1 (Dec 12) | Human Bowling, Sharpshooter, Yeet Chef, First Ride, First Shift, High Flyer | 5.0 | loop unverified (badges suggest restaurant shifts plus throwing ragdolls, inferred) | **climber**
- **Advanced Engine Simulator** ([page](https://roterminal.co/g/10779609311.md), Dec 12 12:20 PM, stored): 18,068 | 18,401 | 18.4K Dec 12 | 15,860 | 95% (3,235) | 1,980,265 | ~16 min | 1 (Dec 11) | none | 8.0 | loop unverified | **spike settling. It showed 10,834 on the Dec 16 7d list and 9,189 on its studio page Dec 17 ([studio](https://roterminal.co/studio/u/400907606-puels.md)), down from 18.4K.**
- **Santa's Little Helper** ([page](https://roterminal.co/g/10779392528.md), Dec 17 2:59 AM, live): 1,223 | 6,090 | 6.28K Dec 13 | 100,590 | 93% (4,015) | 2,765,781 | ~14 min | 6, Dec 12 to Dec 16 | 7-day average 2,848/day, +442% vs 525 | 36.4 | loop unverified | **climber (seasonal; will likely fade after Dec 25, inferred)**
- **Village Incremental** ([page](https://roterminal.co/g/10775824081.md), Dec 17 2:59 AM, live): 1,993 | 4,032 | 4.03K Dec 16 | 5,435 | 92% (3,645) | 799,160 | ~34 min | latest UPD3 Dec 15 | about 285,061 accounts played; +487% WoW; 44% of new players reach Mushroom Village, about 0.2% reach Kings Rune; code RELEASE | 6.8 | loop unverified (incremental with village progression, from title and milestones, inferred) | **climber (longest sessions measured)**
- **Fish Evolve** ([page](https://roterminal.co/g/10775510971.md), Dec 15 12:13 PM, stored): 9,921 | 10,638 | 12.6K Dec 13 | 46,687 | 82% (11,390) | 2,370,333 | ~20 min | 10, Dec 13 to Dec 14 | none | 19.7 | loop unverified | **climber, plateauing**
- **Assassin for Animals** ([page](https://roterminal.co/g/10776756889.md), Dec 17 2:59 AM, live): 2,637 | 3,815 | 5.01K Dec 12 | 65,332 | 99% (15,079) | 1,560,866 | ~17 min | 8, Dec 11 to Dec 16 | Welcome Assassin!, First Strike, Rare Find, Legendary Hunter, Into the Unknown, Colossal Catch | 41.9 | loop unverified | **climber now past peak (24h peak is 76% of the Dec 12 peak)**
- **Roll A Tiny Army** ([page](https://roterminal.co/g/10775558664.md), Dec 17 3:00 AM, live): 1,968 | 3,594 | 3.67K Dec 15 | 225,880 | 86% (1,937) | 2,026,442 | ~19 min | 10, Dec 13 to Dec 16, recent notes mention event bosses | 7-day average 2,114, up 151% with each day higher than the week before; 30-day average 776; about 90,731 new players in 24h; badges Welcome Soldier!, First Mythical, World 1 Conquered | 111.5 | loop unverified (roll units, build an army, conquer worlds, inferred from badges) | **climber**
- **Tame A CatBoy!** ([page](https://roterminal.co/g/10778389839.md), Dec 17 2:58 AM, live): 3,865 | 6,484 | 7.69K Dec 13 | 30,173 | 81% (4,353) | 2,804,360 | ~19 min | 5, Dec 12 to Dec 15 | none | 10.8 | loop unverified | **climber, plateauing**
- **Ragdoll Tycoon** ([page](https://roterminal.co/g/10777266754.md), Dec 17 2:59 AM, live): 3,755 | 8,020 | 8.58K Dec 15 | 18,379 | 94% (14,843) | 3,272,840 | ~14 min | 10, Dec 12 to Dec 16 | Welcome to Ragdoll Tycoon! | 5.6 | loop unverified | **climber**
- **For Glory (Ragdoll Gladiators)** ([page](https://roterminal.co/g/10778957500.md), Dec 12 3:50 AM, stored): 2,321 | 3,973 | 3.97K Dec 11 | 17,033 | 86% (4,029) | 734,887 | ~12 min | 10, Dec 6 to Dec 11 | none | 23.2 | loop unverified | **climber**

Pages not fetched (list data only; classification inferred from list data and age): Save the Krusty Krab (fetch failed: client_error; probable spike, IP-themed, +1269% overnight), KPop Demon Hunters (rebound, Dec 2025, Netflix-licensed), Baan Din Dee (climber, Thai), Gyeonil School (rebound, Jul 2026), Shinobi Origins (climber), Would You Rather: Glow Up Tower (probable spike), MAHANAKHON RACING (climber, Thai), Proof: Cryptid Cam (climber), Realistic Hand RP (rebound, 2021), CASER (climber, Sep 2026), portal tag (climber; on both lists), The Pran (climber, Thai), Zoo Builder Tycoon (rebound, Jul 2026), Phonk Admin Grab Tower (probable spike), Juragan Kosan (climber, Indonesian), Anime Guardians X (rebound), +1 Speed Keyboard For Eggs (rebound/late climber, Sep 2026), MX Game (too new to tell, Dec 13), Saimai Town (climber, Thai), Grimwilds (rebound, Mar 2026), TEAM GRANDMA ESCAPE (rebound, 2023), Bed Battles (climber; on both lists), Steal a Brainrot (established rebound), BuildBlox (rebound, 2012), Ragdoll Spawner (climber), Mulberry County Horror (rebound, Dec 2025), Sakura Stand (rebound, 2022), Grow a Fruit to Fight! (climber), Animon (rebound, Mar 2026), Kamehameha Simulator (rebound, 2021), Build Your Anime Team (climber), Jump Showdown (rebound, 2024), Name City Animal Arabic (climber, regional party game), Project Intercept (climber), Moped Drag (rebound, Jun 2026), Peroxide (rebound, 2022), Jurassic Blocky (rebound, 2022), One Block Horrors But Gun (probable spike, a Dec 5 relaunch), VORAX (climber), Do Not Fart. (climber), Anime Pixel Defense (climber: 10,797 on the Pixel trend page Dec 14, 19,750 on the 7d list; [pixel trend](https://roterminal.co/trends/pixel.md)), Hide To Hatch (climber), Build Your Friends! (climber), Universal Tower Defense Z (rebound, 2025), 13 Days to Escape (climber; the Escape trend lists it as the biggest Escape game at 19,305, [trends](https://roterminal.co/trends.md)).

### Inferences
- Rough tally of 92 unique games (inferred): about 52 climbers, about 12 spikes or likely spikes, about 22 rebounds (old games), and the rest too new or unfetched to call.
- The games that look healthiest for a 500 to 1k CCU target share four traits: like rate of 88% or higher, average visit of 15 min or more, 10 updates logged within the last week, and a peak no more than a few days old. Feed a Million People, Musket Defender, Pull a Potato, Build an Army!, Village Incremental, Roll A Tiny Army, SUWANA, Pump Lot Anomaly and Jazz Band all fit.
- Short sessions (5 min: Bike Engine, Bomb Soccer Goalie!, CALAMITY EA) and ratings under 65% (Ragdoll Prison 50%, +1 Upgrade Per Kill 56%, Realistic Ragdoll Elevator 57%, Voxel 61%, obby shrink 62%, WaterPark 64%, Crash Course Lab 65%) fit what Daniel's Dec 16 report called title-driven spikes.
- Fav/1k is skewed when a game prompts players to favorite for a reward. Roll A Tiny Army (111), Voxel (105) and Realistic Ragdoll Elevator (59.5, despite 57% likes) are likely examples (inferred). Read like % and session length together with Fav/1k, not Fav/1k alone.
- Agreement with the Dec 16 Chart Report (local file): Bike Engine, Real Plane Damage, Ragdoll Prison, Advanced Engine Simulator, Reverse Tower Defense, Claws in Suits, Feed a Million People, Musket Defender and Jazz Band appear on both. Advanced Engine Sim has since fallen from 18.4K to about 9 to 11K. Patrol Sim, 911 operator simulator, Hammer Million Nails, Clean a Pool and Flood a House from that report are **not** on either RoTerminal Rising list.

### Gaps
- No gameplay descriptions on any RoTerminal page, so every loop is unverified (badge-based guesses are marked inferred).
- RoTerminal game pages show no daily-average series beyond a 7-day average on some live pages. The "daily average and peak trend" field is partial.
- About 44 game pages were not fetched, because of the tool-call budget plus one site error and one rate limit.
- It is unclear whether the 24h list compares against the same clock time one day earlier. The page wording was not captured.

## Q2. Which formats repeat among risers (counted across the 92 unique games)

### Takeaway
The biggest repeating lanes are Thai and Indonesian local-life games (about 10), ragdoll and physics destruction (about 11), horror, anomaly and survival (about 10), "Build a/Your X" titles (8), anime fighting and RPG games (about 10), and tower or wave defense (6). "For Animals" has nearly vanished from the risers (1 game), and "+1" has only 3. Engine and vehicle sims (5 to 6), music sims (2) and job/role sims (about 6) are small lanes that are rising.

### Cited Findings
Counts by format, inferred from titles on the two Rising lists ([24h](https://roterminal.co/rising.md), [7d](https://roterminal.co/rising.md?range=7d)). A game can count in more than one lane.
- **Ragdoll in the name (6):** Ragdoll Prison, Realistic Ragdoll Elevator, Ragdoll Restaurant, Ragdoll Spawner, Ragdoll Tycoon, For Glory (Ragdoll Gladiators). **Broader physics/destruction (+5):** Real Physics Destruction, Real Plane Damage, Crash Course Laboratory, VORAX Tentacle Monster Playground, Bomb Soccer Goalie!. Total about 11.
- **"Real/Realistic" in the name (4):** Realistic Ragdoll Elevator, Realistic Hand RP Without VR (2021), Real Physics Destruction, Real Plane Damage.
- **"Build a/Your X" and building (8):** Build Your WaterPark, Build Your Anime Team, +1 Build a Queen, Build an Army!, Build Your Friends!, Voxel Building Sandbox, Zoo Builder Tycoon, BuildBlox (2012).
- **Army (3):** Save Army and Defend, Build an Army!, Roll A Tiny Army.
- **"+1" (3):** +1 Upgrade Per Kill PVP, +1 Build a Queen, +1 Speed Keyboard For Eggs.
- **"For Animals" (1):** Assassin for Animals.
- **Engine/vehicle sims (6):** Bike Engine, Advanced Engine Simulator, Moped Drag, MAHANAKHON RACING, MX Game, Real Plane Damage.
- **Job/role sims (about 6):** Be a teacher!, Tukang Parkir Simulator (parking attendant), Juragan Kosan (boarding-house landlord, translation inferred), Santa's Little Helper, Feed a Million People, Ragdoll Restaurant (its badges include "First Shift" and "Yeet Chef", [page](https://roterminal.co/g/10779094138.md)). Patrol Sim and 911 operator are not on either list.
- **Music sims (2):** Jazz Band Simulator, Symphony Orchestra Simulator.
- **Thai/Indonesian local life (about 10; nationality inferred from names):** Ban Don, Baan Din Dee, SUWANA, River Hunter, MAHANAKHON RACING, The Pran (E-San Studio), Saimai Town, Native Southerner (Thai title) are Thai. Tukang Parkir Simulator and Juragan Kosan are Indonesian. Also regional: the Arabic "Name, City, Animal" party game and Gyeonil School.
- **Horror/anomaly/creature survival (about 10):** Survive Your Drawing in Area 51, Siren Head: INVASION, Proof: Cryptid Cam, Pump Lot Anomaly, The Last Train, Mulberry County Horror, One Block Horrors But Gun, 13 Days to Escape, Do Not Fart., The Pran (inferred).
- **Anime fighting/RPG (about 10):** Shinobi Origins, Half Blade (inferred), Kamehameha Simulator, Sakura Stand, Peroxide, Animon, Grimwilds, CALAMITY EA, Build Your Anime Team, Gyeonil School.
- **Tower/wave defense (6):** Reverse Tower Defense, Anime Pixel Defense, Universal Tower Defense Z, Anime Guardians X, Musket Defender (badges "Wave 10", "1,000 undead...", [page](https://roterminal.co/g/10778151187.md)), Save Army and Defend.
- **Obby/tower (5):** obby but you shrink every stage, Would You Rather: Glow Up Tower, Phonk Admin Grab Tower, TEAM GRANDMA ESCAPE, Realistic Ragdoll Elevator (Crane Tower floor badges).
- **PvP arena/party (about 8):** portal tag, tunnel war, Bed Battles, Jump Showdown, +1 Upgrade Per Kill PVP, Half Blade, Name City Animal, Would You Rather.
- **Factory/food/cooking (4):** My Sushi Factory, Feed a Million People, Ragdoll Restaurant, Save the Krusty Krab.
- **Evolve/grow/tame/hatch (5):** Fish Evolve, Grow a Fruit to Fight!, Hide To Hatch, Tame A CatBoy!, Pull a Potato (inferred).
- **Incremental/case opening (2):** Village Incremental, CASER.
- **Licensed or IP-themed (3):** KPop Demon Hunters (Netflix x Twin Atlas), Save the Krusty Krab (SpongeBob-themed; studio Krabby Krew, official status unknown), Siren Head.
- **Christmas (1):** Santa's Little Helper.

### Inferences
- Thai and Indonesian local-life games are the biggest new-game cluster. Native Southerner held a 37,171 7-day average ([page](https://roterminal.co/g/10775400864.md)), and Tukang Parkir rose 2,039% in a week ([page](https://roterminal.co/g/10778275078.md)). Daniel cannot credibly make culturally native content for those markets, so this lane is evidence of demand, not a target (inferred).
- "Physics plus a familiar setting" (prison, restaurant, elevator, plane, bike, soccer goal) is still the densest Western lane. Ratings in it vary widely (50% to 94%). Ragdoll Tycoon (94%) and Ragdoll Restaurant (87%) pair physics with a job or tycoon loop and hold better than pure toy boxes (inferred).
- Job and music sims are small, high-rating lanes (Jazz Band 92%, Symphony 95%, Feed a Million People 94%, Tukang Parkir 93%), with few rivals on the risers. That makes them better matches for a 500 to 1k CCU goal than crowded lanes (inferred).
- "For Animals" (1) and "+1" (3) barely appear among risers, which matches their name trends: +1 new games fell 65% in 30 days ([trends](https://roterminal.co/trends.md)).

### Gaps
- Format tags are inferred from titles and badges. RoTerminal gives only coarse genres.
- Thai and Indonesian identification is by name only. I did not open River Hunter's or SUWANA's descriptions.

## Q3. Trend words: new games per week, how many hold 500+, who leads, saturated vs open

### Takeaway
"Realistic" is the most open word: only 151 new games in 30 days, yet all 30 games it lists hold 500+ players. Ragdoll is still deep (30 of 30 listed games above 1,900 players), but new ragdoll games per week have fallen from 478 to 129. Animal and Throw hold players mostly through a few leaders, and their new-game counts are now falling week by week. Catch, Launch, Shoot, Factory, Santa, Snipe and Jupiter are saturated or winner-take-all: many new games, only 2 to 6 above 500. Pixel's count of new games is rising again (88, then 99 a week), but players sit almost entirely in Anime Pixel Legends.

### Cited Findings
Top-30 table from [trends.md](https://roterminal.co/trends.md) (Dec 16 10:41 AM NY, retrieved 2026-12-16 15:41 UTC stored). Columns: new 30d | change vs prior 30d | games in all | playing now | biggest game.
1 Animal 1,325 | +30% | 3,594 | 413,840 | Snipe For Animals 218,851. 2 Throw 1,171 | +37% | 2,527 | 183,131 | Throw An Egg Into Space 89,249. 3 Ragdoll 888 | +4.2% | 2,517 | 410,928 | Hyper Realistic Ragdoll 90,444. 4 +1 762 | -65% | 8,506 | 333,201 | +1 Speed Keyboard Escape 16,711. 5 Steal 697 | -64% | 8,453 | 1,090,066 | Steal An Egg 733,738. 6 Egg 684 | -64% | 5,949 | 1,047,361 | Steal An Egg. 7 Build 583 | -30% | 5,318 | 383,468 | Build an AI 67,692. 8 Tycoon 512 | -43% | 8,730 | 188,803 | My Football Academy Tycoon 10,963. 9 Anime 445 | -34% | 3,548 | 1,653,965 | Anime Pixel Legends 1,308,123. 10 Pet 440 | -38% | 3,268 | 118,014 | Pet Simulator 99! 67,092. 11 Evolution 419 | -42% | 1,985 | 130,337 | +1 Cat Evolution 16,280. 12 Simulator 410 | -51% | 12,520 | 428,519 | Bee Swarm Simulator 96,126. 13 Christma 396 | +5.0% | 1,539 | 27,765 | (CHRISTMAS RAGER) FORM A FUNC TYCOON 4,849. 14 Fish 374 | -31% | 1,927 | 131,842 | Fish It! 88,108. 15 Tower 349 | -40% | 11,649 | 445,054 | Toilet Tower Defense 66,833. 16 Catch 288 | -33% | 1,327 | 12,378 | Catch a Monster 1,918. 17 Clean 281 | +15% | 1,146 | 80,981 | Clean a Pool! 25,692. 18 Run 276 | -40% | 3,878 | 93,846 | BARRY'S PRISON RUN! 16,950. 19 Monster 268 | -42% | 1,824 | 57,518 | MM2 of The Monsters 13,551. 20 Pixel 251 | +93% | 679 | 1,380,371 | Anime Pixel Legends. 21 Escape 239 | -58% | 7,824 | 206,064 | 13 Days to Escape 19,305. 22 Food 235 | -21% | 1,002 | 51,547 | Throw Food For Animals 32,982. 23 Obby 231 | -44% | 15,245 | 245,651 | obby but you shrink every stage 52,835. 24 Grow 231 | -38% | 2,249 | 155,806 | Chop a Tree and Grow an Egg 76,060. 25 Car 229 | -35% | 3,042 | 103,352 | Roll for Cars 13,583. (26 Launch, 27 Survive, 28 Santa, 29 Dig, 30 Roll follow.)

New games per week, last 8 weeks, oldest to newest ([trends.md](https://roterminal.co/trends.md)). The final week looks partial: every word drops sharply in it.
- Animal 117, 200, 329, 391, 333, 405, 384, 106. Throw 53, 175, 296, 410, 396, 381, 214, 61. Ragdoll 75, 148, 234, 478, 323, 260, 129, 59. +1 444, 618, 519, 395, 246, 205, 152, 66. Steal 429, 416, 424, 350, 249, 187, 138, 33. Egg 464, 403, 422, 306, 203, 168, 170, 62. Build 196, 181, 171, 201, 152, 178, 140, 47. Tycoon 197, 178, 194, 191, 147, 149, 127, 39. Anime 156, 168, 165, 140, 113, 108, 116, 64. Pet 140, 141, 196, 171, 141, 123, 96, 25. Evolution 109, 220, 186, 203, 149, 107, 65, 49. Simulator 200, 184, 168, 156, 124, 135, 77, 38. Christma 23, 69, 138, 189, 154, 109, 58, 15. Fish 81, 120, 183, 152, 119, 99, 82, 27. Tower 124, 124, 130, 121, 103, 108, 81, 35. Catch 71, 79, 138, 127, 75, 84, 71, 20. Clean 52, 43, 72, 68, 102, 97, 39, 22. Run 90, 68, 132, 145, 90, 76, 45, 15. Monster 101, 96, 126, 113, 84, 78, 56, 20. Pixel 36, 28, 20, 29, 27, 32, 88, 99. Escape 117, 155, 133, 89, 77, 69, 53, 20. Food 29, 76, 96, 102, 92, 73, 32, 11. Obby 85, 88, 97, 85, 60, 60, 57, 31. Grow 73, 83, 88, 82, 53, 71, 63, 26. Car 79, 86, 61, 78, 58, 86, 49, 17. Launch 28, 58, 72, 79, 61, 63, 55, 18. Santa 10, 29, 46, 86, 87, 63, 38, 11.
- Snipe 5, 8, 3, 6, 13, 32, 105, 40 (new 30d 191, prior 23, +730%, 274 games, 237,668 playing). Factory 25, 39, 37, 61, 50, 61, 52, 27 (207 new, +22%, 1,331 games, 23,331 playing, leader My Cookie Factory 7,451). Realistic 14, 24, 37, 66, 39, 45, 32, 16 (151 new, +17%, 780 games, 196,715 playing). Shoot 18, 16, 33, 38, 41, 41, 46, 10 (149 new, +38%, 610 games, 7,558 playing). Jupiter 1, 2, 1, 4, 73, 53, 14, 0 (141 new, +1914%, 170 games, 22,206 playing).

Per-word pages (each lists the top 30 games by players now; "holds 500+" counts among those 30, so 30 of 30 is a lower bound):

| Word | Page time (ET), retrieved | New 30d | Latest full week | Listed games with 500+ | Leader (players) | 30th game | Ratio new 30d / games 500+ (inferred) |
|---|---|---|---|---|---|---|---|
| Animal ([page](https://roterminal.co/trends/animal.md)) | Dec 16 2:23 PM, 19:23 UTC stored | 1,325 | 384 | 30/30+ | Snipe For Animals 191,693 | 774 | 44 or less |
| Throw ([page](https://roterminal.co/trends/throw.md)) | Dec 16 2:23 PM, stored | 1,171 | 214 | 27 | Throw An Egg Into Space 64,770 | 446 | 43 |
| Ragdoll ([page](https://roterminal.co/trends/ragdoll.md)) | Dec 13 11:27 PM, 2026-12-14 04:27 UTC stored | 888 | 129 | 30/30+ | Hyper Realistic Ragdoll 70,594 | 1,924 | 30 or less |
| Snipe ([page](https://roterminal.co/trends/snipe.md)) | Dec 13 12:04 PM, stored | 191 | 105 | 4 | Snipe For Animals 253,977 (about 95% of the word's players) | 43 | 48 |
| Clean ([page](https://roterminal.co/trends/clean.md)) | Dec 13 12:04 PM, stored | 281 | 39 | 22 | Clean a Pool! 36,945 | 355 | 13 |
| Factory ([page](https://roterminal.co/trends/factory.md)) | Dec 13 1:15 PM, stored | 207 | 52 | 6 | My Cookie Factory 12,659 | 78 | 35 |
| Realistic ([page](https://roterminal.co/trends/realistic.md)) | Dec 13 12:04 PM, stored | 151 | 32 | 30/30+ | Hyper Realistic Ragdoll 149,770 | 527 | 5 or less |
| Shoot ([page](https://roterminal.co/trends/shoot.md)) | Dec 12 4:21 AM, stored | 149 | 46 | 5 | Shoot Arrows For Animals 4,847 | 31 | 30 |
| Catch ([page](https://roterminal.co/trends/catch.md)) | Dec 17 2:54 AM, live | 288 | 71 | 5 | Catch a Monster 1,723 | 28 | 58 |
| Launch ([page](https://roterminal.co/trends/launch.md)) | Dec 13 3:12 PM, stored | 226 | 55 | 2 | Launch Yourself For Eggs 1,054 | 9 | 113 |
| Santa ([page](https://roterminal.co/trends/santa.md)) | Dec 15 7:18 AM, stored | 221 | 38 | 6 | Climb Scary Santa Tower 1,939 | 48 | 37 |
| Pixel ([page](https://roterminal.co/trends/pixel.md)) | Dec 14 6:17 PM, stored | 251 | 88 (then 99) | 12 | Anime Pixel Legends 824,150 | 155 | 21 |
| Jupiter ([page](https://roterminal.co/trends/jupiter.md)) | Dec 13 5:41 PM, stored | 141 | 14 (then 0) | 6 | Jupiter Incident: 2011 14,112 | 17 | 23 |

Notable games on the word pages (measured):
- Animal: after Snipe, the leaders are Creatures of Sonaria 24,081, Throw Food For Animals 23,012, Animal Hospital (Anomaly) 16,647, FERAL Animal Survival 14,923, Fish for Secret Animals! 11,523, Golf For Animals 4,010. There is a long tail of "X For Animals" titles at 1 to 2.5K ([animal](https://roterminal.co/trends/animal.md)).
- Throw: Throw a Friend for Monsters 2,903 (was 16.2k on Dec 4 per the local Chart Report), with dozens of "Throw Food For X" titles between 450 and 2,400 ([throw](https://roterminal.co/trends/throw.md)).
- Ragdoll: Ragdoll Soccer 25,160, Ragdoll Wars! 12,030, Ragdoll Prison 10,142, Ragdoll MMA Club 10,009, Ragdoll Restaurant 7,780, Ragdoll Streets 7,221 ([ragdoll](https://roterminal.co/trends/ragdoll.md)).
- Snipe: the copies are tiny. Snipe For Fish 1,045, Snipe For Cars 532, Snipe for Anomalies 346, and every one from #6 down is under 300 ([snipe](https://roterminal.co/trends/snipe.md)). This contradicts the local Chart Report's "Snipe For Cars 5.7k", which came from a different source and time (Roblox explore, Dec 16).
- Clean: Clean The Ballpit! 22,740, IT HELPS YOU CLEAN 8,160, Clean Everything 7,802, Clean The Bugs 6,289, Deep Clean ASMR 4,525. Clean a Painting, Clean The Sticky Notes and Roomba Clean the Backrooms! each sit around 1.1 to 1.2K ([clean](https://roterminal.co/trends/clean.md)).
- Factory: the "how i become a millionaire in 30 days" group has My Sushi Factory 2,046, My Pizza Factory 1,557 and My Cake Factory 398 ([factory](https://roterminal.co/trends/factory.md)).
- Realistic: Realistic Bike Crashes 32,109, Realistic Street Soccer 18,778, Realistic Climbing Game 10,393, Realistic Ragdoll MMA 8,777, Realistic Plane Crashing 6,915, Realistic Hunting 4,692, Realistic Train Crashing 3,667. Even niche titles (Realistic Hair 1,167, Realistic Athletics 742, Realistic Ice Fishing 527) clear 500 ([realistic](https://roterminal.co/trends/realistic.md)).
- Jupiter: two leaders (14,112 and 7,177). Everything else is 859 or lower, mostly copycat titles under 100 ([jupiter](https://roterminal.co/trends/jupiter.md)).

### Inferences
- **Open (few new games, many holding players): Realistic** (151 new in 30 days, all 30 listed games at 527 or more, wide spread of settings), **Clean** (ratio 13; 22 of 30 at 500+; weekly new games fell from 102 to 39 while leaders hold), and **Ragdoll depth** (the 30th game still has 1,924 players, but new games are falling, so it is maturing).
- **Saturated (many new, few holding): Launch** (2 of 226 over 500), **Catch** (5 of 288), **Shoot** (5 of 149; leader under 5K), **Factory** (6 of 207; one leader at 12.7K), **Santa** (6 of 221; seasonal, leader under 2K), **Jupiter** (a meme burst: 73 new games in one week, then 0; only 2 real leaders), **Snipe** (winner-take-all: about 95% of players in one game; copies are under 1.1K).
- **Animal and Throw** still show large totals, but players are concentrated in the leaders. Throw's weekly new games halved (381 to 214), and the "Throw Food For X" copies mostly sit at 450 to 2,400. A copy can clear 500 but not much more (inferred).
- For a 500 to 1k CCU target, the most promising signal is a word where even rank 25 to 30 clears 500: Realistic, Ragdoll and (barely) Animal and Clean. A "Realistic [specific physical activity]" title with a real loop looks like the best fit by these numbers (inferred; still needs a gameplay check).

### Gaps
- Word pages show only the top 30, so the full count of 500+ games per word is unknown for Animal, Ragdoll and Realistic (lower bound 30).
- Per-word pages were captured at different times (Dec 12 to Dec 17), so player counts are not simultaneous.
- I did not fetch the other 15 top-25 word pages (Steal, Egg, +1, Build, Tycoon, Anime, Pet, Evolution, Simulator, Christma, Fish, Tower, Run, Monster, Escape, Food, Obby, Grow, Car), so their 500+ counts are unmeasured.
- Whether the 8th weekly value is a partial week is inferred from the uniform drop; the page does not say.

## Q4. Risers under 60 days old: studios with prior hits or unknown/solo devs?

### Takeaway
Most new risers I could check come from studios with no earlier game of note: single-game groups (Overbottled, Void Squad, Blockiest, DubDevs), one-game solo users (AlvaroWarrior), or solo users with many dead prototypes and one hit (puels, gumballsnakeman). A minority are experienced: anton25131 (171M visits on an older game), SheriffTaco (Spray Paint! 1.33B visits), and trend-farm groups (+1 Games Club; "how i become a millionaire in 30 days").

### Cited Findings
- gumballsnakeman (Jazz Band Simulator): a user account with 2 games; the other, Wild Card, has 8,913 visits and 0 players. A first-hit solo dev ([studio](https://roterminal.co/studio/u/32080182-gumballsnakeman.md), 3 AM ET Dec 17).
- puels (Advanced Engine Simulator): a user account; 55 games counted (35 listed), all at 0 except Motorcycle Engine Simulator at 290. A solo prototyper whose follow-up reskin did not take off ([studio](https://roterminal.co/studio/u/400907606-puels.md), Dec 17).
- anton25131 (Build Your WaterPark): a user account; 35 games; Elemental Magic Arena has 171,337,721 visits and 1,932 playing now. An experienced solo dev with a prior hit (by visits; peaks not shown) ([studio](https://roterminal.co/studio/u/1025558171-anton25131.md), Dec 17).
- SheriffTaco (tunnel war): a user account; 49 games counted; Spray Paint! has 1.33B lifetime visits. A veteran ([studio](https://roterminal.co/studio/u/24773541-sherifftaco.md), Dec 17).
- AlvaroWarrior (Fish Evolve): 1 game listed. A new solo dev ([studio](https://roterminal.co/studio/u/175781798-alvarowarrior.md), Dec 17).
- DubDevs (Musket Defender): a group with 35,981 members and 1 game ([studio](https://roterminal.co/studio/15128542-dubdevs.md), Dec 17).
- +1 Games Club (Assassin for Animals): a group with 1,864,688 members, 4 games; Shoot Arrows For Animals has 38,560,102 visits. A trend-farm studio with a prior hit ([studio](https://roterminal.co/studio/416799718-1-games-club.md), Dec 17).
- Real Rally Racing (Real Plane Damage): a group with 111,655 members and 4 games; the other three have 1,822 visits or fewer. No prior hit ([studio](https://roterminal.co/studio/521640-real-rally-racing.md), 3:01 AM ET Dec 17).
- Overbottled Studios (Real Physics Destruction): a group with 1,553 members and 1 game ([studio](https://roterminal.co/studio/3067811-overbottled-studios.md), Dec 17).
- Void Squad (Reverse Tower Defense): a group with 24,036 members and 1 game, which had 17,356 playing ([studio](https://roterminal.co/studio/14061029-void-squad.md), Dec 17).
- Quad Damage Studios (Crash Course Laboratory): the only other game has 409 visits ([studio](https://roterminal.co/studio/442830843-quad-damage-studios.md), Dec 17).
- Blockiest Studios (+1 Upgrade Per Kill PVP): 1 game ([studio](https://roterminal.co/studio/563454676-blockiest-studios.md), Dec 17).
- Build Interactive (Voxel Building Sandbox): a group with 47,454 members and 2 games; Builders Playground has 1,466,246 visits and 237 playing. A small earlier success ([studio](https://roterminal.co/studio/735633383-build-interactive.md), Dec 17).
- "how i become a millionaire in 30 days" (My Sushi Factory) also runs My Pizza Factory and My Cake Factory: a serial noun-swap studio ([factory trend](https://roterminal.co/trends/factory.md)).
- Group names that beg for players appear among risers and trends: "67 CCU PRETTY PLEASE" (Realistic Ragdoll Elevator, [rising](https://roterminal.co/rising.md)), "Monkey For CCU" and "pls 2 ccu" ([realistic](https://roterminal.co/trends/realistic.md)). These are small groups.

### Inferences
- Of the 13 new-riser studios checked, about 8 are unknown or first-hit (gumballsnakeman, puels, AlvaroWarrior, DubDevs, Overbottled, Void Squad, Quad Damage, Blockiest, plus Real Rally Racing by output), 2 are experienced solo devs (anton25131, SheriffTaco), and 3 are trend-farm or small prior-success groups (+1 Games Club, Build Interactive, the factory group). Unknown and solo developers can clearly reach the Rising lists in this cycle (inferred from a sample of 13 of about 70).
- The puels pattern matters for Daniel: one engine-sim hit, a reskin (Motorcycle Engine Sim) at 290 players, and dozens of 0-player prototypes. Reskinning your own hit did not carry the audience over (inferred).

### Gaps
- Every `/studio/p...` page failed (client_error). That leaves studio history unknown for Survive Your Drawing (life-blox), Feed a Million People (stellar / Carousel Games), Sneaky Thief (wildes), Build an Army! (bugtrainerjed), Be a teacher! (aden), Siren Head (uklarpy), Bike Engine (wbyokai), Ragdoll Restaurant (ant), Ragdoll Tycoon (epzul), Tame A CatBoy (devhourz), Half Blade (fel), Make a Story (woods), Pull a Potato (erix-studios), Ragdoll Prison (briloxian), Native Southerner (takoyaki), CALAMITY EA (clozy) and others.
- Studio pages show players now and visits, not historical peak CCU, so "prior hit" is judged by lifetime visits.
- About 55 of the roughly 70 under-60-day risers had no studio check.
