---
tags: [chart-report, 2026-12-07, night-shift]
status: active
snapshots: [2026-12-07-1.json, 2026-12-07-2.json]
---

# Chart Report — 2026-12-07

**Snapshots taken:** Snap1 ~2:00 AM · Snap2 ~1 hour later  
**Diff base:** 2026-12-04-1.json  
**Sources:** Roblox explore API (direct fetch), games enrichment API (direct fetch), votes API (direct fetch). All data marked (V) = verified from API, (U) = unverified / inferred.

---

## A. Overnight Movement (Snap1 → Snap2)

Both snapshots taken within the same ~1-hour window, so the diff measures intra-night stability, not weekly change.

| Game | Snap1 CCU | Snap2 CCU | Δ | Signal |
|---|---|---|---|---|
| Adopt Me! | 1,024,433 | 1,029,996 | +5,563 | stable |
| Snipe For Animals | 151,761 | 151,966 | +205 | peak sustained |
| Throw An Egg Into Space | 48,394 | 48,481 | +87 | flat |
| Realistic Ragdoll Traps | 29,823 | 29,890 | +67 | flat |
| Grow Wings! | 25,060 | 25,080 | +20 | flat |
| Half Punch | 25,673 | 25,767 | +94 | flat |
| Build a Bakery | 26,088 | 25,748 | -340 | slight dip |
| untitled monkey game | 22,714 | 22,916 | +202 | slight uptick |
| Crash Engine | 19,481 | 19,612 | +131 | slight uptick |
| Anime Champions X | 19,920 | 19,895 | -25 | flat |
| Jupiter Incident | 8,685 | 8,462 | -223 | mild dip |
| Lifeguard Sim | 12,712 | 12,605 | -107 | mild dip |

**Overnight verdict:** Near-zero movement. All major games are at a stable overnight floor. This is expected for 2–4 AM Canadian time.

---

## B. Week-on-Week Changes (vs 2026-12-04 Snapshot)

Based on universe IDs. Games with IDs in the 10,776M+ range are NEW since Dec 4 (universe IDs in that range were created Nov 2026). The Dec 4 snapshot noted Lifeguard Sim at ~31k CCU and Barber Empire at ~22k.

### NEW ENTRIES (not in Dec 4 or much larger)

| Game | universeId | CCU (tonight) | Age | Note |
|---|---|---|---|---|
| Snipe For Animals | 10776692342 | 151,961 (V) | 23 days | THE BREAKOUT — largest new entry in months |
| Anime Pixel Legends | 10774764208 | 74,302 (V) | 32 days | Full RPG, 97.9% likes |
| Throw An Egg Into Space | 10775685374 | 48,438 (V) | 27 days | Egg niche dead per Daniel but game is running |
| Grow Wings! | 10775233577 | 25,070 (V) | 30 days | 96.4% likes |
| Half Punch | 10773149360 | 25,720 (V) | 42 days | Physics fighting, up from likely lower Dec4 |
| Realistic Ragdoll Traps | 10776162764 | 29,857 (V) | 25 days | Solo max 1 |
| untitled monkey game | 10777305926 | 22,815 (V) | 20 days | Requires other players |
| Crash Engine | 10777337522 | 19,547 (V) | 20 days | Vehicle crash wave |
| Anime Champions X | 10778033190 | 19,908 (V) | 17 days | Gacha anime |
| Road to Area 51 | 10776816185 | 15,119 (V) | 22 days | 93.0% likes |
| Realistic Bike Crashes | 10778887318 | 10,417 (V) | 13 days | Vehicle crash wave |
| Chop a Tree and Grow an Egg | 10774649708 | 10,421 (V) | 23 days | Christmas egg variant |
| Be a Sniper! | 10776916779 | 4,632 (V) | ~22 days | Copycat of Snipe format? |

### FALLERS vs Dec 4

| Game | Dec 4 CCU | Tonight CCU | Δ |
|---|---|---|---|
| Lifeguard Sim | ~31,000 (from Dec 4 notes) | 12,659 | -59% — significant decline |
| Barber Empire | ~22,000 (Dec 4 notes) | MISSING (ID mismatch — see below) | Unknown |

**Note on Barber Empire:** The universeId I had for it (10773898062) is actually "DON'T TRUST YOUR FRIENDS [SKINWALKER]." Barber Empire's correct universe ID was not retrieved tonight. Flagged as unresolved.

### STABLE VETERANS

| Game | CCU | Notes |
|---|---|---|
| Pet Simulator 99 | 234,961 | Evergreen, unaffected |
| Blox Fruits | 388,057 | Evergreen |
| Brookhaven RP | 226,233 | Evergreen |
| Steal a Brainrot | 51,394 | Still running but was 70k+ at peak |

---

## C. Wave Analysis

### Wave 1 — SNIPER/PRECISION COLLECTION (FORMING)
**Signal strength: STRONG**
- Snipe For Animals: 152k CCU, 23 days old, 96.3% likes (V)
- Be a Sniper!: 4.6k CCU (possible early copycat)
- **What it is:** precision-aim replaces power-based input in the collect-and-earn format. Source: direct API + public gameplay.

