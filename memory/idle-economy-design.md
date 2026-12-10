---
name: idle-economy-design
description: "How to build and TEST a sim/idle economy — the four diagnostics, the canonical formulas from shipped games, and the failure modes each one catches."
metadata: 
  node_type: memory
  type: reference
  originSessionId: d4e845db-9a7a-4f93-a9b0-0737ec22afdf
  modified: 2026-11-06T15:25:48.581Z
---

Researched and applied on Split a Slime, 2026-08-27. Sources: Game Developer's
*The Math of Idle Games* parts I and III, cross-checked against AdVenture Capitalist,
Cookie Clicker and Egg Inc's published curves. See [[split-slimes-handoff]] for the
numbers this produced and [[success-formula]] laws 50-54.

## The canonical formulas

```
cost_next        = cost_base * rate_growth ^ owned
production_total = (production_base * owned) * multipliers
bulk cost of n   = b * r^k * (r^n - 1) / (r - 1)
```

**The seesaw is the whole design.** Cost grows exponentially, production grows
linearly/polynomially in the count. Exponential always catches polynomial, so the
player always eventually stalls — and *that stall is the pacing*, not a bug.
AdVenture Capitalist's first generator: `rate_growth 1.07`, base cost 4, base
production 1.67/s, **unbounded levels**.

**Prestige rewards are SUBLINEAR in progress, always.** Never linear.

| game | formula | progress needed to double the reward |
|---|---|---|
| AdVenture Capitalist | `150*sqrt(lifetime/1e15)` | 4x |
| Cookie Clicker | `cbrt(lifetime/1e12)` | 8x |
| Egg, Inc. | `(run/1e6)^0.14` | 128x |
| Realm Grinder | `(sqrt(1+8*max/1e12)-1)/2` | 4x |

Lifetime-based rewards consistent advancement; run-based lets a player farm the
same reset repeatedly, so depth has to come from multiplier timing instead.

## The four tests to run on any economy

Build these as a script against the real config, not by eye. Each catches a
different failure.

**1. Seesaw test — does cost growth beat reward growth on every chain?**
`drift = costScale / rewardScale`. Must be > ~1.05. If any chain drifts below 1,
that chain is infinite money and the economy is already broken. Chains with a hard
`limit` (approach mode) auto-pass.

**2. Ladder-steepness test — cost ratio per level, and how many levels exist.**
A short ladder at a steep ratio (Split a Slime: 3.4x x 5 levels) is a *tutorial
ladder that ends*. That is fine as an opener but it is not the economy. The real
economy has to be the unbounded tail behind it.

**3. Prestige-pacing test — how much longer is each reset than the last?**
`ratio = costScale / rewardScale`. **2-3x reads as a ladder. 4.5x+ reads as a
wall.** Split a Slime was at 4.80x, which put rebirth 4 at 73 minutes and rebirth 5
at 5.6 HOURS — the cliff lands exactly where a player is most invested. Dropped to
3.60x.

**4. Sink-scaling test — does every sink scale with wealth?**
For each sink, print its cost as a % of income at 5-6 points across the curve. Any
sink whose share collapses toward zero is a dead sink. Split a Slime's food went
175% -> 12% -> 2.3% -> **0.07%**. Fixed by pivoting the price on the player's own
live income above the point where the share is still healthy.

## Sink scaling — the shape that works

```
multiplier = clamp((income / PIVOT) ^ EXP, 1, CAP)
```
- **PIVOT** = the income at which the sink currently takes a healthy share (aim
  8-12%). Below it the multiplier is exactly 1, so the opening minutes and the
  tutorial are untouched — that matters more than it sounds.
- **EXP sublinear (~0.85)** so the share *eases* (12% -> 5%) instead of becoming a
  permanent flat tax.
- **SNAP the multiplier to a geometric ladder** (1.25^floor(log)). Without this the
  price creeps upward every time income ticks, and a shelf whose numbers crawl while
  you read them feels broken. Snapped, it holds still until income has genuinely
  moved 25%, then steps once.
- Put the whole rule in **shared config as one function both sides call**. The
  client painting a different number than the server bills is a recurring bug in
  this codebase.

## The counter-intuitive results, worth expecting

- **Wiring three entirely dead upgrade chains moved the cash cliff by 0.3 minutes.**
  955,800 cash of new sinks against exponential income is a rounding error. Do not
  assume more sinks fixes a sink problem — measure first.
- **A sink problem is often a ROUTING problem.** Split a Slime looked like it had no
  sink (3.1% of income spent). The sink existed the whole time behind the prestige
  button; nothing pointed players at it. Fixing the prompt took spend from 3.1% to
  96.5%. Always simulate the *intended* path before concluding the economy is short
  of content.
- **A flat sink makes hoarding optimal, which makes your core verbs look bad.**
  Before the food fix, "never splits" scored 109% of optimal and "misses 70% of
  rolls" scored 106% — the two signature actions were short-term losses, so not
  doing them won. After giving cash somewhere to go, both fell back to ~100%.
  **If skipping your main mechanic beats using it, look at the sinks, not the
  mechanic.**

## Check the service cap, not just the curve

My Soccer Card Empire, 2026-11-06, measured: one till served a customer every ~3.7s while traffic upgrades
pushed arrivals to one every 1.8s. Every "more customers" upgrade, pass and Robux product just lengthened
the queue. **Find the slowest server in the loop (till, machine, worker) and compare it to the arrival rate
at each stage**; if service binds, the arrival-side purchases are dead. The fix that kept the fiction: the
cashier speeds up with queue length, so traffic converts into sales up to a higher cap.

## Test the player, not just the curve

Run an **ablation**: disable one player behaviour at a time and compare final income.
This tells you which single mistake is unrecoverable, which is the one the game must
protect against. On Split a Slime only *never rebirthing* mattered (9.7% of optimal,
stuck 98 of 120 minutes); random upgrade order cost 0%, AFK-half-the-time cost 19%,
and a casual player who missed half their rolls finished **ahead** of optimal.
