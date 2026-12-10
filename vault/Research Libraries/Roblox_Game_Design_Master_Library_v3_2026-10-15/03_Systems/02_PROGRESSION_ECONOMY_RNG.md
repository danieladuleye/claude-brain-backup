# Progression, game economy, rarity and collection architecture

**References:** [Roblox balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Roblox economy analytics](https://create.roblox.com/docs/production/analytics/economy-events), [Machinations](https://machinations.io/docs/framework-basics), [GDC: Mark Rosewater on game design](https://www.youtube.com/watch?v=QHHg99hwQGY), [open-source incremental-game analysis](https://github.com/jmyoon1/awesome-incremental-games-analysis).

## 1. A progression system must answer three questions

**What improves?** Ability, reach, speed, variety, autonomy, collection, status, narrative, mastery.  
**Why is that desirable?** It makes a previously hard or impossible action different, or expresses the player's identity.  
**What new problem follows?** A fresh route, unlock, choice, enemy, recipe, set or social challenge.

Purely numerical games can be satisfying when the visible number growth *is the fantasy*. But adding passive multipliers to every genre is not universally appropriate.

## 2. Currency economy as a directed graph

A simple economy has **sources/faucets**, **storage**, **sinks**, **converters**, **caps**, and **feedback**.

`Gameplay actions + passive systems + events + purchases → Currency balance → upgrades/consumables/cosmetics → changed gameplay`.

**Currency creation / minute** (rough illustrative model):

`Earn_rate = successful_loops_per_min × reward_per_success + passive_rate + event_rate`.

`Net_change = Earn_rate – expense_rate`.

But this aggregate hides meaningful distribution. Track **median player**, **highly engaged player**, **new player**, **nonpayer**, **payer** separately. Whales and AFK users can distort averages.

**Sink integrity:** A currency with many sources and no meaningful sinks inflates. A sink with no compelling use may be ignored. A sink necessary just to repair intentionally broken pacing can become exploitative monetization.

## 3. Upgrade affordability model

For upgrade `i`:

`Expected_next_upgrade_time = max(0, Price_i – Starting_currency) / Expected_net_earn_rate`.

If a loop can fail:

`Expected_loop_reward = P(success) × Success_reward + P(failure) × Recovery_reward – Expected_costs`.

Then:

`Expected_earn_rate = Expected_loop_reward / Expected_loop_duration`.

This is a *first approximation*. Timed stock, wait times, simultaneous passive income, random large jackpots and player skill require richer simulation/Monte Carlo. Calculate an **early novice** and **experienced player** scenario; tuning only the ideal route leads to excessive real grind.

### Example (made-up numbers, not benchmark)

Suppose a run takes 40 seconds. A success (75% chance) yields 100 coins; failure (25%) yields 10; cost = 5. Expected reward is `0.75×100 + 0.25×10 – 5 = 72.5`. Approximate earn/min is `108.75`. A 450-coin upgrade from zero takes roughly **4.14 minutes** of continuous such loops. With a 5-second return/placement overhead, duration is 45 seconds and time-to-upgrade rises to about 4.66 minutes. Real players may make pauses or mistakes; test observed cohorts.

## 4. The cost of automatic systems

**Good automation:** reduces repetitive cleanup *after* the fun action, unlocking more interesting decisions. **Risky automation:** replaces the signature action, so the optimal strategy becomes AFK. Before adding offline income or auto-collect, map which player actions it substitutes for. If the player can progress faster by not playing, either embrace the idle genre intentionally or rebalance around active agency.

**Guardrails:** active progress rate, session variety, inflation, server performance, fairness of social leaderboards, secondary account farming, save abuse, and how the tutorial feels to an unpaid new player.

## 5. RNG information is as important as RNG mathematics

Tizzy's pre-acquisition vs post-acquisition framing concerns **what a player sees**. The server may select an outcome at a different time. Separately model:

- **Generate:** random item enters world/table.
- **Commit:** server records result and ownership.
- **Reveal:** player learns item/rarity.
- **Protect/transport:** player can gain/lose it before it is secured.
- **Convert:** item becomes progression, display, currency or craft input.

Moving **reveal** can change anticipation and risk appetite while keeping probability tables constant. Moving **commit** affects implementation and fairness; keep random results secure and validated.

## 6. Designing readable drop tables

For mutually exclusive reward categories, `ΣP(category)=1` (100%). If a category contains equally likely item variants, `P(specific item)=P(category)/count_in_category`, provided selection inside that category is indeed uniform. If not, compute per-item weights explicitly.

**Expected value:** `EV = Σ P(item_i) × Value(item_i)`. EV helps model average output, but isn't enough by itself. Two drop tables can have identical EV and radically different frustration/variance. Track median reward, long streaks without improvement, early guarantees and real choice availability.

**Duplicate handling:** Are duplicates tradable, recyclable, mergeable, or just dead inventory? Without a sink or distinct use, a player's late-game rewards may feel worthless. Consider item family completion, future crafting, skill/collection relevance and non-coercive social exchange.

## 7. Probability and frustration

With an independent item drop chance `p` per attempt, probability of *not* getting it after `n` attempts is `(1-p)^n`. The probability of at least one after `n` is `1 - (1-p)^n`.

For a 1% item, after 100 independent attempts:

`P(at least one) = 1 – 0.99^100 ≈ 63.4%`.

So '1 in 100' is **not** a guarantee after 100. Showing that clearly can avoid misunderstanding. Guarantees/pity mechanics change the distribution and must be modeled separately. In paid contexts, check current policy requirements and disclose real final probabilities.

## 8. Rarity should serve the game fantasy

- **Aspiration:** player sees a cool achievable future, not just a mathematically microscopic prize.
- **Utility:** uncommon rewards alter choices, appearance, status or collection progress.
- **Identity:** collection items should be recognizable at a glance.
- **Transparency:** clear rarity, sources and odds where required.
- **Progress alternatives:** common rewards still advance toward something.
- **Trade-offs:** not every 'rare' item must be objectively stronger in all dimensions.

## 9. Progression curve shapes

- **Linear cost:** simple/learnable, may flatten after many levels.
- **Exponential cost:** preserves time-to-next-upgrade under multiplicative income, but can create walls.
- **Polynomial:** smoother medium-term scaling.
- **Step-gated:** price spikes at zones/chapters, communicates milestones but may block casual cohorts.
- **Softcap/logarithmic:** limits power creep without an abrupt wall, but needs honest UI.
- **Branching tree:** enables different builds, at cost of explanation/balancing.

Do not choose a multiplier such as `1.15^n` just because another game uses it. Derive prices from **expected upgrade time** and how upgrades change activity. Use a spreadsheet or simulator.

## 10. Collection and prestige systems

A good index communicates: which objects exist, what is owned, how to obtain missing entries, what constitutes a completed set, and why the player cares. Locked slots may create curiosity, but can also make goals seem hopeless. Socially displayed rare items are status objects; if every item has a dozen unreadable visual mutations, distinctions collapse. Consider display hierarchy.

Prestige/rebirth should unlock a new strategic or expressive layer rather than merely replaying the same economy at higher numbers. A reset should make the next cycle feel **different**, faster, or more autonomous in a way the player can anticipate.

## 11. Economy stress tests

1. Complete a 'normal' and a perfect-speed loop and compare earnings/minute.
2. Simulate 1h/10h/100h active play and equal offline time.
3. Run 1,000 synthetic players at different skill levels, not one average user.
4. Check first three upgrades, midgame plateau, late-game inflation and sinks.
5. Inspect whether owned items still have use or trade value after duplicates.
6. Model the effect of every paid multiplier on the free economy and PvP fairness.
7. Estimate how much currency a player can generate by exploit/farm behavior; harden server authority.
8. Run an event-scarcity scenario, an unlucky RNG scenario and a fast-progress scenario.
9. Verify purchase cancellation/refund/error doesn't grant phantom goods.
10. Re-measure after balance updates; changing reward yields ripples through all earlier costs.
