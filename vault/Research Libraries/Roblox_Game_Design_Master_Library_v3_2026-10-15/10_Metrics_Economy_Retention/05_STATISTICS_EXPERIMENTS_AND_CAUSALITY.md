# 05 — Actual statistical reasoning for live games

A/B tests are the right tool when a balance or UX change has ambiguous impact. Simple before/after comparisons are vulnerable to release hype, weekday mix, acquisition changes, seasonality, other experiments, external trends and platform changes. Roblox provides [Experiments](https://create.roblox.com/docs/production/experiments), [Configs](https://create.roblox.com/docs/production/game-design/analytics-essentials), and analytics to support iteration.

## The A/B test contract

Before launch write:

- **Hypothesis:** 'Lowering first-upgrade price from 400 to 250 improves first upgrade completion, thereby increasing D1, without reducing session depth.'
- **Population:** new users first joining after test start, consistent platform/source inclusion criteria.
- **Unit of randomization:** account-level persistent assignment; for shared-world mechanics, consider spillover and cluster assignment.
- **Primary success metric:** D1 for a fully matured new-user cohort (or first-loop completion for quick iteration).
- **Mechanism metric:** first-upgrade acquisition rate, active seconds to purchase.
- **Guardrails:** session survival, fail/save errors, earnings saturation, player complaints, payer behavior.
- **Stop plan:** minimum eligible cohort size, fixed analysis window, handling of multiple metrics, no repeated uncorrected peeking.
- **Decision threshold:** smallest improvement worth shipping, uncertainty interval, cost of a false positive.

## The most common statistics mistake

Testing 17 variants, checking every hour, and shipping the highest observed metric gives false confidence even if no variant truly helps. Multiple testing and peeking increase false-positive risk. If you can't preregister a properly powered test, label the result exploratory and replicate. Do not treat 'P < 0.05' as a magic game quality certificate.

## Understand sampling uncertainty

For a binary return metric, with n new users and observed proportion p, simple approximate standard error is `SE(p)=sqrt(p*(1-p)/n)`. For two independent cohorts A and B, `SE(pB-pA)≈sqrt(pA(1-pA)/nA + pB(1-pB)/nB)`. An illustrative 95% interval is estimated difference ±1.96 SE, under standard independence/large-sample assumptions. Prefer suitable experiment-platform methods when available.

**Worked purely fictional example:**

- A: 1,000 new users, 300 returned D1, 30%.
- B: 1,000 new users, 350 returned D1, 35%.
- Difference = +5 percentage points, relative uplift 16.7%.
- SE≈2.09pp; approximate 95% difference interval ≈ +0.9pp to +9.1pp.

That is more informative than shouting 'up 17%!'. Small cohorts may produce broad intervals that still include substantial harm; the decision must account for economic impact and guardrails. If user assignment is not random or retention days are immature, the confidence interval itself doesn't cure bias.

## Median versus mean and tails

Economy wallets are often long-tailed. Compute P10/P25/P50/P75/P90/P99, not just averages. `mean price-afford time=12 minutes` could conceal 25% of new players who never buy an upgrade; classify never-purchased separately instead of dropping them. For time-to-event, censor players who haven't yet progressed at observation end. Survival analysis (Kaplan-Meier-style) is often more appropriate than averaging only completers, because that creates survivorship bias.

## Cohort lifetime value and forecasting

30-day revenue per *original* new user cohort is observable after maturation; 'true LTV' is a prediction requiring retention/revenue decay assumptions. Forecast with a low/base/high scenario. Avoid assuming old viral cohorts behave like new paid cohorts. Measure acquisition spend/earned revenue with matching currency/cost basis and attribution model. A positive in-game Robux ratio does not imply positive real-world profit after creator compensation and platform policies.

**Example of estimated payback sensitivity (all fabricated):** If acquisition costs 8 Robux per new player; 30-day cohort revenue is 10 Robux/player *gross spent*; conversion to developer-earned net receipts may make payback negative. Need **net** realized income, not price tags. This is a warning against naive ROAS comparisons.

## Difference-in-differences / interrupted time series (observational fallback)

When randomization is impossible, compare a treated group and similar untreated group before and after a change: `(After_treated−Before_treated)−(After_control−Before_control)`. This only approximates causal impact under assumptions such as parallel trends, no other shocks, consistent event definitions, and limited spillovers. Never label an observational association 'proved'.

## Power before polish

If you have dozens of new users daily, an experiment on D30 requires long observation and will be noisy. Instead, detect huge problems with first-session action funnels and usability interviews; then check D1 as sample accumulates. Do not claim an invented global 'D1 of 30% guarantees success'. Official Roblox similar-game benchmarks are conditional, and discovery includes multiple personalized signals. See https://create.roblox.com/docs/production/analytics and https://create.roblox.com/docs/discovery .

## Robust diagnostic process

1. Check metric instrumentation and maturity.
2. Check client/server errors, save failures, performance regressions.
3. Look for cohort/source/device mix changes.
4. Identify a specific funnel stage, not merely D1.
5. Form several competing explanations.
6. Choose the smallest variable change that distinguishes them.
7. Preregister the metric and guardrails.
8. Run or replicate; then decide with uncertainty.

## What not to 'optimize' without context

Session duration can rise because of AFK; coin sinks can rise because of punitive mandatory fees; cash purchases can rise because a new update impoverished free players; a daily streak can inflate returns while making users resent the game. Qualitative interviews, player wellbeing and play quality are first-class guardrails.
