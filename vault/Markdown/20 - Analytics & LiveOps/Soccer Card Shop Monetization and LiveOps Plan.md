---
tags: [roblox, liveops, monetization, card-shop]
status: plan-not-yet-live
verified: 2026-11-01
---

# Soccer Card Shop Monetization and LiveOps Plan

Label: design plan. Prices are first guesses, no player data yet. Sources: Daniel's Card Game Thing `MonetizationConfig` and Tackle shop (read in Studio), `steal-monetization` lessons. A web search found no public pass list for rival card shops, so nothing here is benchmarked against them.

## Rules

- Sell convenience and speed, never a random result for Robux. Packs are only bought with in-game cash, which avoids the paid random items rules.
- Every purchase shows its price first. No fake "sale" or "limited" labels.
- An action product that can't happen right now doesn't charge (`NotProcessedYet`).
- The game must stay fully playable and completable for free.

## Passes (built, ids 0)

| Pass | Robux | Effect |
|---|---|---|
| VIP | 349 | Every sale +25% |
| Double Cash | 249 | Every sale x2 |
| Lucky Packs | 199 | Double top card chance |
| Quick Change | 129 | Till counts change, tip kept |
| Big Hands | 99 | Carry 10 packs, not 5 |

Card Game Thing's Auto-Collect and Auto-Bargain ideas map to the Cashier pad, which is earned with cash here. Consider an Auto-Bargain pass later.

## Products (built, ids 0)

Starter Bundle 49 (once), cash 49, 199, 799 (scaled to best pack so they stay useful), Customer Rush 39, Call the Weather 79, Restock Orders 19.

Later ideas: 2x cash for 15 minutes, Skip Delivery, gifting (needs a twin product per pass, see Gifting and Receipt Laws).

## Badges (built, ids 0)

Welcome, First Pull, First Sale, Shopkeeper (100 sold), Card Tycoon (1,000 sold), Mutated, Five Stars (25), Phone Boss (10), Millionaire.

## LiveOps

- Daily: daily reward streak (built, auto-collected), weather cycle every 5 minutes (built), online orders restock every 5 minutes (built).
- Weekly: one limited mutation weekend, doubled weather chance. Needs a server flag; use Configs for safe rollback.
- Update cadence: new card set or furniture set every two weeks, with one code per update.
- Group: reward for joining the group, not built.
- Measure: first sale rate (`Telemetry.Onboarding` exists), D1, session length, payer rate. Change one price at a time.

## Before launch

Create the passes, products and badges, paste ids into `PackCards.Store` and `PackCards.Badges`. Regional pricing is on by default, so show prices from `GetProductInfo`, not config. Not done yet.
