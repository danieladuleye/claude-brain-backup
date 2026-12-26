# How solid is each number?

Dec 26 2026. For anyone who wants to check the handbook or build on it.

## Solid
| What | From |
|---|---|
| How recommendations work, the list of signals, what counts and what doesn't | Roblox docs, version of Dec 24 2026, and staff answers of June 18 2026 |
| What each dashboard number means, limits of events, experiment rules | Roblox docs, same date |
| 28 day window, split into three periods | Roblox newsroom, June 15 2026 |
| Impression counting changed on Oct 12 2026 | Roblox announcement. Some developers in the thread saw larger drops than Roblox described |
| D1, D7, D30, visit length across big games | GameAnalytics 2026: 500+ games, over 1M monthly players together. **Big games only.** The table by visit length is from their 2025 report |
| Luck tables, days per player, players needed | Worked out here with standard formulas (95% range, 80% chance to spot it) |

## Fair, with a catch
| What | The catch |
|---|---|
| Results of tests shown at RDC 2025 | Read from a transcript with automatic captions. Check the video before you quote a number |
| "1 in 4 tests raises playtime, about 5%" | Roblox's own count. Developers who test a lot are better than average |
| How fast hits fade, weekday pattern, event lift, best months | ROLearn, from public player counts. The +82% for small games rests on 36 events, and people run events when something's going on anyway |
| Regional prices +4 to 10% | Roblox's analysis of the 2,500 largest games, as told by a news site |
| Update days of the best games | Their public pages. Read in Christmas week |

## Weak, use as a rough picture
| What | Why |
|---|---|
| First session numbers (95, 87, 65%) and "20% bounce is too high" | One developer's games, from videos |
| Play through rate of 1.6%, 4.2%, 10.2% | One developer's dashboard, before the counting change |
| Player counts, money and visit length on RoTerminal | Outside estimates |
| Everything marked [Guess] | My judgment |

## Left out on purpose
- **"RPGs have 35% D1" and tables like it.** They come from a site about promoted games with no method given. ROLearn took its own genre table down because no public source holds up.
- "20% D1 is good, 40% is great". Not true for normal Roblox games.
- Tricks that work by fooling people, even where they sell.

## Old notes in this repo that are now out of date
- Under 16 gate of 500 players: it's 100 highly engaged players in 60 days.
- "Qualified play through rate" as the main signal: replaced in June 2026.
- D1 15% as a pass mark for the boxing game: that's the top tenth for its visit length.

## What I couldn't check
- No game of Daniel's was opened and none of his own numbers were used.
- The `Tracker` script ran with stand-ins, not inside Roblox.
- No other AI has worked with the handbook yet.
- Two Roblox announcements (June algorithm post, managed pricing) wouldn't open tonight. The same facts come from the docs, the newsroom and the staff Q&A.

## Best places to look again
[Roblox Discovery page](https://create.roblox.com/docs/discovery) once a month, the announcements part of the developer forum when a chart jumps, and the [GameAnalytics report](https://www.gameanalytics.com/reports/2026-roblox-report) once a year.
