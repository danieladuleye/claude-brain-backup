# 11 — The next stage: invent a *simple, buildable, market-aware* game

**Do not jump straight into the next idea yet.** The research stage should supply a disciplined design brief. We can score several original ideas after this library is complete; each must be evaluated against current market evidence and realistic solo-development constraints.

## The seven gating questions

1. **Hook:** Does the title/visual communicate the player fantasy in one sentence? Can the player *perform* its main action within seconds?
2. **Moment-to-moment fun:** Is the core action satisfying with placeholder models, no monetization and no collection ladder?
3. **Repetition:** Does that action offer challenge, emergence, meaningful choice or variation at repetition 5 and repetition 100?
4. **Progression:** Can upgrades change possibilities without invalidating skill or rendering the challenge trivial? Model time-to-afford.
5. **Return value:** Is there a reason to return besides loss aversion, coercive streaks or paid RNG?
6. **Production:** Can the first complete experience be built by one developer using simple geometry/meshes, high reuse and readable mobile controls?
7. **Market:** Is there documented demand for the fantasy and an understandable point of differentiation from mature competitors?

## Weighted decision matrix (internally proposed; not science)

| Dimension | Weight | How to score 1–5 |
|---|---:|---|
| Core action fun, even without progression | 25 | Independent playtest wants 'one more' |
| Immediate clarity/first-session execution | 15 | Stranger performs goal without lengthy explanation |
| Replayability and controlled variation | 15 | Fifth-to-100th loop can meaningfully differ |
| Realistic solo implementation | 15 | Minimal unique AI, netcode, maps, modeling |
| Progression economy is tuneable | 10 | Clear resources, predictable milestones, no runaway buffs |
| Voluntary D7/D30 reasons to return | 10 | Mastery, variety, social, long-term goal |
| Market distinctiveness + demand evidence | 10 | Competitor comparison, audience appeal |

Total = weighted average out of 5. Require minimum **3/5** in core action fun *and* practical implementation independently; don't rescue a weak core by polishing its UI.

## Game design experiment brief (copy, fill, test)

```text
Concept name:
Fantasy in ≤12 words:
Player's single repeated action:
Feedback and consequence of that action:
First 10 seconds sequence:
One complete 60-second loop:
What player can choose (not just click):
First upgrade effect on gameplay:
Mid-game new possibility:
Long-term return goal:
Solo-first behavior and optional social visibility:
One structural difference from comparable top games:
Production constraints (models, art, scripting, controls):
Currency sources and sinks:
Planned 3m/10m/30m milestone experience:
Most likely retention failure:
Hypothesis to test with 5 strangers:
Metrics tracked during prototype:
Stop/go test after prototype:
```

## Prototype must pass an uncomfortable test

Remove its notifications, earnings numbers, shop and rare drops temporarily. **Is the action still enjoyable?** If not, distinguish whether the game is deliberately an idle/collection experience (which can be legitimate) versus an action game attempting to disguise a dull primary mechanic. Some successful genres are driven by social creativity, expression or collecting rather than kinetic challenge; the point is to identify the *real* core value.

## Future deliverable after research

A small portfolio of feasible game pitches (not one arbitrary idea), with mechanics, first 30 seconds, game loop, economy model, two-week prototype brief, asset checklist, market comparables, risks, and a clear recommendation grounded in the current source register. No code until the best concept survives the design gate.
