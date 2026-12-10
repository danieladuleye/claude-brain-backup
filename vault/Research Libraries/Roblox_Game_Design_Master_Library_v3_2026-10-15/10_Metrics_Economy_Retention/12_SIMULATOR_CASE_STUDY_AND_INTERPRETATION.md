# 12 — Worked economy simulation: why increasing earnings can kill upgrade value

This is a **synthetic demonstration** generated from the included Python model. It is NOT a real Roblox-game data study, not an industry benchmark, and does not predict D1, D7, ARPDAU or fun.

## Inputs

360 imaginary players divided evenly into Casual (~10 minutes when active), Typical (~25 minutes) and Grinder (~70 minutes), each playing on *assumed* daily rates for 21 days. Everyone receives first victory reward 25 coins, 40-second action loops, upgrade price starts at 100 and rises 1.55× per level, and earning power rises 1.28× per level. The economy tops out at level 15. Each account auto-buys the next upgrade as soon as affordable.

## Simulated baseline result

| Model archetype | Median level after 21 days | Median wallet | Currency removed through upgrade sinks / currency minted |
|---|---:|---:|---:|
| Casual | 11 | ~4,239 | ~81% |
| Typical | 15 (MAX) | ~244,334 | ~35.5% |
| Grinder | 15 (MAX) | ~1,653,972 | ~7.4% |

See raw numbers in `11_Lab_Tools/demo_output/scenario_summary.csv`. The model has a **strong saturation problem**: typical and high-activity users run out of upgrades, earn compounding amounts, then cannot spend on meaningful progression. This is exactly why evaluating *only* first-session upgrade pacing is insufficient.

## How a real designer should interpret it

You might respond 'Add 50 more levels' or 'increase costs 10×'. Neither creates genuine enjoyment by itself. Better questions:

- Are 15 upgrades already enough **if** gameplay involves meaningful skill, collection and expression? Maybe the economy need not support infinite growth.
- Could a permanent unlock (new region, alternative ability, crafting) change the loop instead of adding another multiplier?
- Are high-end cosmetics, collections, construction or optional events valid non-punitive sinks?
- Should rewards plateau (while making other achievements aspirational) rather than compound permanently?
- Would a new game mode be a better long-term investment than bigger cash counters?

An economy design should be *complete enough for the game's desired lifetime*, not literally balanced to infinite time. This case is a math illustration of a content-exhaustion problem, not proof that sources and sinks must match every day.

## Test design: learning whether a change helped

After revising the config, compare the 10th/50th/90th percentile time to meaningful next unlock, percentage of players with no attainable/useful purchase, and time spent at cap. When measured in real Roblox, test **returning player engagement and negative feedback** too, not only sink ratio.
