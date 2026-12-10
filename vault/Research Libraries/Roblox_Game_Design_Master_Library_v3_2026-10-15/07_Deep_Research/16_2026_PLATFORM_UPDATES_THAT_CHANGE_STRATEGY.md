# 2026 platform details that materially change strategy: check these first
**Verified as documented October 15, 2026; platform may change.** This file resolves frequently confused claims from older Roblox guru videos.

## 1. Home thumbnail personalization is a separate system from ad creatives
[Official Roblox Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails) says activating **2–5 Home Page thumbnails** triggers thumbnail personalization, which learns which image is strongest for different recommendation audiences on the Home page. It does not simply choose one globally. Dashboard reports Home impressions, qualified plays, qualified play-through rate and winning segment. Roblox reports that in a test the feature produced an average +8.5% improvement in qualified PTR; this is **Roblox's aggregate test claim, not a forecast for your game**. They recommend retaining multiple active thumbnails and testing new ideas at major updates.

In contrast [Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager) allows up to **10 distinct sponsored creative thumbnails per campaign**. The two mechanisms should not be described as one A/B test or configured the same way. **Research action:** compare *Home thumbnail personalized QPTR* separately from *Sponsored campaign CTR / CPP / downstream activation*. Neither alone proves retention.

## 2. Creator Rewards replaced old Engagement-Based Payouts
[Creator Rewards](https://create.roblox.com/docs/creator-rewards) describes Daily Engagement and Audience Expansion reward types, including detailed eligibility and a 60-day holding period. [Deprecated Engagement-Based Payouts](https://create.roblox.com/docs/production/monetization/engagement-based-payouts) says the old program was replaced effective **July 24, 2025**. Do not advise 'Premium Payout farming' based on old tutorials. Current program rules may depend on active spenders, minimum time and audience definition; review latest framework before forecasting revenue. [Monetize Your Games](https://create.roblox.com/docs/monetize-experiences) and the Monetization dashboard provide current alternatives.

## 3. Roblox explicitly separates paid and organic ranking signals
[Discovery FAQ](https://create.roblox.com/docs/discovery-faq): engagement/retention/monetization from ad-acquired users do **not** directly enter Recommended For You ranking signals. Paid sources can help retrieval/discovery, but organic Home recommendation cohort performance controls organic ranking. A high budget does not buy a pass on a weak first loop.

## 4. New-game recommendations can begin immediately
The same [Discovery FAQ](https://create.roblox.com/docs/discovery-faq) says new games don't wait 28 days before consideration. Signals start from first-session PTR and bounce, then gradually include later play days. Don't wait for a mythical '30-day unlock'; equally, don't promise instant wide distribution because a few friends enjoyed the beta.

## 5. Sponsored goals and reporting evolved
[Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager) currently names **Plays**, **Earnings (limited)** and **Engagement** objectives, with automated bidding, tailored audiences and detailed attribution; plays/earnings data can lag up to 48 hours, with accrual windows reaching 30 days. Older guides discussing exclusively CPM-bidding or obsolete 'user ads' should be reverified.

## 6. Analytics supports configs and deliberate experiments
[Experiments](https://create.roblox.com/docs/production/experiments) supports controlled tests with declared metrics, typically lasting 14–60 days, and [Configs](https://create.roblox.com/docs/production/configs) supports staged changes, targeted variants and live value updates. Don't change prices, balance and tutorial independently during one uncontrolled ad test then attribute the outcome solely to the thumbnail.

## 7. Events can be a legitimate distribution surface
[Experience events](https://create.roblox.com/docs/production/promotion/experience-events) provides public detail pages, RSVP/notifications, update announcements, event attribution, and selected off-platform featuring. The doc lists specific event limit and featuring eligibility details that can change. Make events worth attending, not empty countdowns.

## 8. Rewarded videos have strict rules
[Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads) has creator/experience eligibility conditions, opt-in requirements, fixed rewards via developer products, no random rewarded item, no forced progression, 13+ ad eligibility and reporting by placement. These are not generic unrestricted ad popups.

## 9. Creator-earnings headlines are not a typical creator's income
[Roblox platform monetization page](https://create.roblox.com/docs/monetize) highlights success of top creators, but this is a highly selected group. Do not use top-1,000 means or viral YouTuber screenshots to forecast a new developer's income. Use your cohort proceeds and actual campaign costs.

## Practical implication
Prioritize truthful creative → meaningful first action → low bounce → repeat enjoyment → returning cohorts → social repeatability → sustainable content and monetization. Use Home personalization, paid ads, events, Creator Rewards and content creators as *multipliers*, not substitutions for gameplay.

## 10. August 2026: reported real-time alerts, conditional configs and a practical Uplift Games case
[Roblox official August 24, 2026 article](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform) describes real-time performance alerts, experiment early-warning guardrails, improved segmentation and conditional configs. In a first-party interview, Adopt Me! developers described testing trading-matchmaking variables, discovering that friend-currency incentives encouraged spam, and catching a technical error with fish rendering during an event using crash/frame-rate signals. **Transfer lesson:** all design incentives can be gamed; instrument guardrails and preserve rollback. This is a real first-party-reported studio case, not an independently audited experiment. See `19_EVIDENCE_BACKED_ROBLOX_CASE_STUDIES.md`.
