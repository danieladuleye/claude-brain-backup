---
name: steal-monetization
description: "Steal's monetization structure — 5 passes, 12 dev products, the in-world purchase rail, and the PTL patterns worth copying vs avoiding"
metadata: 
  node_type: memory
  type: project
  originSessionId: 09e71787-47a3-4d60-928d-8902da44721f
  modified: 2026-07-31T14:57:23.976Z
---

Monetization for **Steal** ([[steal-game]]), designed against a full teardown of **Protect The Loot** (`place:103537180609971` — note `103237268662120` is NOT connected to the MCP bridge; PTL is the descendant of that project, its DataStore is still named `MyEvilLair_PlayerData_v1`).

**EVERY ID IS STILL `0`.** Nothing earns until the SKUs are created on the Creator Dashboard and pasted into `ShopConfig`. `ShopService` warns at every boot. That step is ~30 minutes and blocks all revenue.

**Five passes** (VIP hero card + a 2×2 grid): VIP 399 (income ×1.25, luck ×1.15, chat tag) · x2 Cash 199 · Auto Collect 149 · Lucky 249 · Bigger Vault 299. Steal's multipliers are **multiplicative** (`total *= pass[stat]`), unlike PTL's additive stack — so VIP + x2 Cash is ×2.5, not ×2.25. Only `income`, `luck` and `AutoCollect` were wired before; every other stat already has a located `UpgradeService.Value(player, "<stat>")` call to append a `* ShopService.Multiplier(...)` to.

**Twelve products**: 4 bundles, 4 cash tiles, and **4 in-world actions** — `RecoverLoot`, `RaidPlayer`, `MaxSpeed`, `InstantRoll` — dispatched through `ShopService.ActionHandlers[kind]`. Every handler returns `false` when it cannot actually do the thing (already maxed, nothing to recover), and `ProcessReceipt` turns that into `NotProcessedYet`, so nobody is charged for an action that did not happen.

**The in-world purchase rail, copied from PTL:** the server detects the trigger, stashes *what* the purchase applies to server-side, then fires `Remotes.PromptProduct` carrying **only the product id**; the client's sole job is `PromptProductPurchase`. The client can never name the target. `ShopService.PromptAction(player, key)` is the one entry point — pads and prompts never know a product id.

**Copy from PTL:** one config with a reverse index keyed by product id + one `ProcessReceipt` dispatching on `.Type`; the server owning the price ladder (client asks "what should I prompt?", never picks a tier); cross-system grants via a `_G` API table to dodge require cycles; time-bucket-seeded stock (`Random.new(floor(os.time()/300))`) so server-hopping cannot reroll — that is what makes a paid refresh worth buying; absolute epoch deadlines over the wire with client-side `MM:SS` formatting.

**Do NOT copy — four real defects in PTL:**
- **No `PurchaseId` ledger anywhere.** `receiptInfo.PurchaseId` is never referenced in the whole place; idempotency leans on self-disarming grant paths, and cash/stock/daily products have no dedupe at all. Steal already does this correctly.
- **Prices are invisible on every world purchase.** All four of PTL's world/gameplay products show no price before Roblox's modal opens — you press F on a chest expecting to open it and get a 49 R$ window. On a kids' title that is the worst habit in the codebase. Steal's `ShopController.LabelPrompt` puts the cost on the prompt itself using `utf8.char(0xE002)`, the Robux glyph.
- **Its chest-skip `ExpiresAt` is dead code** (written, never read), and the no-op path returns `true` → charged, given nothing.
- **Decorative badges.** "Limited Time", "SALE -5/-10/-15%", "POPULAR!" are static text with zero logic behind any of them. Steal's editor UI inherited the identical labels — make them true or delete them, they are scarcity/price claims made to children.

**Deliberately different:** no escalating revive (PTL's sharpest mechanic — a rising-price button on a countdown after a loss, sold to a child, is the likeliest source of a complaint); no paid randomiser, so Roblox's Paid Random Items policy never applies; 14 SKUs instead of 55. Also note **PTL has no PvP at all** — raids are solo on your own plot — so Steal's `RaidPlayer` product is new ground for this lineage.

**Still to fix:** `ShopController` writes price text from config rather than `GetProductInfo`, and Regional Pricing is ON by default for passes — the card will show one number and charge another.
