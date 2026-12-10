---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (roblox-gifting-and-receipts)
---

# Gifting and Receipt Laws

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

## A gifted pass is never the pass

A game pass purchase **always bills and grants to the buyer** — there is no "buy this pass for that player" prompt, and a pass can only be owned once. So every giftable pass needs a **twin developer product**. The gifter buys the product; the receipt grants the pass benefit to the target. Products are repeatable, which is exactly what gifting needs.

Cash packs are already products, so **one id serves both** the self-buy and the gift — only the recorded recipient differs.

Ids live in `ReplicatedStorage.Modules.Config.MonetizationConfig`; each shop card carries a `ProductKey` attribute so no controller ever names an asset id. A client that can name its own product id is a client that can gift itself things.

## THE BUG: dedupe against the BUYER, never the recipient

Roblox **re-delivers a receipt until you return `PurchaseGranted`**. The gift intent (who it was for) is single-use and consumed on the first delivery. So on the retry:

1. intent is gone → recipient falls back to the buyer
2. the "already granted" record was stored on the *recipient's* profile → lookup misses
3. **the buyer is handed a free second copy of the thing they just gifted away**

Measured: happened on the first retry, every time. The buyer is the only party always derivable from the receipt itself, so the receipt-id record must live with **them**. Check it *before* resolving the intent.

Other receipt laws:
- **Durable, not in memory.** Granted receipt ids go in the datastore, or a restart mid-purchase double-pays.
- **Never claim an unknown ProductId** — return `NotProcessedYet`, so a mis-set id doesn't eat a real purchase.
- **Never grant blind.** Buyer not in server → `NotProcessedYet`. Target left → fall back to the buyer *and tell them*.
- Test it from a command bar: `MarketplaceService.ProcessReceipt` is **write-only** (you can set it, never read it back), so expose the handler on the service or it ships untested.

## Cross-server / offline delivery: mailbox + doorbell

Two pieces, and the split is the whole design:

- **The mailbox (DataStore `PendingGifts_v1`, key `u<userId>`) is the truth.** Every gift is written here first. If nothing else works, the recipient collects it on their next join.
- **The doorbell (MessagingService) is only a speed-up.** It tells whichever server holds the recipient to go look *now*. Messages are best-effort and can be dropped — a dropped doorbell costs a delay, never the gift.

Claim with `UpdateAsync` returning `{}`, so the mailbox empties **atomically** — that's what stops a double-grant when a doorbell and a join land together. Wait for the recipient's profile before granting or the cash lands nowhere. If an item can't be granted (id removed since it was sent), **put it back** rather than binning something a player paid for.

The target no longer has to be in the server, or online: the buy handler only needs a real userId, and `Players:GetNameFromUserIdAsync` gives the name for the confirmation.

## Robux glyph

`utf8.char(0xE002)` is a real character in Roblox's own font. One label had it typed in and every other price was a bare number, which is why only one button showed the icon. Route every price through one `Price(n)` helper.

## Picker

Limited to players **in this server** — Roblox has no safe way to prompt a purchase for an arbitrary off-server user id, and it's what makes the online/friend flags meaningful. Sort friends first, then alphabetical, so the people you'd actually gift to are on top before you type. Debounce the search ~0.15s and drop stale responses with a token, or a slow earlier search overwrites a newer one. Fetch `GetUserThumbnailAsync` in a `task.spawn` per row — it yields on a web call and a row-per-player would stall the list.

## Also

Every price button in this game is **two** stacked TextLabels: `Title` with a `Double` copy inside it as the shadow. Writing one leaves the other showing the old number. See `stop-the-robbers`.

