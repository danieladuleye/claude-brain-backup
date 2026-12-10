---
tags: [roblox, research-inbox, game-design, pitch, chart-review]
status: unverified - proposals, not approved; chart and search numbers are a one-night snapshot
reviewed: 2026-11-05
---

# Overnight idea round: three pitches

> **Daniel's verdict, 2026-11-05: Pick 1 is rejected.** "Anomaly" makes players think of Halloween and creepypasta, and the egg niche is flooded by Steal an Egg copies, so nothing with eggs will break out or last. **Lesson:** a high survival rate in search doesn't mean a lane is open when one mega-hit's copies are flooding it. Count recent launches too. Crack a Safe is now the lead pitch.

Daniel asked for the best simple idea I could find while he slept, judged against everything we've learned. Nothing here is approved. Every number below came from the live Roblox charts and native search on the night of 2026-11-05 (raw data and the scripts that pulled it: `Research Libraries/Roblox_Chart_Snapshot_2026-11-05`). Search results are ranked by popularity, so the hit rates lean high. Use them to compare lanes, not as odds.

Rules this round was screened against: [[game-goal-and-pitch-gate]] (the 10-point gate), the concept graveyard, no party/casual, solo-first, ships in about a week, no creature modelling, updates add systems, saturation counted by titles and recent releases, start from fanbases where reskins still get played, Explode/Last/Earn.

## What the data said first

**1. Picking a noun no longer works.** Every obvious "verb + trending noun" combo I checked has already been tried, mostly by dead games:

| Combo | Titled games found | Best CCU |
|---|---|---|
| Kick an Egg (the KaLB + egg mashup) | 8 | 47 |
| Lasso a Pet / Animals / Stampede | 16 | 291 |
| Skydive / Glide / Ski / Cannonball for Eggs | 7 | 81 |
| Sell a Million Chickens / Lemonades / Clothes | 3 | 142 (only Sushi works, 9.3k) |
| Cook Eggs [Anomaly] | 1 | 37 |

So a pitch has to win on the mechanic and the loop, not on being first to a word. Never claim "nobody's done this".

**2. Which lanes let new games survive.** Share of titled games found in search at 500+ CCU:

| Lane | Titled | 500+ | 2k+ |
|---|---|---|---|
| egg | 89 | 41 (46%) | 18 |
| anime | 98 | 34 (35%) | 18 |
| anomaly | 47 | 9 (19%) | 6 |
| treasure | 35 | 5 (14%) | 1 |
| clean | 65 | 9 (14%) | 4 |
| dig | 49 | 6 (12%) | 2 |
| throw | 49 | 4 (8%) | 2 |
| slime | 57 | 1 (2%) | 0 |

Egg is the fanbase Daniel asked for, where reskins still get played: Steal An Egg 750k, Break and Steal an Egg 125k, Bike For Egg 21k, Climb For Animals Eggs 15k, Fake an Egg 15k, Steal Eggs From Tsunami 7.3k, Detect and Steal an Egg 6.2k, Hack Vault for Eggs 5k, Chop and Steal an Egg 4.4k. Anomaly job sims are the other strong one: Sell Fries [Anomaly] 19.5k, Animal Hospital (Anomaly) 11k six months after launch, Clone Baby Care (Anomaly) 6.7k, Ice Cream Shop [Anomaly] 5.7k.

**3. What lasts, not just what spikes.** Simple games still big months later: Kick a Lucky Block 10k at 7 months, Ride a Pet 9.2k at 7 months, Drill to Earth's Core 7.6k at 8 months, Chicken Farm 3.2k at 5 months, Dig to Escape 2.8k at 12 months, Prospecting! 2.5k at 18 months.

**4. The egg trend is a timing risk.** Steal An Egg launched July 25 and is still climbing (714k to 752k during this session). Tizzy's warning still stands: front-page reskins can die within a month. A pitch that leans on the trend needs a mechanic that survives if the trend fades.

---

## Pick 1: Egg Hatchery [Anomaly] 🥚 (my recommendation)

**The sentence:** every egg you judge right hatches an animal that earns money; every egg you get wrong hatches something that hunts your farm at night, and if you catch it, it becomes your most valuable exhibit.

That fuses the two lanes with the best survival rates (egg and anomaly) through one real mechanic nobody in either lane uses: **egg candling.** Farmers hold an egg up to a bright lamp and the shell goes see-through, showing a shadow of what's growing inside (that's real; hobbyist candling guides describe veins, a dark shape and movement). In the game, the label on the egg says what it should be, the shadow shows what it actually is, and the player decides.

### The gate

