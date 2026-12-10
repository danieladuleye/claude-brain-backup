# Growth analytics and experimentation: detecting what is wrong and what to fix
**Primary:** [Analytics overview](https://create.roblox.com/docs/production/analytics), [Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard), [Funnels](https://create.roblox.com/docs/production/analytics/funnel-events), [Acquisition](https://create.roblox.com/docs/production/analytics/acquisition), [Retention](https://create.roblox.com/docs/production/analytics/retention), [Experiments](https://create.roblox.com/docs/production/experiments), [Performance analytics](https://create.roblox.com/docs/production/analytics/performance).

## A metric is a question, not the goal of game design
**DAU** tells you how many distinct people play per day, not whether they're happy. **Session time** can be satisfying engagement or merely waiting/AFK. **Retention** shows return behavior, not the exact cause. **Revenue** can be positive without the economy being fair or sustainable. Combine metrics with observation and player explanations.

## Instrument a generic experience
Every game should have a clearly named first-session funnel that matches *its actual core loop*: `join_started → world_loaded → first_input → first_meaningful_action → first_outcome → first_reward_or_progress → loop_repeated → session_exit`.
For non-reward games, rename `reward_or_progress` to `first_storybeat` or `first_creation`. Add progression: `starter_goal_set → first_upgrade → next_area → first_advanced_action → midgame_milestone`. Add shop: `opened_shop → viewed_offer → attempted_purchase → receipt_confirmed` but avoid logging purchase outcomes incorrectly. Roblox's official funnel system uses AnalyticsService funnel APIs and user-friendly steps.

**Every event** should have: event_name, player identifier handled securely inside platform, timestamp, stage/zone, platform/device, version/build number, variant where applicable. Use standardized fields and avoid personally identifying/sensitive freeform data. Debounce duplicate transitions; test in a real published environment before believing reports.

## Key retention cohorts
D0 first play; D1 second-day return; D7 seventh-day return; D30 thirtieth-day return. Roblox reports cohort-based views and rolling windows; always check the dashboard's actual definition, denominator and timezone. D1 low often points toward weak introduction/promise or first engagement; D7 low may reflect progression depletion; D30 low may reflect long-term goal exhaustion, but these are hypotheses, not guaranteed diagnoses.

## Acquisition splits you need
Home recommendation vs Search vs Sponsored vs off-platform share links vs friends/social vs events; new vs recently active vs resurrected; mobile vs PC vs console; key language/region; first gameplay version; payer vs non-payer (for relevant outcomes). Never use blended average as proof a specific campaign worked when traffic composition changed.

## Core diagnostic trees
**Low acquisition:** check metadata relevance and creative play-through, source mix, eligibility and search. **High early exits:** instrument join/load/controls/action; observe novice recording; audit performance. **Low repeat:** check action variety, wait time, payoff pacing, perceived agency. **Low D1 despite good FTUE:** show visible next-session goal and returner experience; test two versions. **Low D7:** inspect progression stage distribution, mastery opportunities and freshness. **Monetization issues:** shop view-to-purchase funnel, willingness-to-pay interviews, offer trust, economy sinks, payer vs free retention. **Event failure:** compare actual participant cohorts, not just total DAU spike.

## A/B testing: distinguish causal evidence
Roblox Experiments currently supports in-game and matchmaking tests and requires active config keys; docs specify experiments lasting 14–60 days and minimum detectable effect estimates. **Small samples produce high uncertainty.** One weekend with 200 players may be enough for qualitative insight, not a reliable 1-point D1 uplift test. Predeclare primary metric and a harm guardrail. Avoid trying 20 changes simultaneously; seasonality and acquisition mix can confound before/after comparisons.

**Example test:** New tutorial A vs B. Primary: first meaningful loop completion rate. Secondary: early bounce, D1, mean session time. Guardrails: mobile performance, error and stuck-player rate. Mechanism: A invites immediate action; B starts with text screens. Interpretation: if A improves completion but lowers D1, examine longer-term player expectations instead of shipping unconditionally.

## Beware of survivorship and selection bias
A player who bought a pass may play more *because they were already more engaged*, not because the pass created engagement. Co-play correlates with retention but self-selection can matter. Paid traffic might appear low quality because targeting differs. An update DAU spike may be just extra ads. When assigning a cause, use randomized experiments when possible or compare carefully matched cohorts, alongside interviews.

## Practical seven-metric weekly scorecard
1. New unique players by acquisition source.
2. First-play bounce, split by device/source.
3. First-loop completion and median time-to-first-outcome.
4. Second-loop attempt and voluntary restart.
5. D1/D7 cohorts by version and source.
6. Social/co-play or feature engagement aligned with the actual fantasy.
7. Error/crash and payer trust indicators (purchase success, complaints) alongside contribution revenue.

Run a short written review: 'What moved?', 'Was it a cohort mix change?', 'What behavior explains the move?', 'Which test is smallest?', 'What is the stop condition?' Avoid building a giant dashboard with no decisions attached.

## Funnel mathematics, with a caveat
Suppose 1,000 entrants; 700 load; 420 act; 210 complete the first loop; 120 try a second; 40 return D1. Then step-wise conversion rates are 70%, 60%, 50%, ~57%, ~33% (return rate denominator matters). Total first-loop activation = 21% of entrants. These are **illustrative values only**. Distinguish conditional step rates from absolute rates. For an event that can be skipped or repeated, a simple linear funnel may misrepresent behavior.

## Data quality checklist
Versioned event schema; sample events checked by live session; no events duplicated on reconnect; single source of truth for currency/purchase outcomes; stage-specific funnel definitions; cohorts not mixing newly acquired with returners; timezone known; retention sample sizes visible; suppressed/small demographic groups not overinterpreted; platform outages and campaign dates annotated.
