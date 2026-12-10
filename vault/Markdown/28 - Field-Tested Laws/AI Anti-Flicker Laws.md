---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (ai-anti-flicker-laws)
---

# AI Anti-Flicker Laws

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

## NEVER RE-EVALUATING IS ALSO A BUG (Split a Slime slimes, 2026-08-15)

Anti-flicker work biases you toward stickiness, and you can overshoot it. `RaidService.thinkSlimeSquad` ran target selection **only when the target was nil** (`if not brain.target then ... end`), and nil only happened on death or past the release range. So a slime locked onto the first raider it ever saw and walked the length of the plot after it while fresh raiders strolled past its face -- Daniel's "he goes after the far ones and ignores the ones right behind him".

**The scoring was NOT the fault.** Simulated, a fresh pick would have chosen the near raider even under the old weights. Diagnose which half is broken -- the CHOICE or the WILLINGNESS TO RE-CHOOSE -- before touching the formula.

The fix is the same threshold-pair shape applied to choice rather than range:
- **dwell** (`SLIME_RETARGET_DWELL = 1.1s`), minimum commitment before reconsidering
- **margin** (`SLIME_SWITCH_MARGIN = 9`), a new target must win by a real amount, not a rounding error
- Verified: **0 switches** across 10s of two raiders whose scores cross every tick; still switches instantly when a raider appears 8 studs away against a 40-stud current target.

Two rules that fell out of it:
- **ONE scoring function**, used both to rank candidates and to judge the current target. Two formulas is how a unit switches to something it would never have picked.
- **Do not charge a unit the crowding penalty for its own presence** when asking whether to stay; subtract its own assignment first, or staying always looks worse than leaving.
- Goal-progress bias halved (12 -> 6) against a 46-stud acquire range: travel time is damage the colony never deals, so proximity dominates and progress is a tiebreaker.

Every AI threshold must be a **PAIR**, never one number. A single threshold compared each frame is guaranteed to flicker, because crossing it is what moves the body back over it. Leaving is always harder than entering.

Measured in `stop-the-robbers` (RaidService): archer flipped state **273 times in 25s**, down to **33** after these fixes.

| comparison | enter | exit |
|---|---|---|
| in weapon range | `gap < R` | `gap > R * 1.12` |
| melee engage | `gap < E` | `gap > E + 0.6` |
| kite band | `< S - h` retreat | `> S + h` advance |
| aggro | `gap < A` | `gap > A * 1.3` |
| posted at post | `< 0.15·radius` | `> 0.8·radius` |
| target switch | new must beat current by 1.2× **and** 0.4s since last swap | — |

**The bug that caused most of the flicker: two branches reading DIFFERENT distances.** Retreat was gated on the *nearest* enemy, advance on the *current target*. A raider at 22 studs was near enough to trigger flee while a target at 40 was far enough to demand a charge — so it advanced, panicked, advanced. **One decision variable decides one axis.**

Other fixes, all cheap and all worth it:
- **Dwell / minimum time-in-state** — 0.25s commitment after any kite decision. Must KEEP ACTING during the dwell (a frozen unit is worse than the flicker).
- **Windup** — damage lands at the END of a 0.3s commit, during which the unit cannot move, turn, or re-target. Telegraphs the hit, bounds kiting, and pins the state machine shut. One number, three problems.
- **Reaction delay is a feature** — 0.2s to react, 0.38s to pick a new target out of a crowd, + random jitter so a row of units doesn't twitch on the same frame. Instant reaction reads as a cheating machine.
- **Blocked is MEASURED, not predicted** — `moved < 0.35 * wanted` for 0.35s ⇒ something is in front of me. No raycasts, no geometry reasoning, handles a wall of defenders that aggro radius handles badly.
- **Separation: MOVE bodies apart, don't push them** — a force gets integrated and overshoots (that's the buzzing). Under-relax (0.6, not 1.0) and angle the shove ~sideways; head-on repulsion is a stable equilibrium two bodies sit in and shake.
- **Flee from the WHOLE crowd** — sum 1/r² repulsion over every nearby threat. Fleeing the nearest one walks you into the next. When the sum cancels (= surrounded), run for home instead of freezing.
- **A kiter slower than its chasers is not a kiter, it's lunch.** Per-unit `Speed` attribute; archer 15 vs raider 8.

**Targeting: use a single monotonic `progress` scalar** (0 at spawn → 1 at objective → 2 back out) and hit the highest. On a loot-and-run loop this automatically makes carriers top priority. The original code *added* a penalty to anything leaving, which pushed the one raider that had actually stolen something to the BOTTOM of the list — the exact enemy the whole game is about.

**A carrier never stops.** Only "blocked" interrupts it. A body dithering between running and brawling three studs from the exit destroys the game's core read.

Sources: Reynolds steering (arrival/separation), Fray context steering (Game AI Pro 2 ch18), Rabin reaction time (ch5), Newcastle FSM notes (the oscillation proof), Bloons "First" targeting, Dota aggro (3s cooldown / 2.3s leash), Kingdom Rush blocking.

