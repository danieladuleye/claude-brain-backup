# Chart anatomy 2026-11-26

Source: `91 - Chart Tracker/snapshots/2026-11-26-1.json` (taken 2026-11-26 08:16 UTC). Charts: Top Trending, Up-and-Coming, Top Playing Now, Fun with Friends, Top Revisited. Main table uses the computer-ca list (phone-ca is the same games; computer-us differs by 1 to 4 games per chart). "New" = created within 45 days of the snapshot (on or after 2026-10-12), from `details[].created`. Genre = `genre_l1`; likes % = up / (up + down) from the chart objects. Scripts: `night-shift-practice/2026-11-26/chartagent/anatomy.py`, `anat2.py`, `tags.py`.

## Share of games created in the last 45 days
| chart | games | new (45d) | share | new (30d) | median age (days) | median likes % (all) | median likes % (new only) |
|---|---|---|---|---|---|---|---|
| Top Trending | 97 | 74 | **76.3%** | 55 | 28 | 83.4 | 85.5 |
| Up-and-Coming | 96 | 92 | **95.8%** | 80 | 22.5 | 85.6 | 85.6 |
| Top Playing Now | 98 | 26 | 26.5% | 17 | 436 | 92.2 | 92.1 |
| Fun with Friends | 89 | 15 | 16.9% | 6 | 851 | 89.3 | 85.6 |
| Top Revisited | 90 | 0 | **0%** | 0 | 1,481 | 90.8 | none |

- Trending plus Up-and-Coming combined (unique games, computer-ca): 143 games, 117 new = **81.8%**. Across all three device-country lists the unique shares are Trending 83 of 113 (73.5%) and Up-and-Coming 105 of 111 (94.6%).
- Only 3 Trending games and 10 Up-and-Coming games are under 14 days old. A game can reach Up-and-Coming within a day: The Great Build was created 2026-11-24 and has 44,232 CCU at #3 in Trending.
- Median likes % of the new games in Trending plus Up-and-Coming (117 games): **85.6** (quartiles 76.0 and 92.1). Older games in the same two charts are lower (81.9 Trending, 80.0 Up-and-Coming). The three "new" charts sit well under the "last" charts (Top Playing Now 92.2, Revisited 90.8), so Trending admits many games with a mediocre like ratio. All 316 unique games across the five charts: median 88.4.
- Median CCU of the new games: Trending 2,938, Up-and-Coming 3,236 (the older Trending games: 1,969).

## Genres (genre_l1), computer-ca counts
- Top Trending (97): Simulation 39, Survival 12, Action 12, Party & Casual 9, Shooter 7, Strategy 5, Sports & Racing 4, Entertainment 2, RPG 2, Obby & Platformer 2, Adventure 1, Roleplay & Avatar Sim 1, blank 1.
- Up-and-Coming (96): Simulation **48** (50%), Survival 12, Action 11, Shooter 7, Party & Casual 5, Obby & Platformer 3, Strategy 3, Roleplay & Avatar Sim 2, Sports & Racing 2, Entertainment 1, RPG 1, blank 1.
- Top Playing Now (98): Simulation 35, Survival 15, Roleplay & Avatar Sim 10, Action 9, RPG 6, Strategy 5, Shooter 5, Sports & Racing 4, Obby 3, Shopping 2, Adventure 2, Entertainment 1, Party 1.
- Fun with Friends (89): Simulation 21, Action 20, Survival 14, Roleplay & Avatar Sim 12, Party 6, Sports & Racing 4, Shooter 3, RPG 2, Strategy 2, Entertainment 2, Adventure 1, Puzzle 1, Shopping 1.
- Top Revisited (90): Simulation 18, Action 16, Roleplay & Avatar Sim 13, RPG 9, Strategy 8, Survival 7, Sports & Racing 7, Shooter 5, Puzzle 2, Obby 2, Entertainment 2, Shopping 1.
- New games only, Trending plus Up-and-Coming union (117): Simulation 54 (46%), Action 15, Survival 13, Shooter 7, Party & Casual 7, Sports & Racing 5, Strategy 5, Obby 3, Entertainment 2, Roleplay & Avatar Sim 2, RPG 2, Adventure 1. Sub-genres (genre_l2) of those: blank 28, Incremental Simulator 18, Tycoon 13, Battlegrounds & Fighting 10, Physics Sim 9, Vehicle Sim 7, Sports 5, Escape 3, Deathmatch Shooter 3, Minigame 3.
- Reading: Simulation is the one genre that dominates the new charts (40% Trending, 50% Up-and-Coming) and also leads in the old ones; Roleplay & Avatar Sim and RPG are almost absent from new charts but common in Revisited and Fun with Friends.

## Title themes among the 117 new games (title keyword counts, rough)
- Ragdoll / physics / crash / destroy-style titles: 17 (14.5%). Examples: BloxNG, Realistic Plane Crashing, Defeat Ragdolls for Powers, Dummy Lab, Ragdoll Gladiator Arena.
- Throw/shoot/fish "for animals" clones of Throw Food For Animals: 5 in the title list (Throw a Seed, Throw Food For Baddies, Fish For Sea Animals, Shoot Arrows For Animals, Throw a Friend for Monsters), plus Fish for Secret Animals and Net a Fish by name.
- Egg titles: 0. "Anomaly": 1 (Find The Anomaly). Anime/RNG/roll: 4. Job/tycoon/clean-style (Barber, Dentist, Chef, Dig, Clean, Raise): 10.

