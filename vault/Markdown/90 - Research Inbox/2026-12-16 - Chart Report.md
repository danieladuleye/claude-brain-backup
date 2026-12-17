---
tags: [chart-report, night-shift, 2026-12-16]
status: active
snapshots: [2026-12-16-1.json, 2026-12-16-2.json (running when the run was cut off)]
---

# Chart Report: 2026-12-16

Source: Roblox explore API (computer-ca, phone-ca, computer-us, high_end_phone-us), games and votes APIs, passes API. Snapshot 1 was taken at about 12:04 local, midday on a mid-December Wednesday. The diff base, 2026-12-04, was taken at about 00:36, at night. **Time-of-day factor:** established games (made before June, over 5k CCU) are 1.43× higher tonight (median of 89 games), so raw CCU gains are inflated. The adjusted figures divide by 1.43. Raw lists are in the scratch folder: `C:\Users\Eriol\night-shift-practice\2026-12-16\` (brief.txt, newgames.txt, movers.txt, diff.txt). 1,515 rows were added to history.csv.

## Movement (adjusted for time of day)
| Game | 12-04 → tonight | Adjusted | Note |
|---|---|---|---|
| [[Anime Pixel Legends]] | 14k → 1.31M | 65× | #1 Top Playing. **Mostly alt and bot farms**, see lesson 1 |
| [[Patrol Sim]] | 3.2k → 35.9k | 7.9× | now #4 Trending; the lane's originator beat its copy Lifeguard Sim |
| Hammer Million Nails | 1.4k → 10k | 4.8× | 93.5 favourites per 1k visits, the highest tonight |
| 911 operator simulator | 3.6k → 20.7k | 4.1× | emergency-job lane is heating up |
| [[Roburbia]] | 13.6k → 60.8k | 3.1× | baby-raising progression update |
| Ragdoll Soccer | 13.5k → 52.8k | 2.7× | physics plus a loved setting |
| [[Link Start]] | 2.4k → 9.6k | 2.8× | SAO-style, permadeath |
| **Fallers:** Throw a Friend for Monsters | 16.2k → 3.1k | 0.13× | For Animals noun-swap copies are dying |
| [[Throw Food For Animals]] | 69.8k → 27k | 0.27× | wave parent decaying |
| [[Anime Champions X]] | 18k → 9.8k | 0.38× | content caught up in about 2 weeks |
| [[Crash Engine]] | 19.6k → 13.2k | 0.47× | first-wave crash sandbox fading |
| Gone from the charts | Steal with Spider Arms 46k, Tap Sim REBORN 41k, One Block Horrors But Gun 39k (relaunched as [[Horror One Block]]), [[Realistic Ragdoll Traps]] 23.5k → 1.8k live, Throw a Seed, Shoot Arrows For Animals, Cast For Fish | | |

**New tonight (not charted 12-04):** [[Road to Area 51]] 91k, [[Chop a Tree and Grow an Egg]] 72k (98%), [[Build an AI]] 69k, [[Real Plane Damage]] 29k, [[Horror One Block]] 26k, [[Clean a Pool]] 26k, [[Ragdoll Prison]] 25k (59%), [[Hideout]] 25k, [[DONT SLIP]] 23k, Anime Pixel Defense 23k (99%), [[Bike Engine]] 22k (#1 UAC), [[Survive the Liminal Train]] 16k, [[Flood a House]] 16k (96%), [[Reverse Tower Defense]] 15k, [[Advanced Engine Simulator]] 15k (95%).

## Waves
- **Forming:** "physics plus a setting kids already love" (soccer, plane, bike, prison). See [[_Wave - Crash physics and engine sims 2026-12]]. Also **build a machine, then a test pays** ([[Build an AI]], [[Advanced Engine Simulator]]), and **fill your own space to 100%** ([[Flood a House]], [[Dig the Desert]], [[Clean a Pool]]).
- **Turning over:** the For Animals throw clones lost 80–99% in 3 weeks. The players moved to the games that changed the input ([[Snipe For Animals]] 203k, now #11 Earning; [[Throw An Egg Into Space]] 71k). Snipe copies have started (Be a Sniper 13.9k, Snipe For Cars 5.7k). See [[_Wave - For Animals clones]].
- **Dying:** generic ragdoll toy boxes and gory sandboxes. 6 of the 11 biggest dropouts now show "[TITLE UNAVAILABLE]".

## 5 lessons
1. **Don't trust a CCU spike. Check favourites per visit and Top Earning.** Anime Pixel Legends' 1.3M comes from codes locked behind player level plus tradeable units. That makes every new account worth money, so people run 30–40 AFK alts and sell them. Favourites are 0.7 per 1k visits, and backlash videos call it "250K bots". If Daniel ships codes or trading, limit them by account age or playtime. (Agent A note, Chrisu guide 128k views.)
2. **Changing the input beats swapping the noun.** Every throw-for-X noun swap died within about 3 weeks. Snipe (aim instead of throw) and Egg (the egg is what you throw) hold about 274k CCU between them. Reverse Tower Defense's true rule flip reached 15k on the title alone, but sits at 4.0 favourites per 1k because the minute-to-minute play didn't change. ([[_Wave - For Animals clones]], [[Reverse Tower Defense]])
3. **Visible progress in the world gets the high favourite rates.** Dig the Desert 53.5 per 1k, Musket Defender 35, Flood a House (water rises room by room, furniture floats, a % meter, appliances become income), and Jazz Band's live crowd. Menu-and-RNG games sit at 4–5. ([[Flood a House]] transcript kWlveZtDu_M, [[Dig the Desert]], [[Musket Defender]])
4. **Daniel's 11-05 egg ruling is contradicted by tonight's data.** This is not a pitch. Two egg games sit at about 71k each, Chop a Tree and Grow an Egg at 98% likes, and each one gives the egg a new rule (you grow it by feeding; you throw the egg itself). The lane isn't closed, but copies are. ([[Chop a Tree and Grow an Egg]])
5. **The originator of a lane beats its follower when it adds decisions.** Patrol Sim (the studio that made Firefighting Sim) let you choose how each call ends, and it climbed to #4 Trending. Lifeguard Sim, the noun-swap follower, fell to #89 in Simulation. ([[Patrol Sim]])

## Pitches
**Nothing passes every rule tonight.** These two came closest, and the rules each one fails are named:
- *"One object, many part slots, a test button that pays, and a risk of breaking it"* (the shape of Advanced Engine Simulator and Build an AI). It fails the loved-noun and model rules: engines or PCs either need detailed models or copy Build an AI directly. It also has no flipped rule yet.
- *"Fill your own space to 100%, and the room visibly changes"* (Flood a House). Any version I could think of is a noun swap of Flood a House or Clean the X, so it fails the originality rule.

## Not done
- The session-length calculation (Little's law, `session.py`) didn't run, because snapshot 2 was still running when usage ran out.
- Notes from agents B (Build an AI, Teach AI to Drive, Feed a Million People, Burn Every Pixel, Roll a Username) and G (Flood a House, Anime Pixel Defense, Claws in Suits, Hammer Million Nails, Grow Every Bite 2, Build Your Dreams) may or may not have landed in the library. Links to them above may be empty.
- YouTube IP-blocked transcripts partway through, and Reddit returned 403 or 429 all night.
