# Soccer Card Shop monetization receipt pattern

Status: verified in the connected Studio place; final post-edit playtest and publish still required.

- Keep exactly one `MarketplaceService.ProcessReceipt` handler.
- Product IDs resolve through one manifest. Unknown IDs return `NotProcessedYet`.
- Cash, Open Now credits, and timed luck are committed with the receipt ID in the same player-data `UpdateAsync`; retries cannot duplicate those grants.
- Pass gifts use a developer-product intent saved before the prompt, an idempotent target entitlement store keyed by receipt ID, and a buyer receipt commit afterward.
- Before a gift prompt, compare buyer and recipient price levels using `GetUsersPriceLevelsAsync`. Fail closed if either level is unavailable or the levels differ.
- Render live Marketplace prices with `GetProductInfoAsync`; config prices are only fallbacks.
- Paid-random packs and paid luck stay unavailable until `PolicyService` eligibility is known and exact outcome odds are visible before purchase.
- Do not create one developer product per upgrade level for this game. It creates catalog and shop noise and weakens the free progression loop.

Implemented release catalog:

- Four permanent passes: Auto-Collect Cash, 2x Cash, Fast Packs, VIP.
- Four repeatable developer products that gift the matching permanent entitlement.
- Five cash bundles.
- Open Pack Now, Open All Packs, 2x Offline Earnings, and 10x Pack Luck for 15 minutes.

2026-10-12 source audit: the new Starter Pack product (3718055538) is configured off-sale at 9 Robux. Its receipt path grants $10K plus one normal Gold and one normal Team of the Week pack through durable escrow. Those packs still roll player cards when opened, and `CardCollectionConfig.RollCard` changes effective outcomes with live luck and a natural-roll lane. A static list of base card weights would not be an honest paid-random disclosure. Keep both the Creator Dashboard sale switch and `MonetizationConfig.DevProducts.STARTER_PACK.SaleReady` off until the purchase UI shows all actual player-outcome percentages for each included pack under the applicable luck rules. This is source inspection, not a completed purchase playtest.

