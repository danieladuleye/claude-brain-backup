STUDIED 2026-12-14
# Why Roblox CCU Lies (`AlvinBlox`): `Zero CCU Test`, D7 evergreen retention, and regional purchasing power
10:11 (611.1s) long, 30 fps. Data-backed Roblox game-selection breakdown (also in `blender_roblox_modeling`) explaining why peak concurrency misleads developers into building doomed clones.

## What the frames show
- **0:00–2:14 (CCU vs Monetization & Regional spend):** contrasts `500 CCU` high-monetization games vs `10k CCU` unmonetizable puzzles, citing Roblox Q3 shareholder data that **US/Canada spend >7x more per active user than APAC** (hence Regional/Managed Pricing).
- **4:28–8:57 (Finite progression cliffs & Roblox evergreen shift):** shows finite-content games burning through Roblox's `~1.8M` daily spenders (`out of 138M DAU`) and crashing after peak, noting Roblox leadership's shift toward rewarding **D7/evergreen retention** with impressions even at the cost of near-term monetization.

## Technique (my words)
1. **Run the `Zero CCU Test` before cloning any trending game:** ask *"If I saw this game at 0 CCU before launch, would I still spend weeks building it — and why would a player come back next Tuesday (`D7`)?"*
2. **Never copy a front-page game off a single CCU snapshot:** check historical CCU curves (`CCU Check`) before committing weeks.
3. **Design evergreen replayable loops + regional-friendly monetization from Day 0.**

## What I take / fix
- **Always validate `D7` comeback reasons + historical CCU curve before committing dev weeks** (`success-formula` gate).
- Enable **Regional / Managed Pricing** and focus on **D1/D7 retention & average playtime**.
