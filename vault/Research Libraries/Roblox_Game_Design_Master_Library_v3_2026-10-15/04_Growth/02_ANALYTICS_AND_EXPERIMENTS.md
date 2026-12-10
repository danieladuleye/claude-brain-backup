# Game analytics and experiment design: from dashboard to better decisions

**References:** [Roblox Discovery](https://create.roblox.com/docs/discovery), [Funnel Events](https://create.roblox.com/docs/production/analytics/funnel-events), [Engagement](https://create.roblox.com/docs/production/analytics/engagement), [Retention](https://create.roblox.com/docs/production/analytics/retention), [Economy Events](https://create.roblox.com/docs/production/analytics/economy-events), [GameAnalytics cohorts](https://www.gameanalytics.com/blog/how-to-think-about-retention-in-games), [Tizzy metrics captions](https://prepublish.ai/youtube-transcript/HFcegpPPvpI).

## 1. Start with a question, not a giant event taxonomy

Questions → important milestones → event definition → consistent measurement → cohort comparison → decision. A hundred unreviewed events can create noise and maintenance burdens. Track the first complete loop, high-value repeats, progress milestones, purchase safety and social return actions.

## 2. Generic event funnel (rename for each game)

| Step | General event | What drop-offs may indicate |
|---:|---|---|
| 1 | `session_playable` | Load/character/UI problems |
| 2 | `first_core_action_started` | Initial objective inaccessible/unclear |
| 3 | `first_action_outcome` | Input/skill difficulty, feedback |
| 4 | `first_reward_secured` | Reward transition, perceived ownership |
| 5 | `first_upgrade_or_goal` | Progression explanation/economy |
| 6 | `first_full_loop_completed` | Main game cycle too complex/long |
| 7 | `second_loop_started` | Success didn't motivate repetition |
| 8 | `second_loop_completed` | Depth/replayability or rising friction |

Not every genre needs rewards/upgrades. Social sandbox versions might log `first_creation_shared`, `first_interaction_with_other_player`, `second_creation_started`. Use semantics native to the fantasy.

## 3. Metrics and their different meanings

- **PTR / playthrough rate:** did an impression on Home turn into game entry? Packaging and target audience influence it, not just gameplay.
- **First-play bounce:** short first sessions, including current `<60 sec` and `61–180 sec` segments in Roblox Discovery docs. Load/controls/promise mismatch are candidates.
- **Time to first core action:** leading indicator of FTUE clarity; requires instrumentation.
- **First-loop completion:** success of the actual advertised loop, not tutorial box dismissal.
- **Repeat-action rate:** fraction who voluntarily start another action, not just remain connected.
- **Play days per user:** how often cohorts return; not interchangeable with length of one session.
- **Co-play:** intentional return with friends when platform supports it; relevant for social systems.
- **D1/D7/D30 retention:** day-offset return, with cohort definitions per dashboard.
- **Median active session vs total session:** helps distinguish idle/AFC/forced video time from interactive value.
- **Conversion/revenue:** economic outcomes; important but not proof of enjoyment.

## 4. The difference between an observation and a cause

**Observation:** 62% of new users stop before collecting a first object.  
**Hypothesis:** the object affordance is unclear on mobile.  
**Evidence:** replay shows mobile users tapping unresponsive area; desktop users succeed.  
**Experiment:** enlarge hit region and add a context cue for mobile only.  
**Primary measure:** `first_object_collected / session_playable`, within comparable mobile cohorts.  
**Guardrails:** unintended pickups, frame time, day-one return, task quality.  
**Decision:** keep only if improvement holds and negative effects remain acceptable.

Never say a metric 'proves' a design theory without ruling out acquisition changes, platform distribution, event timing, overlapping releases and implementation defects.

## 5. Segmentation before interpretation

Always consider **device**, **country/language** where legitimate, **source of traffic**, **new vs returning**, **experience version**, **progression level**, **solo vs friends**, and **network/performance cohort**. Treat users' privacy appropriately; avoid collecting sensitive personal information or over-segmenting tiny groups.

**Selection-bias trap:** Players who reach level 50 will usually have better retention because reaching level 50 requires engagement. Don't assume level 50's existence *caused* retention. Randomized exposure or careful causal analysis is required.

## 6. A/B experiment template

```
Experiment ID / date:
Observed problem:
Qualitative evidence:
Quantitative baseline (cohort and sample size):
Hypothesis and mechanism:
Treatment vs control (exact difference):
Exposure/assignment design:
Primary metric:
Secondary metric:
Guardrail metrics:
Start/end, exclusions, seasonality:
Result with uncertainty and segments:
Decision: keep / roll back / iterate / not enough evidence
Learning and next experiment:
```

**Sample-size caution:** with 10 participants, a 20-point swing may be noisy. Don't overstate certainty. When a formal significance/power analysis isn't feasible, say it's a directional pilot and ask for more data.

## 7. Diagnosing a poor metric (hypothesis tree)

| Symptom | Test FIRST | Alternative explanations |
|---|---|---|
| Low PTR | Title/thumbnail promise and audience targeting | Game appeared to uninterested cohorts |
| High <60s bounce | Loading, first action, control, expectations | Device crash, slow network, wrong content rating |
| Good first loop, low repeats | Next goal legibility, action fatigue | External interruptions, finite-game intent |
| Good first-session, low D7 | Long-term goals, content exhaustion, co-play | Weak notification/return path; genre naturally finite |
| Low payer conversion | No relevant offers, poor placement clarity | Audience low spend preference; access limits |
| Monetization up, playtime down | Pay-to-skip/core loop cannibalization | Event-driven cohort changes |
| Huge session time, poor D1 | AFK/idling, mandatory wait, misleading acquisition | A highly niche audience with long one-off sessions |
| High failure at one funnel stage | UI/geometry/skill/checkpoint | Event logging bug |

## 8. Clean instrumentation rules

- Events should fire after **server-validated state changes** where appropriate.
- Use monotonically ordered timestamps and idempotent first-time milestones.
- A first action, completed action and claimed reward are *different events*.
- Log expected/actual RNG outcome distributions in safe aggregate form.
- Don't count blocked/soft-locked users as successful tutorial completions.
- Verify analytics on actual published test experiences as Roblox requires for certain event types.
- Keep a data dictionary with a precise definition, version, owner, date and expected frequency for every metric.
- Back up player progress; tests must not corrupt real save data.

## 9. Metric interpretation examples

**Example A:** PTR up after spectacular ad creative, 0–60s bounce worse. It may be a promise mismatch; inspect first-play recording and acquired audience.

**Example B:** 5-minute session survival rises after an unskippable 20-second animation, but first reward and second run rates drop. Cosmetic 'engagement' masked friction.

**Example C:** Daily rewards improve daily logins but active repeated actions per returning user fall. Returns may be transactional rather than fun.

**Example D:** Social gifting raises friend co-play but increases spam. Keep the core positive effect while tightening consent/cooldowns.

## 10. The decision cycle

**Observe → triangulate → hypothesize → change minimally → measure comparable cohorts → evaluate guardrails → write down learning.** A designer should be willing to roll back a beautiful feature if it consistently worsens the player experience.