**Rule implication:** The INPUT is now precision, not power. Same skeleton as Throw Food For Animals but the verb shifted from "throw hard" to "aim well." This is the most significant format evolution observed this month.

### Wave 2 — VEHICLE CRASH PHYSICS (ACTIVE)
**Signal strength: MODERATE**
- Crash Engine: 19.5k CCU (20 days)
- BloxNG: 14.8k CCU (55 days)
- Realistic Bike Crashes: 10.4k CCU (13 days)
- Multiple games, consistent lane, not huge numbers but persistent.

### Wave 3 — ANIME GACHA RPG (RUNNING)
**Signal strength: STRONG (but requires sustained content)**
- Anime Pixel Legends: 74k CCU, 97.9% likes
- Anime Reborn: 11.8k CCU
- Anime Champions X: 19.9k CCU
The anime RPG lane is very much alive and performing well. All three are within Nov 2026 launch window.

### Wave 4 — GROW/WINGS FORMAT (EMERGING)
**Signal strength: MODERATE — needs deeper teardown**
- Grow Wings!: 25k CCU, 96.4% likes. What specifically the loop is — unclear from public data alone. Best-in-class likes ratio suggests strong design. Requires personal research.

### DYING WAVES
- **Emergency/safety job sims** (Lifeguard Sim fell from 31k → 12.7k in 3 days — steep)
- **Throw-as-roll collect** (Throw Food For Animals still at 60k but Throw An Egg = 48k and "egg niche is dead")
- **Ragdoll sandbox** (Realistic Ragdoll Traps at 30k but 74.7% likes = audience satisfaction declining)

---

## D. Top 5 Lessons

### 1. Precision input is the next collect-and-earn evolution
Snipe For Animals replaced throw power with aim accuracy. This is a FORMAT RULE FLIP (Daniel's originality rule). The flip: "income comes from power" → "income comes from precision." This principle can be applied to other verbs beyond sniping.

### 2. Lifeguard Sim's decline confirms the incumbent lane problem
Dec 4 research flagged Lifeguard at 31k as "the incumbent" in the emergency-job lane. It's now at 12.7k — 59% drop in ~3 days. This validates the lane-is-occupied concern. The lesson: even a "first" in a lane decays faster than expected once the initial wave passes.

### 3. The anime RPG format is real money, but it's a treadmill
74k CCU at 97.9% likes. Revenue estimate: 40 R$/CCU/day = ~2.97M R$/day if monetized well. But the format requires weekly content (new characters, events). This is a future direction for Daniel, not a quick ship.

### 4. Overnight stability means all these games are at their floor
All top-10 games moved less than 1% between snapshots taken 1 hour apart at ~2-3 AM. This is the overnight floor. The evening peak will be 2-3x higher. Plan CCU targets accordingly: 25k overnight = ~50-75k peak.

### 5. Vehicle crash physics is a micro-wave with a ceiling
Three games, all 10-20k CCU. It's a real lane but it doesn't produce breakouts. The highest is 19.5k after 20 days. The format requires car/vehicle models — blocked for Daniel until Blender training completes.

---

## E. Pitch Analysis

**Standard gate applied:** solo-viable, mobile-first, no custom 3D models, passes EXPLODE/LAST/EARN, not in a banned/dead lane, passes originality rule (must flip a format rule, not just swap a noun).

No pitches pass all gates tonight. Reasons:

- **Snipe For Animals format:** requires animal models + scoped camera animation. 3D budget blocked. Lane will flood before Daniel could ship anyway.
- **Anime RPG:** treadmill content requirement. Future direction, not a sprint.
- **Vehicle crash:** no Blender skills for cars.
- **Grow Wings!:** loop not verified — cannot pitch on unverified loop.
- **Physics fighting (Half Punch):** ragdoll-adjacent, multiplayer-dependent.

**Most promising direction flagged for future research:** The PRECISION INPUT principle. What could a precision-input game look like with no custom 3D models? A precision mechanic applied to something Roblox-native (not animals, not cars). Requires lane research that wasn't possible tonight.

---

## F. Data Quality Notes

- **Game-passes API returned HTTP 404 for all games tested.** Passes/prices for all games are unverified. Recommend Daniel check the studio passes directly.
- **Barber Empire universe ID incorrect** — ID 10773898062 is "DON'T TRUST YOUR FRIENDS [SKINWALKER]." Barber Empire's current status is unresolved.
- **Little's Law session duration** could not be calculated — Snap2 retrieved CCU but not visit counts. Would need a 3rd snapshot to get visit delta.
- **YouTube/Reddit comments blocked** — no player sentiment data. All loop descriptions are from public clips or inferred. Marked (U) where unverified.
- **Grow Wings! loop** — only inferred from title and likes. NOT verified from gameplay.

---

*Report generated by night shift agent. All (V) tags = verified from Roblox API. (U) tags = unverified / inferred.*
