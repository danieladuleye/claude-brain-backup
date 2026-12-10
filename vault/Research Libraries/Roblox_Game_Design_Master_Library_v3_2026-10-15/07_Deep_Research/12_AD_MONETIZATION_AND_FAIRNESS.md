# Monetization beyond Robux products: rewarded video, integrated ads and player trust
**Primary:** [Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads), [Ad integrations](https://create.roblox.com/docs/production/promotion/ad-integrations), [Monetization foundations](https://create.roblox.com/docs/production/game-design/monetization-foundations), [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Platform safety](https://create.roblox.com/docs/safety).

## Separate the models
**Gamepass:** one-time purchased benefit. **Developer product:** repeatable purchase; for rewarded video ads, Roblox explicitly requires the reward to be granted via an eligible developer product. **Subscription:** recurring benefit, requires sustained value. **Season pass:** timed, task-based free/premium progression. **Rewarded advertising:** player opts to watch a video to receive a clearly named reward. **Brand integration:** compensated brand placement/promotion, with specific platform disclosure and moderation rules.

## Rewarded video ad facts (2026 docs, eligibility changes possible)
- Ad duration roughly **6–30 seconds**, click-to-play opt-in; safe placement at natural pauses.
- Reward must be specific, meaningful, available via developer product, and **not randomized**; never promise Robux, never block required progression behind ad viewing.
- Official docs recommend benefits comparable in value to roughly **3–10 Robux**, not a revenue guarantee or mandatory price.
- Publisher: age 13+, ID verification, 2FA, good standing. Game: public/unrestricted, approved maturity questionnaire, and roughly **2,000 unique visitors per month**, among other eligibility rules.
- Ad serving varies by region/eligibility; client should check availability near the moment of showing an offer; server should grant valid receipt-based rewards.
- Metrics include ad opportunities, requested/filled, impressions, rewards, fill rate, EPM and opt-in; compare placements carefully.
- Show ads only to eligible users and observe PolicyService/Roblox restrictions; Roblox documentation says video ads only for 13+.

## Rewarded ad design that does not destroy retention
Good context: after finishing a level, a *voluntary* bonus supplies one additional attempt, cosmetic item or small resource grant. Bad context: surprise full-screen ad while being chased; character dies during video; random reward with hidden probabilities; gameplay locked behind ad view; broken completion grants. The player must know reward and conditions beforehand, and receive it after completion.

## Brand and immersive integrations
Custom sponsored content, brand portals and off-platform product placements can count as advertising even if they are creative in-world assets. Roblox's ad integrations page requires registration, labelling, review and standards compliance for applicable integrations. A brand asking you to add a billboard is not automatically exempt from disclosure. Check all platform policy and legal requirements before publishing.

## Monetization as economic design
The goal should be a voluntary value exchange. Monetizable benefits include cosmetics, capacity, personalization and convenience where appropriate. Avoid an early mandatory paywall that destroys the fantasy for free players; avoid presenting a price only after deliberately making the game unplayable. Measure post-purchase retention and complaints, not just conversion.

## Fair RNG
Random reward tables affect perceived fairness, session pacing, economy and monetization. Distinguish optional non-monetized random drops, directly bought random products and rewards from ads. Platform policy may restrict paid random items by age/location; verify current PolicyService and disclosure requirements. Rewarded video ad rewards **cannot be randomized** under Roblox's documented format.

## Economic impact of in-game ad rewards
Let `eligible_viewers × ads_per_viewer × reward_amount` approximate maximum generated currency. Compare this to normal earnings and intended price pacing; add sinks or smaller grants if the event drives inflation. If users are running videos instead of playing because rewards dominate, you're training people away from the actual core loop.

## A/B rollout and ethics
Test in small controlled groups where supported. Guardrails: D1/D7, negative feedback, average actual active engagement, payer conversion, reward errors, crashes. Monitor whether ads are offered equally appropriately; no misleading opt-in or false urgency. Test *value and placement* before scaling impression count.

## Rewards opportunity matrix
| Natural break | Possible ad reward | Why it might fit | Risk |
|---|---|---|---|
| Between levels | One replay token | Lets players retry skill game | Can trivialize challenge if overgranted |
| In crafting lobby | Fixed batch of materials | Clear value | Inflation, repeated farming |
| After building | Cosmetic paint | Encourages expression | Inappropriate as forced unlock |
| After a tough encounter | Small fixed booster | Eases frustration | Players feel pressured to watch |
| During fast combat | None | Avoid game disruption | Unexpected ad can create loss |

## Monetization health dashboard
Paying new users; payer conversion; spending per payer; free-player D1/D7; returning payer D1/D7; purchase funnel drop-off; refund/complaint sentiment; paid reward economy output; ad opt-in and completion; item sales by level; effective contribution (not raw gross spend). Correlations require interpretation. High spend by a tiny frustrated cohort is not a healthy long-term outcome.
