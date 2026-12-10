# 02 — Build a virtual game economy from the ground up

**Rule 1:** An economy is a *pacing and decision system*, not simply a cash counter. **Rule 2:** Price an upgrade by the time and engagement required to earn it, not by whether its digits look impressive. **Rule 3:** Every rewarded unit must have a source, an intended use, and a consequence for other systems.

**Research base:** Roblox [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Economy events](https://create.roblox.com/docs/production/analytics/economy-events), [Quest design](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design), Oxford researcher Vili Lehdonvirta's [GDC sink-design talk](https://www.gdcvault.com/play/1020524/Economic-Balancing-and-Improved-Monetization), and [Machinations systems modeling](https://machinations.io/docs/framework-basics). Gameplay models and proposed defaults below are **our design synthesis**, not Roblox's official numerical rules.

## 1. Begin with player fantasy and economy actions

Decide what the player is trying to *become*: a more capable runner, wealthier shopkeeper, talented builder, elite fighter, legendary collector. Then write 3 tangible choices the player should face after 2, 15 and 90 minutes. If the only choice is 'buy the cheapest available multiplier', progression will be a spreadsheet disguised as a game.

For each resource, create a resource card: `Name / purpose / creation / consumption / earned rate / wallet cap (if any) / persistence / transferable? / can Robux buy it? / failure states / telemetry`. Typical currencies: soft cash, premium currency, event tokens, XP (non-spendable progression), unique items. Avoid multiple currencies without genuinely distinct jobs.

## 2. Draw source/pool/sink map

```text
Gameplay victory ──────────┐
Daily quest ────────────────┼──→ COINS WALLET ────→ Permanent upgrades
Offline generation ────────┤                  ├──→ Crafting/materials
Robux bundle (optional) ───┘                  ├──→ Consumables
                                            └──→ Cosmetics/collection
Permanent upgrades ──→ Improved action capability ──→ More/different gameplay opportunities
```

Specify units: Coins/active-minute, coins/loop, coins/day, coins per player. **Identity:** `Wallet(t+1) = Wallet(t) + ∑Sources - ∑Sinks`; if transfers exist, each trade increases one player's wallet and decreases another's, *not* global currency stock. Transaction tax destroys currency and is a sink; transfer alone is not.

## 3. Stocks vs flows vs prices (a common design confusion)

- **Stock**: total outstanding currency at a point in time; per-player wallet distribution matters.
- **Flow**: new currency minted and spent per active hour/day.
- **Sinks**: money permanently removed, *including upgrade spending*.
- **Price level**: how expensive goods are *relative to earning capacity*, not nominal digits.
- **Inflation**: properly refers to falling purchasing power or rising prices; endlessly growing wallets in a fixed-price non-tradable simulator is often **reward devaluation** or economic saturation, not a true market-price inflation process.
- **Velocity**: whether currency circulates or lies idle; with no player trading, it often means earning/spending frequency, not a conventional macroeconomics multiplier.

Roblox's economy documentation recommends monitoring sources minus sinks and average wallet balance. These are **diagnostic indicators, not requirements that every player's net accumulation be zero**. A healthy progression game deliberately lets players save for larger upgrades. Analyze by tier and by whether desired purchases remain available.

## 4. Decide your economy type first

**Closed, non-tradable upgrades:** Best for a small solo project. Every player has their own price curve; no speculation or exploits through transfers. Balance challenge is time-to-next-purchase and diminishing returns.

**Tradable collectibles:** Has scarcity, exchange ratios, liquidity, hoarding, item supply shocks, duplication exploits, arbitrage and insider economic risks. Requires separate item issuance, permanent sinks, trade logs, price distribution monitoring and anti-dupe server architecture.

**Passive-income or idle:** Income can grow without direct input. Model active, AFK and offline separately, then place practical caps if necessary. A 24-hour return should feel useful but should not trivialize 20 minutes of play unless that is the intended identity.

**Energy/timer economy:** Makes time a resource; risks coercive waiting. Use when anticipation is intrinsically meaningful, not to frustrate players into paying.

**Skill-based:** Cosmetic economy or skill-adjacent unlocks are often better than power that invalidates fairness. Economy should not erase mastery.

## 5. The player-resource budget method

Start with expected sessions and loops before tuning costs.

Illustrative *design exercise*:
- Target first meaningful win within 35 seconds after controls become available.
- Early player earns 100 coins per 40-second loop ≈ 150 coins per active minute, ignoring travel/menus.
- Desired first upgrade within 3 completed loops: price roughly 300 coins if no bonus currency exists.
- Desired second upgrade after ~5 additional base loops: price roughly 500 coins, or adjust for the first upgrade's improved earn rate.
- Quest payout of 200 coins creates the equivalent of two extra loops, *unless* quests also slow or alter gameplay.

The general calculation:

`Expected minutes to affordability ≈ max(0, price - current balance - guaranteed grants) / net coins per active minute`.

But the formula ignores discrete purchases, randomness, risk, AFK, and multi-stage earning rates; use a simulator for those. 'Time-to-afford' is often more important than 'price' as a balancing unit.

## 6. Model player archetypes, not an average human

At minimum simulate: 15-minute casual, 45-minute typical, multi-hour power user, free-to-play, optional purchaser, and new user facing failure. Model skill success chance and interruptions independently from time spent. If 90% of the audience can afford the first upgrades but 10% constantly fail a required action, simple economics won't fix it. Likewise, an economy tuned to grinders can make casual players feel the game is impossible.

Use percentiles P10/P50/P90 for wallet, active minutes to upgrade, time spent in early tier, items opened, and loops completed. **An average can hide a truly awful lower tail.**

## 7. Meaningful sinks that don't feel punitive

- Permanent upgrade costs: a sunk investment with a lasting benefit.
- Crafting conversions: controlled material destruction for predictable rewards.
- Cosmetic collections and decorations: optional status, expressive choice.
- Limited-use tools: meaningful situational utility, not mandatory replacement taxes.
- Optional quality-of-life: convenience with transparent value; preserve a fun base experience.
- Prestige/rebirth: deliberate exchange of short-term assets for a compelling new layer; needs actual play difference.

Bad sinks: arbitrary decay of purchased progress, unexplained account resets, repair taxes on basic actions, opaque gambling-like loops, made-up scarcity or false offer timers. A player should feel they *want* to spend, rather than feeling punished for having money.

## 8. Resource conservation under updates and events

Before releasing a 2× reward weekend, estimate `added currency = extra coins per loop × anticipated qualifying loops × active players`; account for changed playtime, likely higher activity, stacking boosts, quests, offline multiplier, VIP, new sources and current wallet stock. Test not only *this week* but post-event affordability and premium-currency displacement.

Separate event currency works well when an event has an isolated shop and no need to permanently inject general wealth. Roblox's official economy-balancing guide explicitly discusses event currency and sinks. If event rewards include permanent gear, their future power still interacts with the main economy even when the event coin is isolated.

## 9. Make the economy server-authoritative

Grant sources once per valid event; deduct cost atomically or ensure failure-safe transaction semantics. Write idempotent developer-product receipt handling and resilient save/rollback strategy. Never let a client declare its currency or item rewards. Analytics must record successful state changes, not failed attempts. Maintain balances if servers crash or a purchase finalizes after disconnect. Limit item-transfer exploits if trading is enabled.

## 10. An economy health diagnostic table

| Symptom | Instrument | Likely tests |
|---|---|---|
| Rich veteran wallets, no purchases | Wallet P50/P90 by age band, purchasing frequency | More expressive late sinks or new goals; don't just arbitrarily take funds |
| Newbies never buy upgrade 1 | First purchase rate and active time-to-afford | Reduce early cost, add initial earned reward, explain upgrade value |
| Reward boost collapses progression | Source/sink ratio and days-to-tier | Reduce stacking, cap offline boost, adjust output curve or event wallet |
| Cheap items ignored | SKU purchase share vs affordance | Item has no desirable function; visibility alone isn't always the issue |
| Everyone buys identical path | SKU choices by stage | Offer meaningful tradeoffs or make clear optimal progression intentionally |
| Frequent unexpected negative balances | Server ledger reconciliation | Likely duplicate deductions, race or save bug |
| Rare items saturate after new content | Supply per active player over time | Rarity, collection sinks, direct reward placement, price/value coherence |

## Bottom line

A balance change is not 'raise all prices 5×'. It is: identify a pacing problem, trace the resource flow causing it, predict impact for each archetype, test the smallest change, measure time to afford and repeat play, preserve trust.
