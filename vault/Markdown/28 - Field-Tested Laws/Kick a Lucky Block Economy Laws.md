---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (kalb-economy-laws)
---

# Kick a Lucky Block Economy Laws

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

Read straight out of `KICK A LUCKY BLOCK MODEL (1).rbxm` (in `C:\Users\Eriol\Downloads`, importable to ServerStorage to re-read). Adopted wholesale into **Steal** — see `my-evil-lair` lineage.

**The two laws that matter:**

1. **Start the numbers BIG.** KaLB's worst item pays 20/s, not 1/s. And the ladder is *shallow* — Common 20 → Mythical 250 is only **12.5× across six tiers** (~1.7× a step). A shallow ladder is why a Common stays worth looting after you've held a Legendary. A 50× spread makes low tiers literal junk.

2. **Anchor upgrade cost to the item's own income**, never a flat number: `cost = baseIncome × 20 × 1.5^(level-1)`. Payback is then identical (160s) at every rarity. A flat base cost is the classic bug — it makes low-tier upgrades worthless and high-tier ones free money.
   `baseIncome` **excludes** the mutation multiplier, so a lucky mutation makes every future upgrade 5× better value. Luck compounds.

**KaLB's real numbers:**
- Income tiers: Common 20-30, Uncommon 35-55, Rare 60-95, Epic 105-150, Legendary 165-210, Mythical 220-250. Several *named items per tier* on a gentle ramp (20/22/24/26/28/30) so every drop is a small upgrade.
- `INCOME_SCALING = 1.125` per holder level (small on purpose — you buy lots)
- Mutations: Normal 1, Golden 2, Diamond 3, Ruby 4, Neon 5
- Speed upgrade: `BaseCost 50, PriceMultiplier 1.25` — cheap enough to buy in the first minute
- Rebirth: cost `BASE × 2^rebirths`; +0.5× cash and +0.25× power each
- Sell value: `incomePerSec × 300` (5 minutes of income)
- VIP: 1.5× income

**How to apply:** run any new economy through both laws first. Check the "first minute" — how many seconds of income does the first upgrade cost? KaLB's answer is ~2s. Ours was 150s before this, which is why it felt dead. Also check that payback is equal across rarities.

