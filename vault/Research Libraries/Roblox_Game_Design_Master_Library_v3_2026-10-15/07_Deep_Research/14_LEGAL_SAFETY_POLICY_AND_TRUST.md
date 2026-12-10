# Trust, advertising disclosures, moderation, IP, age and platform policy
**Primary:** [Roblox ad integrations](https://create.roblox.com/docs/production/promotion/ad-integrations), [Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads), [Roblox safety](https://create.roblox.com/docs/safety), [Roblox experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications), [FTC influencer guide](https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers), [Roblox discovery policy](https://create.roblox.com/docs/discovery). This is practical design guidance, not legal advice.

## Compliance is part of game design
A misleading ad, stolen title art, exploit-vulnerable currency, unmoderated user-generated text or inappropriate off-platform outreach can harm players, trigger moderation and destroy the business. Plan policy before launching ads, influencers, contests or random rewards.

## Key principles
- **Don't deceive:** never promise Robux, real cash or content that isn't in the game. A title/thumbnail must correspond to actual gameplay.
- **Disclose paid promotions:** compensated in-game brand assets must follow Roblox ad integration review/registration and labelling requirements. Paid creator posts must clearly state sponsorship under applicable platform/legal rules. In the U.S., FTC guidance covers free perks and non-cash compensation.
- **Age/geo eligibility:** Roblox provides PolicyService for region and age-specific restrictions, including ad eligibility, external links and paid random items. Use supported APIs and current policy for actual account-level rules.
- **Don't coerce:** rewarded videos are voluntary, may not block progression, and reward claims must be accurate and non-random.
- **Protect privacy:** avoid collecting children's off-platform contact details, birthdates, real addresses or messages as marketing leads. Follow Roblox community and age rules.
- **Respect IP:** copied competitor art/code/assets, unlicensed music, logos of real teams/players/brands or cloned thumbnails may expose you to takedowns. Use your own or properly licensed assets.
- **Secure the economy:** server-authoritative validation for currency, grants, premium entitlements, trading and progress. Don't expose exploit methods or prize-manipulation features.
- **Moderate communities:** contests and UGC need reporting/escalation policies; avoid encouraging harassment or targeted griefing.

## Giveaways and competitions
Write eligibility, rewards, exact dates, selection method, regional limitations and rules clearly. Do not imply an ordinary Robux or cash giveaway is endorsed by Roblox. Be especially careful with prizes tied to spending, random chance, sweepstakes or off-platform sharing because the legal and platform consequences vary. Safer alternatives: transparent skill events, cosmetic participation rewards, or in-game achievement recognition.

## Influencer campaign checklist
Material relationship disclosed in the video/post itself; deliverables and usage rights confirmed; truthful claims; trackable link; no fake view guarantees; no undisclosed pay-for-positive-review condition; creator audience appropriate; in-game reward not misleading; rules and creator agreements recorded.

## Crisis response
If a monetization grant fails, stop the offer, preserve receipts/logs, repair idempotency, make affected players whole where verified, post a clear message, and test before resuming. If a suspicious exploit corrupts economy, disable vulnerable feature via flag, preserve server evidence, hotfix validation and audit persistent profiles. If ad artwork violates policy, stop spend and replace with compliant creative, not a disguised duplicate.

## Review often
The Roblox policies, age-checking and advertising tools evolve. This is a snapshot from October 2026, not a permanent eligibility document. Before a paid launch, re-read the official linked policies rather than relying on saved numeric thresholds.
