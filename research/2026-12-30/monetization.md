# Monetization, 2026-12-30
## Tools
- Game passes: one-time permanent perks (2x cash, VIP, extra slots). Common price anchors: 49 / 99 / 199 / 399 / 799 R$.
- Developer products: consumables (currency packs, boosts, revives). Must be granted in ProcessReceipt idempotently (record PurchaseId in a DataStore before returning PurchaseGranted).
- Roblox Subscriptions: recurring monthly perks, priced in local currency. Good for VIP-style ongoing value.
- Other: Rewarded video ads / Immersive ads (eligibility rules), Premium Payouts (engagement-based payout from Premium players' playtime), commerce/UGC sales.
## Pricing rules of thumb
- Offer a cheap first purchase (25-99 R$) to convert non-payers, then a best-value bundle tag on mid-tier packs.
- Currency packs scale bonus % with size (for example +10%, +25%, +50%).
- Show real Robux prices. Avoid layered currencies that hide cost.
- Use PriceOptimization / price testing in Creator Hub where available, rather than guessing.
## Paid random items policy (MANDATORY)
- Disclose odds before purchase for anything random bought with Robux or with currency bought with Robux (keys, spins, re-roll tokens, eggs).
- Luck boosts must explain their effect, and the displayed odds must update live while active.
- A shared odds line for equal-odds lists is OK ("Odds for each item listed below: X%").
- Check PolicyService:GetPolicyInfoForPlayerAsync: if ArePaidRandomItemsRestricted is true, block or remove paid random generators for that user. Respect IsPaidItemTradingAllowed for trading.
## Links
- https://create.roblox.com/docs/production/monetization
- https://create.roblox.com/docs/production/monetization/paid-random-items
- https://create.roblox.com/docs/production/monetization/developer-products
- https://create.roblox.com/docs/production/monetization/game-passes
- https://create.roblox.com/docs/production/monetization/subscriptions
- https://create.roblox.com/docs/reference/engine/classes/PolicyService