## Tags in titles (computer-ca, per chart)
| tag | Trending (97) | Up-and-Coming (96) | Playing Now (98) | Fun w/ Friends (89) | Revisited (90) |
|---|---|---|---|---|---|
| any [square bracket] | 55 | 44 | 51 | 48 | 48 |
| any (round bracket) | 4 | 3 | 1 | 3 | 4 |
| UPD / UPDATE (any form: [UPD], [UPD 3], [UPDATE], [MAJOR UPDATE], [🌑UPD]) | **14** | 9 | 11 | 5 | 12 |
| [UNLIMITED] | 1 | 0 | 0 | 0 | 0 |
| BETA | 1 | 1 | 0 | 0 | 2 |
| ALPHA | 1 | 1 | 1 | 1 | 2 |
| NEW / NEW MAP(S) / New! | 6 | 5 | 1 | 1 | 0 |
| version number (1.0, 2.5, 8.3, 21.5) | 4 | 3 | 3 | 1 | 3 |
| seasonal/event word (TURKEY, FISCHGIVING, WINTER, HARVEST EVENT, ANNIVERSARY, ANNI) | 4 | 3 | 6 | 3 | 8 |
| any emoji in the title | 48 | 39 | 53 | 54 | 47 |
| square-bracket tag that is only emoji (e.g. [💈], [🦃], [👑], [🎲]) | 12 | 14 | 18 | 22 | 17 |
| emoji at the end | 16 | 15 | 15 | 20 | 10 |
| emoji at the start | 8 | 4 | 7 | 7 | 7 |

- **[UNLIMITED]** appears exactly once across the five charts: "Dig Deep [UNLIMITED]" at Trending #1 (6,191 CCU, 7.4M visits, **62.4% likes**, 41 days old). It is rank 1 on a low like ratio, so don't read it as a sign of quality.
- **[UPD ...] tags** are the commonest text tag: 14 in Trending, mostly on games under 45 days old (11 of the 74 new Trending games and 10 of the 92 new Up-and-Coming games carry an update-type tag such as [UPD], [UPD 3], [REVAMP], [NEW MAP], [UPDATE]). Examples: [UPD 8.3] Pleb's Plane Crash Sandbox [ALPHA], Realistic Plane Crashing [UPD 2.5], [⚡️UPD 3] Be The Biggest Streamer, [🦃 UPD] Build a Bank, [UPD] AFK Sorting. Within the first 3 to 4 weeks of life these games already ship numbered updates.
- **Emoji-only bracket tags** ([💈], [🦃], [🍀], [🎲], [👑], [🐟], [🏹], [🚁], [🥊], [🏆], [🐾], [🛸]) are the format of the day for new games: 12 of 97 in Trending and 14 of 96 in Up-and-Coming; they are used as a quick visual marker in a thumbnail row, and sometimes a seasonal marker (turkey).
- **Seasonal emoji:** 🦃 (Thanksgiving) appears in 3 to 5 Trending/Up-and-Coming titles and 10 in Top Playing Now, 8 in Fun with Friends, 11 in Revisited; 🎃 (Halloween leftover) 6 to 9 in the old-game charts. So older games swap seasonal emoji into the title; new games use a single functional emoji. 💥 appears in 3 Trending titles (BloxNG, Pimple Pop Clinic, Realistic Ragdoll Playground).
- **Descriptive bracket tags** on new games: [TYCOON], [SQUISHY!], [COSMETICS+QOL], [TALKS BACK], [MULTIPLAYER], [CO-OP], [1-4 PLAYER!], [2-5 Player Obby], [6v6 Tactical Shooter], [HORROR], [BRACES!], [CRASH PHYSICS], [FPV DRONE KAMIKAZE], [NEW MAP], [New], [Anomaly] (1). A player-count tag appears on 4 titles (1-4, 2-5, 1-6, 2v2), which shows co-op/minigame count is being used as a selling point.
- Dandy's World is the only game in the set with a bracketed version number plus a flower emoji at the front: "🌻 Dandy's World [1.0]".

## Takeaways (for packaging only, not a pitch)
1. 76% and 96% of the games in the two "explode" charts are under 45 days old and 0% in Revisited: new games get discovery from Trending/Up-and-Coming, old games earn their place from updates.
2. The median new game in those charts has a like ratio of only about 85.6%; a like ratio over 90% is already top-quartile for them.
3. Update tags and version numbers are common but not required; emoji-only bracket tags are as common as text tags.
4. Simulation is the genre on 40% to 50% of these new charts; the rest is spread thinly.

Limits: counts come from title text patterns and one snapshot (a Thursday 08:16 UTC, i.e. night in the Americas); computer-ca and phone-ca are identical lists here, so there is no real device split in this data. Genres are Roblox's own labels, and 1 game has a blank genre.