1. **Microgenre and proven desire.** An anomaly job sim (spot the wrong thing) fused with egg-hatching collection. Both desires are proven this month: hatching animals (the egg lane above) and the spot-it-before-it-gets-you tension (Animal Hospital, Sell Fries).
2. **First 30 seconds.** You spawn in a small barn at dusk. A crate of eggs sits under a lamp. The prompt says "Hold it up to the light." Tap: the egg goes translucent and shows a curled-up puppy. The label says Puppy. Hatch: crack, pop, the puppy trots into your pen and money starts ticking up. The second egg says Bunny, but the shadow has six legs and turns its head toward you. A whisper plays. The prompt now offers Incinerate. Within half a minute the player has hatched, earned, and caught their first anomaly.
3. **The repeat.** Take an egg, candle it (drag or thumbstick to turn it, because some anomalies only show from one side), then Hatch, Incinerate, or later Quarantine. Feedback: crack animation, coin burst, pen fills up. Wrong calls don't end the run. They create the night shift.
4. **What changes between sessions.** Each anomaly is a small rule module, not a model: too many legs, two heads, eyes that glow on the lamp, a heartbeat at the wrong speed, a shadow that moves while you aren't looking, a label that's been scratched out and rewritten, an egg too heavy for its size (it wobbles), a shadow bigger than the egg, a duplicate of an egg you already hatched, an egg that hums, warm versus cold lamp colour, and crack lines that spell something. Crate tiers unlock new rules, so session 4, 12 and 20 each meet anomalies the player hasn't learned yet. That makes it a situation generator, the cheapest of the three 20-hour engines.
5. **Rewards you can see.** Hatched animals fill pens and walk around your farm. Rarity comes from the crate tier and mutations (Golden, Rainbow, Shiny). Captured anomalies go into containment cells as the Anomaly Index. They pay the most and sometimes break out, which is the risk.
6. **Reason to come back tomorrow.** Incubators keep running while you're offline. When you log in: "Your eggs hatched overnight. One of them wasn't right." Find it before it gets loose. Plus a daily rare crate.
7. **Exact-loop competitors (search 2026-11-05):**
   - [Animal Hospital (Anomaly)](https://www.roblox.com/games/78515283254292), 11k: same vigilance loop, judging patients. We judge eggs and keep the result as a collection.
   - [Sell Fries! [Anomaly]](https://www.roblox.com/games/94891079210424), 19.5k: tycoon by day, anomaly by night. Closest structure to ours.
   - [Fake an Egg](https://www.roblox.com/games/97289366402005), 15k: some eggs are fake, but it's social deception between players. Ours is solo inspection.
   - [Clone Baby Care (Anomaly)](https://www.roblox.com/games/87346021451395), 6.7k, and [Ice Cream Shop [Anomaly]](https://www.roblox.com/games/89178939262183), 5.7k: the "[Anomaly]" tag on a job keeps getting players.
   - Cook Eggs [Anomaly] is at 37 CCU. That's the direct collision, and it shows eggs plus anomaly alone don't sell. Candling is the difference.
8. **Real asset and code scope.** Animals come from his `67 Animal Pack.rbxl` (license still to check). The silhouette is a clone of the animal model in solid black inside a semi-transparent egg, with a PointLight behind it, so it's real 3D with no new art. Anomalies are scripted edits of the same models: duplicated head, stretched limbs, swapped eyes, scaled up. Eggs are spheres; the barn is Plastic parts. Code: candle view (camera plus rotate), a three-button decision, hatch animation, pens with income (reuse the Split a Slime / Roll a Slime plot and income services, KaLB economy laws), anomaly rules as ModuleScripts, the night roam (wander and flee, no pathfinding; capture by flashlight raycast), saves and offline incubation. **The one hard pillar** is a candle view that reads clearly on a phone screen.
9. **Solo and devices.** Fully solo. Friends can join your farm: one holds the lamp while the other reads the manifest, and they hunt together at night. That helps the co-play signal but is never required. Phone: tap to candle, drag to rotate, three big buttons. Console: thumbstick rotates, face buttons decide, rumble on the heartbeat. Night uses the Lighting tween that Performance Mode already owns.
10. **Unknowns, kill conditions and the prototype.**
    - **Prototype (2 to 3 days, no economy):** one barn, one lamp, 8 eggs, 3 anomaly rules, Hatch and Incinerate, one night hunt.
    - **Kill it if** fewer than 6 of 10 strangers start a fourth crate without being told to, if phone testers can't see the anomaly in the candle view after two lamp redesigns, or if the thumbnail's CTR stays below the genre median after three variants.
    - **Unknowns:** whether the egg trend lasts; anomaly saturation (47 titled and rising); the animal pack's license; and whether Daniel reads it as "seasonal horror". It isn't seasonal, and he named anomalies as something players want.

**Money shot and thumbnail:** a hand holds an egg up to a lamp, and the shadow inside has far too many legs. Title tag: [Anomaly]. A seven-year-old gets it instantly.

**Updates add systems, not more of the same:** new anomaly rules, new crate tiers with their own rules, Blood Moon nights (rarer eggs, more anomalies), a quarantine lab where you study captured anomalies to unlock lamp upgrades.

- **EXPLODE: pass (hypothesis).** Two proven tags in the title, a thumbnail that reads at a glance, and the fantasy lands in the first 10 seconds.
- **LAST: plausible, unproven.** Anomaly rules rotate, there are two indexes, incubators run offline and nights escalate. The risk is fatigue once the rules are learned, so new rules have to keep coming. That's code, which is cheap.
- **EARN: fits.** Lamp upgrades and extra incubators sell time; cell and lamp skins sell expression; a Night Vision pass sells convenience. Rare crates are paid randomness, so they need odds disclosure and PolicyService checks. Never sell auto-candle, because that would sell the game away.

---

## Pick 2: Crack a Safe! (no creatures, emptiest lane)

**The sentence:** every safe you crack drops loot that earns from your shelves, which buys tools that crack bigger safes with rarer loot.

- **Microgenre:** a break-it-open collector tycoon. It's the Break and Steal an Egg loop (break a container with a tool, reveal, place, earn) with no stealing and no creatures.
- **First 30 seconds:** a small safe drops off a truck at your vault. Tap to drill: sparks, a progress ring, the door blows off, cash and a gold bar spill out. The bar flies onto your shelf and starts paying. The next safe is bigger and needs Drill 2, and you can afford it.
- **The repeat:** safes arrive on a conveyor with their tier and mutation visible (Rusty, Golden, Frozen, Diamond). Tap to drill. An optional dial minigame lets you feel the click (haptics on phone and console), and a Perfect Crack doubles the loot. Skill pays a bonus and never blocks the reward.
- **Session variation comes from the lock types, which are rules, not art:** dial, keypad (guess the code from clues), laser timing, time-lock, frozen (melt first), booby-trapped (cut the right wire).
- **Social:** every 10 minutes a giant Bank Vault spawns and the whole server drills it together. One player can finish it alone, just slower.
- **Assets:** about 30 loot items across 6 tiers, using his palette-atlas low-poly pipeline. The gold bar, ores and pickaxe already exist. Recolours and mutations stretch them.
- **Competitors:** 6 titled games found, best 2 CCU (Break Safes For Veritys and Break The Safe are both near zero). Parents: [Break and Steal an Egg](https://www.roblox.com/games/114326934417838) 125k, [Cut a Rock](https://www.roblox.com/games/113742027864370) 15.6k (cut a rock to reveal what's inside, with an index), [Hack Vault for Eggs](https://www.roblox.com/games/123673291357707) 5k, [Storage Hunters: Open World](https://www.roblox.com/games/98800969324557) 8k.
- **Risks:** the noun has no proven demand, and the graveyard says no "generic vault heists with dull loot". This isn't a heist, but the loot has to be stuff kids already want. 30 meshes is real modelling work.
- **Kill it if** its thumbnail loses a CTR test against Pick 1's, or strangers stop caring about the loot by minute 10.
- **EXPLODE:** strong image (a golden safe door blown open, treasure spilling out). **LAST:** medium; it runs on a content ladder, and that costs art. **EARN:** good: drill power, luck, extra shelves, VIP.

---

## Pick 3: Metal Detect the Beach 🏖️ (evergreen, slow burn)

**The sentence:** every treasure you dig up pays for a better detector that hears deeper and rarer signals, and the tide keeps putting new treasure on your beach.

- **Microgenre:** a treasure-finding collector in the [Prospecting!](https://www.roblox.com/games/129827112113663) line, which is still at 2.5k after 18 months.
- **First 30 seconds:** you stand on a beach holding a detector. The beep speeds up as you walk. Tap to dig and a coin pops out. Ten steps away there's a stronger signal: a ring. Sell at the pawn hut, then buy a deeper detector.
- **Situation generator:** every few minutes the tide washes in new finds and fills dug holes (the same reset idea that drives [Clean the Moon!](https://www.roblox.com/games/76678170614451) and [Sweep The Moon](https://www.roblox.com/games/109576450376407)). Storms bring shipwreck cargo. Tone skill: iron junk and gold sound different, which is a light spot-it mechanic, and better detectors show depth and an ID.
- **Collection:** a museum shelf on your plot pays out, and finds fill an index. New beaches: tropical, arctic, volcanic, Moon.
- **Competitors:** 6 detector-titled games, best 72 CCU. [Detect and Steal an Egg](https://www.roblox.com/games/135069647210029) at 6.2k shows the detector verb pulls players.
- **Risk:** detecting games off Roblox are small (Treasure Hunter Simulator gets mixed Steam reviews), and a calm sim may not explode. **EXPLODE:** weaker than Picks 1 and 2. **LAST:** strong, from tides, weather and the index. **EARN:** detector tiers, luck, auto-dig pet.

---

## My call

Prototype **Pick 1** first. It's the only one where both halves are proven this month, the core action is new to both lanes, content costs code rather than models, and the art already exists in his asset library. If the animal pack's license fails, or Daniel rejects anything horror-adjacent, run **Pick 2** next, because it needs no creatures at all. Keep Pick 3 as the evergreen backup.

## Added to the graveyard from this round

Kick an Egg, the lasso lane, "Sell a Million [X]" as a title formula, and verb-for-eggs swaps with no loop change (skydive, glide, ski, cannon, surf, bounce). Each had several attempts and none got past a few hundred CCU.

Related: [[2026-11-01 - Where Roblox ideas come from - creator sources]], [[2026-11-02 - ChatGPT research distilled]], [[2026-11-05 - Workflow scan - Blender, UI and shipping]].
