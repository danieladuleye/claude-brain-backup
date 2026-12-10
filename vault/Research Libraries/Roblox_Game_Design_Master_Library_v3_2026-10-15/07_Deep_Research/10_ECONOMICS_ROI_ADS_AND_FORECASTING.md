# Game business math: acquisition economics, paid campaigns and lifetime value
**Primary sources:** [Roblox Ads Manager metrics](https://create.roblox.com/docs/production/promotion/ads-manager), [Roblox monetization analytics](https://create.roblox.com/docs/production/analytics/monetization), [Roblox economy balancing](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Roblox analytics](https://create.roblox.com/docs/production/analytics).

## Define the units before doing math
**Impression:** sponsored tile shown. **Click:** user clicks tile. **Play:** Roblox campaign-reported start of a session; not necessarily a new unique player. **New user:** distinct account first joining. **Activation:** a design-specific meaningful event (first full loop, first creation), not a platform-wide universal definition. **Retained user:** from a specific cohort returns within the selected retention convention. **Gross Robux spend:** Robux users spent on purchases. **Developer proceeds:** what developer earns after platform mechanics and applicable accounting; not necessarily equal to gross spend. **Cash proceeds:** conversion/out-of-pocket values where allowed. Keep them separate.

## Acquisition funnel formulas
- `CTR = clicks / impressions`
- `click_to_play = attributed_plays / clicks` (note attribution windows may differ)
- `PTR = plays / impressions` for chosen channel and platform-defined variant.
- `CPP = ad_spend / ad_attributed_plays` (Roblox Ads Manager directly reports CPP).
- `CPNU = ad_spend / paid_new_unique_players`, if available.
- `activation_rate = activated_new_players / new_players_with_observable_eligibility`.
- `CPA_activated = ad_spend / activated_new_players`.
- `payer_conversion = paying_users / eligible_unique_users`.
- `ARPDAU = revenue / DAU` for the appropriately defined currency/time window.
- `ARPPU = revenue / paying_users`.
- `D1 = cohort_users_who_return_on_D1 / eligible_D0_cohort`.
- `D7 = cohort_users_who_return_on_D7 / eligible_D0_cohort`.
- `ROAS = campaign_attributed_earnings_USD / campaign_spend_USD` (only after valid conversion; Roblox campaign value and attribution rules apply).
- `blended_CAC = total_acquisition_spend / acquired_unique_players` with a clear spend/source policy.

## LTV without magical multipliers
`Cohort observed value through day 30 = total net attributable developer contribution from an acquired cohort during D0–D30 / unique acquired users in the cohort`.
One can estimate longer periods, but uncertainty rises sharply for young games. Use observed time windows and label any modelled 'day 90 LTV' as projection. Do not treat anecdotal D1 as proof that a campaign will recover ad spend. You need assumptions for revenue by age of cohort, active days, conversion, expenses and changes in game design.

### Cash-flow sanity example (all fictional)
Imagine ad spend of **$30 USD** and 600 *new unique* players = **$0.05 CAC**. If cohort contribution after 30 days is **$0.03 per acquired player**, then total contribution = $18 and day-30 ROAS = **0.6**, meaning not recouped within 30 days. A further $0.02 projected would reach $30 (ROAS 1.0), but only if supported by evidence, not wishful thinking. For Roblox, convert appropriately and *never* value every Robux earned at an unverified or arbitrary USD exchange rate. Campaign objectives/reporting may include Creator Rewards and in-game ads, as documented, and exclude some subscription revenue.

## How to budget when you have no data
Stage 1: spend nothing or a very small capped test, recruit friends and relevant testers, instrument. Stage 2: limited acquisition experiment to estimate early bounce and activation. Stage 3: if activation, cohorts and integrity look healthy, increase in controlled steps with a cap you can afford to lose. Stage 4: compare actual source/creative cohorts, and stop if marginal cost of quality players exceeds conservative observed value. Don't borrow money expecting a 'viral spike'.

## Opportunity cost matters
A developer hour spent adding a monetization frame could instead fix a broken movement input or spawn an event. Rank tasks by expected player value and confidence, not simply estimated Robux revenue. ROI for your own time can be estimated as `incremental net value / (development hours × realistic opportunity cost)` but such figures are usually speculative until tested.

## Forecasting error bars
Run three scenarios: conservative (weak return), base (observed trajectory), optimistic (good but evidence-based). For each: cohort size, activated %, D1/D7, revenue by cohort age, player-acquisition cost, content-maintenance cost, platform fees/conversion, downside. Record assumption owner and evidence link. Update the forecast monthly rather than claiming guaranteed profit.

## Example sensitivity table (hypothetical, not benchmark)
| Metric | Case A | Case B | Why it matters |
|---|---:|---:|---|
| 1,000 paid-new users | 1,000 | 1,000 | Same acquisition volume |
| Cost per new user | $0.04 | $0.04 | Same budget = $40 |
| First-loop activation | 20% | 45% | Better experience reaches more players |
| D1 cohort return | 6% | 15% | Better early satisfaction / next-session pull |
| Day-30 contribution per paid user | $0.02 | $0.06 | Net value hypothesis |
| Total day-30 value | $20 | $60 | B has ROAS 1.5 before additional overhead |

The table does **not** imply doubling retention automatically triples earnings; values are freely chosen to teach decision discipline.

## Source-of-truth monetary ledger
Keep accounting fields: `date, ad_account, game, campaign, objective, credit_spend, fiat_spend, conversion_assumption, attributable_plays, new_users, activated_users, D1, D7, attribution_window, observed_cohort_proceeds, net_operating_cost, confidence, notes`.

**Never do this:** convert a Roblox ad cost in credits to a fake '$0.003 per Robux' without validating rate/timing. The Ads Manager UI and DevEx rules change; account for current rates, taxes/fees and the fact paid Robux/ad credits and earned Robux are not identical.
