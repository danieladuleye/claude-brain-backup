STUDIED 2026-12-14
# Why Roblox CCU Lies (`AlvinBlox`): `Zero CCU Test`, D7 evergreen retention, and regional purchasing power
10:11 (611.1s) long, 30 fps. Data-backed Roblox game-selection breakdown (`AlvinBlox` / `CCU Check`) explaining why peak concurrency misleads developers into building doomed clones.

## What the frames show
- **0:00–2:14 (CCU vs Monetization & Regional spend):** contrasts `500 CCU` high-monetization games vs `10k CCU` unmonetizable puzzles (`0:00.0`), citing Roblox's Q3 shareholder data that **US/Canada spend >7x more per active user than APAC** (`2:14.3`: `$4.99` = `8.2%` vs massive emerging-market wage ratios; hence Roblox Regional/Managed Pricing).
- **4:28–8:57 (Finite progression cliffs & Roblox evergreen shift):** shows finite-content games burning through Roblox's `~1.8M` daily spenders (`out of 138M DAU`, `4:28.6`) and crashing after peak (`8:57.3`), noting Roblox leadership's shift toward rewarding **D7/evergreen retention** with impressions even at the cost of near-term monetization.

## Technique (my words)
1. **Run the `Zero CCU Test` before cloning any trending game:** ask *"If I saw this game at 0 CCU before launch, would I still spend weeks building it — and why would a player come back next Tuesday (`D7`)?"*
2. **Never copy a front-page game off a single CCU snapshot:** check historical CCU curves (`CCU Check` / `RoMonitor`) — vertical spikes that collapse in 3 weeks finish dying before your clone even ships.
3. **Design evergreen replayable loops + regional-friendly monetization from Day 0**, avoiding finite `30-minute` linear progression cliffs.

## What I take / fix
- **Always validate `D7` comeback reasons + historical CCU curve before committing dev weeks** (`success-formula` gate).
- Enable Roblox **Regional / Managed Pricing** and focus heavily on **D1/D7 retention & average playtime** since the recommendation algorithm explicitly weights evergreen engagement.
