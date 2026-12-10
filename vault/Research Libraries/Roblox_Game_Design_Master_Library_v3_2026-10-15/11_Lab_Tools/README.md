# Simulation lab: how to actually use the economy model

Run from a terminal with Python 3.10+ (standard library only):

```bash
python economy_simulator.py example_economy_config.json demo_output
```

Two CSV outputs are generated: `scenario_summary.csv` compares player archetypes and payout multipliers, while `daily_wallet_curves.csv` shows wallet percentiles and running sources/sinks by day. A text file records assumptions. All values and archetype distributions are fabricated *for learning*. There are **no game data inputs**.

## What this deliberately exposes

With the initial sample config, **Typical and Grinder** profiles reach the maximum upgrade level before the simulation ends, then currency accumulation rapidly outgrows available sinks (see `demo_output/scenario_summary.csv`). This is a designed **stress-test failure example**, not a balanced economy. The simulator's healthy outcome is identifying saturation *before* a real game ships.

### Try these experiments

1. Increase `max_upgrade_level` from 15 to 20; observe a temporary reduction in wallet saturation, but ask if those additional levels create actual new gameplay.
2. Change `upgrade_cost_growth` from 1.55 to 1.75; see later milestones become slower relative to reward growth.
3. Change `upgrade_earn_growth` from 1.28 to 1.5; see compounding overpower purchasing sooner.
4. Increase `offline_coins_per_upgrade_per_day`, then ask whether active play remains worthwhile.
5. Decrease Casual `win_probability` and increase `loop_seconds` in a duplicate config to simulate controls or hardware disadvantage; inspect fairness.
6. Change daily quest reward; compare which archetypes benefit most.

The model buys next upgrades automatically, never chooses alternate items, never trades, cannot abandon a game due to boredom, and uses an **assumed probability of playing each day**. Its 'sampled days' are synthetic scheduled activity, **not empirical retention**. It ignores social motives, user preferences, monetization and the fun of the action. Use it as a math debugger, not a commercial forecast.

## Source-of-truth after launch

Use Roblox official [economy events](https://create.roblox.com/docs/production/analytics/economy-events), [funnel events](https://create.roblox.com/docs/production/analytics/funnel-events), and [retention](https://create.roblox.com/docs/production/analytics/retention) for actual measured behavior. Feed observed active minutes, success rates, purchase patterns and reward distribution back into simulator assumptions, then test changes with controlled experiments when feasible.
