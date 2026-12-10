# 10 — Professional balancing workflow: from spreadsheet to release

**Research roots:** Vili Lehdonvirta GDC 2014 sink design; Dan Hart's GDC 2011 *Balancing Your Game Economy: Lessons Learned*; Roblox economy balance guidance; Machinations system diagrams and feedback loops; community open-source simulators. The specific workflow is a synthesized method, not a claim that every successful Roblox developer follows it.

## Phase 1: paper design

Deliverables: 1-page fantasy, 1-minute action loop, resource inventory, economy sources/sinks network, session budget, progression milestones. Identify how a new player, a typical returning player and a veteran use each currency. Avoid adding paid items until the free progression is intelligible.

### Economy sheet structure

| Tab/CSV | Required columns |
|---|---|
| resources | id, spendable, earn_sources, sinks, tradeable, Robux_path, persistence |
| items | id, tier, category, output, rarity, sink_value, resale, unlock_rule |
| upgrades | id, level, price, cost_growth, output_growth, requirement, unlocks |
| rewards | action, base_reward, probability, cooldown, failure_reward, event_modifier |
| quests | id, frequency, objectives, reward, completion_probability |
| player profiles | profile, session_minutes, sessions/week, win_rate, spend_behaviour |
| event budgets | new_rewards, player_count, participation_rate, spending_destinations |
| telemetry | event, stage, unit, success_condition, segmentation_dimensions |

## Phase 2: solve the target time-to-milestone

1. Pick desired first successful loop and upgrade moments.
2. Estimate successful loops per active minute, accounting for travel, UI and failure.
3. Derive initial reward and price from desired attempts per milestone.
4. Derive growth rates using the ratio `cost_growth/reward_growth`.
5. Validate passive/time-gated paths by actual elapsed play/calendar time.
6. Cap unavoidable drudgery; add skills, options and content to support longer gaps.
7. Repeat for every player type. If the design works only at the mean, it does not work.

## Phase 3: simulate many players and extremes

Run seeded scenarios before implementation. Example included in `11_Lab_Tools/economy_simulator.py` and `example_economy_config.json`. Model distributions rather than exact identical sessions. The simulation cannot infer enjoyment or D1, and fictional player distributions are never 'industry norms'.

**Baseline**: normal earnings, normal prices, normal success chances.

**Rich-source event**: 2× weekend bonuses, extra quests, offline rewards, stacked passes. Ask whether first-week users skip the content ladder entirely and how veteran wallets change.

**Poor-performance segment**: low-end mobile players take longer to complete a loop, and are more likely to fail. Ask whether their economy falls behind despite similar intent.

**High-grinder segment**: near-maximum sessions, exploit-prevention controls, max upgrade levels, high wallet stock.

**Top-outcome unlucky player**: rare reward drought at P90/P99; measure worst-case affordability of a key item.

**Post-event drop**: rewards return to baseline after an event; is the base game still rewarding and do stockpiled wallets make purchases trivial?

**New payer**: rewards from Robux sources; verify no paywall necessary to access base loop; check bought value not instantly obsoleted by the next tier.

**Data corruption**: reconnect/save conflict, duplicate grants, negative balances, idempotency in receipt handling, item duplication. Economy security is economy design.

## Phase 4: test actual human behavior

Simulators assume player strategy, skill, boredom tolerance and purchase logic. Humans often hoard, buy inefficiently, switch goals, quit on frustration, or discover shortcuts. Conduct 5–10 observational sessions before extensive polish. Ask what players *wanted to buy* versus what spreadsheet thought they should buy. Track actual purchase preference by tier.

## Phase 5: launch minimal observability

Emit economy source/sink events server-side and maintain internal authoritative ledger. Add onboarding/progression funnels. Monitor wallet percentiles, price-to-wallet ratio, first-purchase latency, biggest production source, first-loop attrition and active progress. When rewards are traded, record transfers separately and detect irregular minting.

## Phase 6: balance with a decision log

For each candidate change: state symptom, competing causes, proposed parameter, expected effect by player type, instrumentation, A/B plan if sufficient volume, rollback option, and observed result. Use feature flags/config rather than emergency ad-hoc constants. A permanent reward nerf may be justified, but if players already spent time gaining progress, the change needs transparent communication and fairness assessment.

## Example two-dimensional sensitivity table

Explore `r_cost/r_income` and initial price-to-reward ratio independently:

| Cost growth / income growth | First purchase 2 loops | First purchase 5 loops | First purchase 10 loops |
|---|---|---|---|
| 0.95 | Early generosity, late saturation risk | Moderately paced then easier | High initial friction then relief |
| 1.00 | Same repeats-per-upgrade long term | Consistent upgrade effort | Constant high effort; early churn risk |
| 1.15 | Repetitions gradually lengthen | Growing mid-game friction | Grind can become severe |
| 1.40 | Dramatic grind growth | Rapid pacing wall | Likely excessive without richer alternate loops |

This table describes mathematical direction, not experimentally proven engagement outcomes.

## Reconciliation test

At any period boundary: `sum(ending_wallets)−sum(starting_wallets) = total_minted − total_destroyed + external_migration_adjustments` (adjust for players entering/leaving the sampled universe, transfers between sampled and unsampled players, returns/refunds, and data errors). Reconciliation failures often point to duplicate rewards or unmatched analytics, not a need to change economy prices.

## Reference: direct readings

- https://create.roblox.com/docs/production/game-design/balance-virtual-economies
- https://create.roblox.com/docs/production/analytics/economy-events
- https://www.gdcvault.com/play/1020524/Economic-Balancing-and-Improved-Monetization
- https://www.gdcvault.com/play/1015150/Balancing-Your-Game-Economy-Lessons
- https://machinations.io/docs/framework-basics
- https://github.com/Rytsia1/Game-Economy-Simulator
- https://github.com/GlorisMoon/game-econ-sim

Third-party repos are examples for study, not endorsed audited systems. Run code only after review; validate their assumptions independently.
