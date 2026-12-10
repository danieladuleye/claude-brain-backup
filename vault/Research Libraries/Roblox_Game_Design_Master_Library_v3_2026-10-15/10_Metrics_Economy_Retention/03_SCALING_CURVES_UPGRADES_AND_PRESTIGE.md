# 03 — Scaling, upgrades, pricing curves, prestige, and pacing

This chapter is a *math-backed design toolkit*, not a recommendation that all games use exponential costs.

## Before choosing a formula: name the experience you want

Three common economic pacing goals:

1. **Early generosity:** visible improvement nearly every few actions and no confusing waiting.
2. **Middle game:** alternating short wins and longer project goals; ideally 2+ viable spending choices.
3. **Late game:** prestige, mastery, expression, social value or novel strategy. Merely adding zeros to prices is not satisfying endgame.

The price curve is subordinate to these goals and to how reward rate scales with upgrades.

## Common formulas and their uses

| Type | Equation | Advantages | Risks |
|---|---|---|---|
| Linear cost | `C(n)=a+b*n` | Easily understood, simple | Affordability becomes trivial if earnings multiply |
| Geometric cost | `C(n)=C0 * r^n`, r>1 | Predictable increasing gaps, common in incrementals | Explosive numbers, bad with slow rewards |
| Power cost | `C(n)=C0*(n+1)^p` | Slower acceleration than exponential, adjustable | Can flatten when income grows exponentially |
| Piecewise tier | `C(n)=base[tier]*(growth)^step` | Control specific unlock pacing | Boundary discontinuities need care |
| Diminishing benefits | `B(n)=Bmax*(1-exp(-k*n))` | Prevents infinite power creep | Players may feel upgrades become pointless |
| Multiplicative output | `R(n)=R0*q^n` | Strong compounding fantasy | Can overpower world too quickly |
| Softcap | beyond cap `effective(x)=cap + alpha*(x-cap)` | Keeps outliers under control | Undisclosed hidden softcaps damage trust |

Beware treating `C0*r^n` as a complete economy. If reward production scales with `q^n`, the *effective effort* for upgrade n behaves roughly like `(r/q)^n` loops, excluding other rewards. If `r≈q`, upgrades can have constant effort; if `r>q`, grind rises exponentially; if `r<q`, upgrades become progressively easier. Tuning only price and ignoring reward growth produces terrible pacing.

## Affordability in loops, not currency digits

At upgrade level `n`:

`Expected loops to next purchase ≈ (C(n)-wallet) / expected reward per loop at level n`.

Example A: upgrade price doubles, reward per loop doubles: price rises but **effort per upgrade may stay flat**. Example B: price triples, reward doubles: relative effort grows 50% every tier (3/2). Example C: price doubles, reward grows 3×: purchases accelerate and can reach saturation rapidly.

### Worked example (hypothetical)

Start price = 100 coins, cost growth r=1.6, base earning 25/loop, reward growth q=1.35 after each upgrade.

| Upgrade n | Price C(n) | Coins earned per loop | Expected loops for price (ignores carryover) |
|---:|---:|---:|---:|
| 0 | 100.0 | 25.00 | 4.00 |
| 1 | 160.0 | 33.75 | 4.74 |
| 2 | 256.0 | 45.56 | 5.62 |
| 3 | 409.6 | 61.51 | 6.66 |
| 4 | 655.4 | 83.04 | 7.89 |
| 5 | 1048.6 | 112.10 | 9.35 |

This **very roughly** grows grind 1.185× per upgrade, because 1.6/1.35 ≈1.185. Whether that is enjoyable depends on action variation and reward feedback. Use carryover and random payouts in simulation.

## Return on investment (ROI) for an income upgrade

`Payback loops = upgrade price / (new average reward/loop - old average reward/loop)`.

Hypothetical 600-coin upgrade changes 50→75 coins per loop: +25 coins/loop; payback = 24 loops. If a casual user plays 8 loops per day, payback takes ~3 active days. If game has 20 meaningful loops total, that purchase is nearly useless. Utility isn't just ROI, though: faster movement or new capabilities can be intrinsically fun.

**Beware multiplicative buffs stacking:** 2× cash + VIP 1.5× + event 3× + rebirth 2× = 18× output, not 8.5×. Define mutually exclusive buffs, additive categories, caps, or deliberate scaling. Simulate the true maximum stack.

## Piecewise pacing design

Start by filling a **time budget sheet**:

| Milestone | Desired *active* time since start (illustrative only) | Required action diversity | Core feeling |
|---|---:|---|---|
| First satisfying reward | <1 min | 1 | 'I understand this' |
| First meaningful upgrade | 2–4 min | 1–2 | 'I became stronger' |
| First meaningful choice | 5–10 min | 2+ choices | 'I have agency' |
| New mechanic / tier | 12–25 min | 2–3 | 'The world changed' |
| First return-session goal | after natural stop | 1 persistent goal | 'I know what to do next' |
| Long-term aspirational goal | weeks | mastery/social/progression | 'There's a journey' |

These time windows are **prototyping hypotheses**, not industry benchmarks. Tune them to the actual game genre and measured session lengths. Do not treat 3-minute 'first upgrade' as universal.

If a progression tier takes 30 minutes but typical active session is 12 minutes, split it into meaningful sub-goals that persist across sessions; otherwise players leave thinking they achieved nothing.

## Rebirth and prestige: reset is a price, not an entire feature

A healthy prestige offers *new decisions, new feedback, or a changed power curve*. Formula option: lifetime earnings thresholds for prestige rank n: `T(n)=T0*g^n`. Prestige bonus `1 + b*n` can become less meaningful as n rises; consider access to new mechanics or specialization. Check resets don't delete favorite collectibles or make early chores tedious. A bad rebirth is 'lose everything to earn the same money slightly faster'.

## Time gates vs engagement gates

- **Time gate:** wait X real hours. Great when used as anticipation around a meaningful payoff; bad when blocking all gameplay.
- **Action gate:** complete Y interesting repetitions. Great if interactions remain varied; bad if an AFK macro suffices.
- **Skill gate:** demonstrate mastery. Great for motivated players; may need an accessible alternative.
- **Social gate:** rely on other players. Can add life but can be disastrous for solo-first experiences.
- **Collection gate:** acquire a set. Gives a visible target; rare drop bottlenecks may become punishing.

Test the gate as *experienced frustration*, not only objective elapsed time.

## Failure and loss tuning

Expected earned reward per attempt: `p_success*reward_success + (1-p_success)*reward_failure - expected_cost`. If reward_failure=0 and `p_success` differs sharply by device/skill, new players may face wildly different economies. Consider partial-progress rewards to preserve agency and reduce dead sessions. Never tune success probability against only top player skill.

## When to stop escalating digits

Signs: price readability problems, no new decisions, two-minute old-game chores per reset, zero variation in repeated action, earnings so large that pickup animations feel meaningless, new users demotivated by seeing unreachable figures. Introduce horizontal progression (styles, challenges, collections, skill) instead of extra numerical inflation.

## Spreadsheet/simulator knobs to expose

Base rewards, chance of failure, reward variance, cost curve, production multiplier, offline earnings, passive cap, event payouts, daily gifts, quest payouts, currency purchase, player hours, item set rarity, pity logic, prestige thresholds and caps. Pair every knob with user-experienced milestones and objective telemetry.

Cross-check with: https://create.roblox.com/docs/production/game-design/balance-virtual-economies and https://machinations.io/docs/framework-basics . See included simulation script in `11_Lab_Tools`.
