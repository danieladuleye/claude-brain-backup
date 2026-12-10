# Chart Report 2026-11-26 (night shift)

First night of the tracker, so there is no earlier night to diff against. Snapshots: `91 - Chart Tracker/snapshots/2026-11-26-1.json` (02:16) and `-2.json` (42.5 min later). `history.csv` is started. Movement below is only the 42-minute gap, so risers and fallers tonight are just rank wobble; real diffing starts tomorrow.

## Movement in the 42-minute gap (computer, CA)
- Top Trending: biggest climbers moved 3 ranks (Draw The Meme 54 to 51, New York Taxi Simulator 65 to 62). Biggest fallers: Barber Showdown 50 to 53, Fling Arena 70 to 73, Summon a Pet Army 86 to 89. One new entry, a drift/cars game.
- Up-and-Coming: no new entries. Fish for Secret Animals slid 49 to 54.
- Nothing meaningful. Treat tonight as the baseline.

## Session length (Little's law, 265 games over 1,500 CCU)
Median session is 16.0 min. Full table: `91 - Chart Tracker/2026-11-26-session-lengths.txt`.
- Steal An Egg 15.9, Throw Food For Animals 16.8, Throw a Seed 15.9, Shoot Arrows For Animals 18.0, Fish For Sea Animals 18.1.
- Long sessions are old collection or farm games: Pet Simulator 99 113 min, Fish It 79, Tap Simulator REBORN 70, Adopt Me 43, Anime Crusaders X 44.5.
- Short: The Great Build 4.6 (hourly-drip event), Steal a Brainrot 8.4, Night With Opah 7.7.

## Waves forming or dying
1. **Throw Food For Animals wave (largest live wave).** 8 derivatives in the snapshot hold 127.7k CCU, about 90% of the parent's 141k (see `92 - Game Library/_Wave - For Animals clones.md`). The parent is falling: 206k on 11-15 and 194.6k on 11-23 (vault memory) to 142k now. Clones launched Oct 29 to Nov 11 and none newer reached the charts, so entry is slowing. The one clone that changed the INPUT (Throw a Seed: timed tap plus garden growth) is the biggest at 30.7k. Pure noun swaps do slightly worse.
2. **Steal An Egg is deflating.** 573k now against about 1.17M on 10-29 (vault memory). Still about 4x the next game. Egg lane is closed for Daniel anyway.
3. **Ragdoll physics holds several of the top new games** (Hyper Realistic Ragdoll 47k, Ragdoll Soccer, Realistic Ragdoll MMA, Bloody Ragdoll). Banned for pitching, noted only.
4. **Rarest-answer trivia is already punished.** Dig Deep is Krillion renamed, 62.4% likes at #1 Trending, same band as the other copies.
5. **Roblox's own events can fake a hit.** The Great Build (44k CCU) is an official Roblox Presents Thanksgiving event, not organic demand.

## Five lessons tonight (with evidence)
1. **The Great Build is not a market signal.** Roblox-made, no passes, 1.475M badge awards out of 7.7M visits (19%); free avatar items drive it. Reusable idea is the FORMAT: shared global counter with milestones (1M/5M/10M/20M blocks) plus an hourly drip. Note: `The Great Build.md`.
2. **Changing the input beats swapping the noun.** Throw a Seed (tap timing plus grow) 30.7k vs Wake Up An Animal, a noun swap of it four days later. Notes: `Throw a Seed.md`, `Wake Up An Animal.md`.
3. **A real, licensed-feeling noun can carry a plain loop.** My Little Pony Card Opening: 98.4% likes, 9.5k CCU, real Kayou card line, four cheap QoL passes (30 to 75 R$), daily-streak calendar. Roblox licence flags are false, so IP risk, and Daniel calls the card lane dead. A signal about nouns, not a pitch.
4. **Culture-specific nostalgia nouns are cheap and loved.** Warnetopia (Indonesian internet cafe): 11.9k CCU, 94.1% likes, one 349 R$ pass; top comment "Pernah ke warnet ga?". Night With Opah: 98M visits in 37 days, mostly Malay and Indonesian audience.
5. **New games dominate the rising charts, old games dominate Revisited.** 76.3% of Top Trending and 95.8% of Up-and-Coming are under 45 days old, Top Revisited 0% (agent count, `_Chart anatomy 2026-11-26.md`). Dandy's World is #1 Revisited because of a 1.0 update on 11-20 backed by a 2.5M-view devlog.

Also: Stay the Night (95.6% likes, 9.9k CCU) has the best return engine of the survival group (rent from survivors, survivor collection, house upgrades); whether it is solo-playable is unverified.

## Pitches
**None tonight.** Every candidate fails a rule: Throw-clones are copies; The Great Build is an official event; Warnetopia needs a bespoke interior and props I can't confirm are cheap; card/pack games are dead per Daniel; Dig Deep, Name Them All, Symphony Orchestra, Half Punch and Chase a Storm need other players, ragdoll or tornado.
Seed for Daniel's taste call (not a pitch): Warnetopia shows a culture-specific real place plus one cheap pass can reach 94% likes.

## Game notes touched (all in `92 - Game Library`)
The Great Build, Throw a Seed, Clean The Ballpit, Half Punch, Wake Up An Animal, Shoot Arrows For Animals!, Fish For Sea Animals, Fish for Secret Animals, Throw a Friend for Monsters, Cast For Fish!, Net a Fish!, _Wave - For Animals clones, Warnetopia Internet Cafe, Barber Empire, My Little Pony Card Opening, Ant Evolution, Symphony Orchestra Simulator, Be The Biggest Streamer, Dig Deep UNLIMITED, Name Them All, Stay the Night, 100 Miles Down the River, Chase a Storm, In This World, Dream.exe, Steal An Egg, Throw Food For Animals, Dandys World, Hyper Realistic Ragdoll, BloxNG CRASH PHYSICS, NIGHT WITH OPAH, _Chart anatomy 2026-11-26.

## Not verified
- YouTube transcripts were blocked (IP block and 429) and Reddit fetches were blocked, so player feedback is thin and many loops come from descriptions, pass text and video titles, not gameplay.
- Only The Great Build got frame-level clip study.
- The top-30-per-chart study was not completed; about 32 games covered.
