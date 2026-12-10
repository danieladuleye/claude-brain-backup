---
tags: [roblox, research-inbox, game-design, player-taste, game-feel]
status: unverified - one-night data snapshot plus web sources; favourites can be bought with in-game rewards
reviewed: 2026-11-05
---

# Public taste map: what players love right now

Daniel asked me to research what the public finds satisfying and addictive, separately from his own taste. Two sources: what players do on Roblox (votes and favourites), and outside research on game feel and reward psychology.

## Signal 1: what Roblox players favourite

The metric is favourites per 1,000 visits, multiplied by like rating. Sample: 235 games created since April 2026 at 800+ CCU (charts and the favourites API, 2026-11-05). The median is 6.9 favourites per 1,000 visits.

**Caveat:** some games pay in-game rewards for favourites ("new code at 5k favorites"), so the ratio is inflated in places. Treat it as a hint, not proof.

| Game | Fav/1k | Rating | CCU | Its fantasy |
|---|---|---|---|---|
| Scare Your Neighbor | 137 | 98.5% | 9.3k, then 15.9k later the same night | Prank the neighbourhood: knock, scare, steal the package |
| Lumber Empire | 120 | 91.5% | 2.7k | Own a production empire |
| Raise The Biggest Family | 106 | 73.7% | 9.0k | Care for kids who grow while you're offline |
| Steel Fighters | 80 | 90.9% | 8.5k | Build robots from mixed parts of 100+ robots |
| +1 Ride to Fight | 62 | 99.2% | 2.7k | Your pet is your mount and your weapon |
| Pocket Landlord | 67 | 88.9% | 2.3k | Decorate apartments, collect rent |
| Steal a Superpower! | 54 | 99.2% | 4.1k | Open packs of superpowers, beat bosses |
| Tame An Animal | 54 | 98.2% | 1.2k | Tame and keep wild animals |

**Pattern (inference):** almost every most-loved game runs on a chassis players already know: treadmill or training, a base, income, rarer drops, rebirth. What's new each time is the **fantasy**: pranking neighbours, raising a family, building robots, riding your pet into battle. Players reward a fresh fantasy on a familiar chassis. Swapping a noun on a template doesn't do it ("+1 Domain Expansion": 45 CCU), and neither does a fresh fantasy on a clunky core (the soccer managers, per Daniel).

## Signal 2: what research says makes play satisfying

- **Juice:** extra feedback that adds nothing to the mechanics (sound, haptics, particles, animation). In a study of 113 players, people preferred the versions with expert-crafted juice ([Pichlmair & Johansen survey](https://arxiv.org/pdf/2011.09201), [Kao et al., CHI 2024](https://people.csail.mit.edu/dkao/pdf/3613904.3642656.pdf)). Players also enjoyed games less when the response to their input was unreliable. Responsiveness first, then juice.
- **Impact feel** in action games is a studied set of features (hit-stop, shake, knockback, sound) ([arXiv 2208.06155](https://arxiv.org/pdf/2208.06155)).
- **Satisfying mobile hits** share physical cause and effect with strong sound: slicing (Slice It All), sand and ball physics, cleaning (PowerWash), and tidying up (Unpacking) ([roundup](https://tummygames.com/blog/most-satisfying-games-mobile)). These are editorial lists, so the evidence is weak.
- **Variable rewards** (unpredictable drops) are the most reliable hook in behavioural psychology. Near-misses did not feel rewarding in a 2021 video game experiment ([Finserås et al.](https://irep.ntu.ac.uk/id/eprint/36202)), so "almost got the secret" animations aren't a free win.

## Lanes the love points to, checked for floods (native search 2026-11-05)

| Lane | Titled games | Launched in 90 days | Best follower |
|---|---|---|---|
| Prank or scare NPCs | scare 3, prank 6 | 6 | 19 CCU. **Only Scare Your Neighbor has players; nobody has copied it successfully yet.** |
| Build a robot or mech from parts | robot 20, mech 19 | 17 | Build A Mech 3.5k, Create a Robot Fighter 2.6k. It's filling up. |
| Ride your pet or animal | 21 | 16 | Several at 3k to 26k. Crowded, and it's the egg and pet world. |
| Superpowers | 17 | 9 | Superhero Arena 8.3k, Steal a Superpower 5.6k. Mid. |

## Next step

Tear down Scare Your Neighbor properly from gameplay video before any pitch. Fan wiki so far: knock on the door, scare the neighbour (a Scare stat versus the target's chance), grab the package and run (the Speed stat helps you escape), and minions at your base break packages into items you sell. Trainers: a treadmill for Speed, a Scare Trainer for Scare. Scare Costumes are training multipliers at a mirror ([wiki guide](https://scare-your-neighbor.wiki/guide), [Sportskeeda](https://www.sportskeeda.com/roblox-news/scare-your-neighbor-a-beginner-s-guide), [Roblox page](https://www.roblox.com/games/124710677460732)). Still unknown: what the items are, and whether the scare itself is satisfying to watch.

Related: [[2026-11-05 - Anime and soccer winners teardown]], [[research-before-claiming-loops]].
