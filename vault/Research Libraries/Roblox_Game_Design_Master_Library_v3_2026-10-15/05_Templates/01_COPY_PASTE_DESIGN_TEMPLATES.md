# Copy-paste game design templates — use in ANY Roblox project

All templates below are intentionally **genre-neutral**. Replace square bracket fields. Do not assume every title needs collection, cash, rebirth, PvP or a persistent base.

## Template 1 — one-page game concept (before coding)

```markdown
# Game idea: [working title]
**One-sentence fantasy:** As a player, I [verb] [object] to [emotionally distinctive consequence].
**Target audience and platform:** [who wants this, desktop/mobile/console needs]
**Three real reference experiences:** [titles + links + what to learn]
**Core difference:** [changes decisions, not just names/skins]
**Micro-loop:** see [state] → choose [action] → get [feedback].
**Core loop:** [A] → [B] → [C] → [change] → repeat.
**First 20 seconds:** [exact sequence under user control]
**First meaningful reward:** [what/why it matters]
**Next 15-minute goal:** [what evolves]
**Return motive:** [what player wants tomorrow and why]
**Social mode:** [solo, visible, help, race, PvP, co-op]
**Progression axis:** [ability/reach/mastery/expression/collection]
**Major design risk:** [one sentence]
**Smallest prototype:** [assets and mechanics absolutely required]
**How to decide if fun:** [observation, event, cohort or playtest question]
**Explicitly out of scope:** [three tempting features]
```

## Template 2 — seven-axis competitor dossier

| Axis | Competitor A | Competitor B | Proposed game |
|---|---|---|---|
| Fantasy/primary verb | [ ] | [ ] | [ ] |
| Signature interaction | [ ] | [ ] | [ ] |
| Core loop | [ ] | [ ] | [ ] |
| Visible RNG timing | [ ] | [ ] | [ ] |
| Level topology and paths | [ ] | [ ] | [ ] |
| Tension type/rhythm | [ ] | [ ] | [ ] |
| Upgrade/collection goal | [ ] | [ ] | [ ] |
| Social system | [ ] | [ ] | [ ] |
| Difference that changes a decision | [ ] | [ ] | [ ] |

**Evidence:** video source, in-game observation, date, notes about what wasn't verified.

## Template 3 — first 60 seconds as player journey

```text
Time / current visible state / available input / action / response / next prompt:
0-5s:   [ ]
5-10s:  [ ]
10-20s: [ ]
20-35s: [ ]
35-60s: [ ]
Mandatory waiting before first core action: [ ] seconds
Is gameplay promised by thumbnail active yet? [yes/no]
What could confuse an uncoached mobile player? [ ]
What happens if input fails/is missed? [ ]
When is the next voluntary repeat possible? [ ]
```

*These time ranges are drafting aids, not universal timing standards.*

## Template 4 — loop impact scorecard

```text
Mechanic being evaluated:
Core fantasy it serves:
Times used per average session (estimated/observed):
What choice does it introduce/change?
What new information becomes visible?
What skill can players improve?
What emotion does it create?
What happens on failure? Is it fair and fast to retry?
What new goal follows a success?
How does it affect mobile, console, sound-off usability?
Does automation or monetization remove this mechanic?
What would happen if we removed it?
Measurement: [one primary metric and one guardrail]
Decision: KEEP / REWORK / CUT / NEED TEST
```

## Template 5 — five-unfamiliar-player test sheet

| Tester code | Platform | Time to action | First result | Full loop? | Started second? | Stuck where? | What did they think next? |
|---|---|---:|---:|---|---|---|---|
| P1 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| P2 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| P3 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| P4 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| P5 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

Ask after play (not during): "What was the game about?", "When did you first have fun?", "What confused you?", "What would you do next time?", "What part felt unfair?" Note permission before recording. Five users identify obvious UX failures; they cannot establish population retention differences.

## Template 6 — economy source/sink worksheet

| Source or sink | Currency | Trigger/condition | Expected value | Frequency | Paid effect? | Inflation/abuse risk |
|---|---|---|---:|---:|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

Then list **price levels**, **expected income by novice/median/expert**, **time to next important unlock**, **max passive earning**, **unlucky scenario**, **item duplicate sink**, **paid multiplier interaction**, and **what activity changes** after upgrade. Use [official economy docs](https://create.roblox.com/docs/production/game-design/balance-virtual-economies) for expected value and resource balancing.

## Template 7 — RNG/reveal design

```text
What outcome types exist and why players value each:
Who/what determines probabilities:
How outcome is committed server-side:
When does player learn tier/identity:
What action can player take based on this information:
Do duplicates have a meaningful use:
Is luck/pity mathematically specified:
Are any random outcomes purchasable directly or indirectly via Robux:
If yes: policy eligibility, actual numerical odds, and player-specific restrictions checked on [date]:
```

## Template 8 — instrumented first loop

```text
Game version:
Target platform/cohort:
Session playable event:
First meaningful action event:
First important outcome event:
First progress/ownership event:
First complete loop event:
Second loop initiated event:
What counts as a valid completion:
What happens if the player disconnects midway:
Failure causes tracked:
Average and median event-to-event times:
Primary retention/return metric:
Data quality check:
```

## Template 9 — game feature hypothesis

```text
Problem statement (actual observed behavior):
Three plausible causes:
Chosen cause to test:
Change proposed (one main variable):
Target players:
Expected behavioral mechanism:
Primary measure / baseline:
Guardrail measure:
Minimum test scope:
Implementation and test time:
What result would make us CUT this feature:
Actual result + caveats:
Decision/owner/date:
```

## Template 10 — ethical product review

```text
Offer name and actual price:
Player need it addresses:
Do users experience the need before offer appears:
Is free core play still good:
Does this remove the game's main action:
Does this create mandatory pay-to-compete advantage:
Does it depend on fake scarcity / pressure:
Is the outcome definite or random:
Are odds, eligibility and purchase restrictions correct:
Currency multiplier / economy side effects:
Cancellation, duplicate purchase and error behavior:
Measurements: payer, nonpayer, active play, retention, economy:
Verdict: APPROVE / REWORK / REJECT:
```

## Template 11 — weekly LiveOps planning

```text
Week ending:
Biggest urgent patch risks:
Biggest repeat-loop friction:
Top 3 observed player requests:
Primary dashboard concern:
Competing explanation from cohort mix:
What comparable games are doing (date/source):
Patch release items:
One metric-driven experiment:
One meaningfully new content/goal item:
Rollout/backout plan:
Next review date:
```

## Template 12 — postmortem

```text
What was the original design promise:
What we shipped / date:
What players actually did:
What worked unexpectedly:
Where the first-loop funnel lost players:
Which design assumptions were wrong:
Which changes had measured improvement:
Which metrics were not instrumented properly:
Any negative consequences for nonpayers/new users:
What we'd reuse in a completely different game:
What we'd explicitly never repeat:
Next falsifiable hypothesis:
```
