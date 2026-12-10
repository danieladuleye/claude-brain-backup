---
tags: [roblox, card-shop, audit, economy, performance]
status: done in Edit; two playtests run (solo, Daniel's save)
reviewed: 2026-11-06
---

# My Soccer Card Empire: economy, performance and boot audit

Place 118739277643069. Claude, 2026-11-06. Evidence is labelled: **[static]** read from code, **[measured]** seen in a playtest, **[model]** from the progression model (scratchpad `econ.py`, built from the real PackCards numbers).

## Boot
- [measured] Solo playtest boots clean:
  - no script errors and no "Infinite yield" warnings
  - DataLoaded, UIReady and LoadingScreenFinished all true
- [static] 122 live scripts were type-checked with luau-lsp against a generated sourcemap:
  - no unknown globals and no broken requires
  - one dead branch in TutorialKit (`step.Manual and nil or advance` always passed `advance`); fixed
- [static] LoadingScreen reads a global `enabled` that doesn't exist, so the default backpack stays hidden. That's harmless because the game uses its own hotbar. Left alone.
- [measured] The two leftover warnings don't come from the game:
  - `203785492` fires in edit mode as soon as a Studio plugin loads
  - `81504106` has no reference anywhere in the place, so it's most likely a friend's avatar item on an NPC

## Economy
- [model] An active player clears the ground-floor ladder (Champion Deliveries, 3M) in roughly 40 minutes.
  - The first purchases cost 20 to 70 seconds of income, which matches the KaLB first-minute law.
  - Silver is the big jump: about 5x income.
- [static then measured] **The till was the hard cap on income.**
  - The hired cashier took 1.4 + 1.1 per item + 1.8 seconds per customer, so one checkout.
  - Measured with Cashier2: about 3.7 seconds per sale while customers could arrive every 1.8 seconds.
  - So the Greeter (30k), the signs, the **Promoter pass** and the **Customer Rush product** only made a longer queue; sales didn't go up. Those last two are paid products, so this was also a fairness problem.
  - **Fix:** the cashier hurries when there's a line (`pace /= 1 + 0.3 * (queue - 1)`, so up to 1.9x at a full queue of 4).
  - [measured] After the fix: 3.2 seconds per sale, and the queue now drains to 1 between waves. Traffic is the limit again, so traffic upgrades and passes pay.
- [static] Floors and locations (`Franchise`) are permanent +10% sale bonuses, not a reset, so the prestige-pacing law doesn't apply. Left as is.
- [static] **Content ends** after location 2 (MaxLocations = 2) and its top floor. Rough total for a non-paying player is a few hours. That's a LAST risk for updates, not a bug.
- [static] Offline earnings are bounded by what's on the shelves (one slot sold per 90 seconds). They can't run away.
- [static] Mutated packs always profit: bought at 1 + (P - 1) / 2, sold at 1.5 x P. That's intended jackpot behaviour.

## Security and persistence
- [static] ProcessReceipt dedupes by purchase id, keeps receipts in the save, never grants unknown products, and returns NotProcessedYet when the buyer has no data.
- [static] Admin, chat-command and dev commands are locked to the owner id.
- [static] Grading and haggling are timed on the server, and the client's distance is ignored. Checkout steps are validated on the server.
- [static] Saves use a session lock, autosave every 60 seconds, BindToClose, and a SaveBroken guard on big purchases.

## Performance
- [measured] Server Luau stays under 1% (customers, doors and pathing).
- [measured] Client: the hottest game script was the new CarClient, at 124 ms per 5 seconds.
  - Now it does one `BulkMoveTo` per car instead of `PivotTo`, and skips cars more than 450 studs from the camera: 62 ms per 5 seconds.
- [static] ConveyorClient resized and moved every pack on every plot each frame. Packs more than 250 studs from the camera are now skipped.
- [static] ShopClient walked every shelf prompt on the map every frame. Throttled to 10 Hz.
- Place weight: Workspace 10.2k instances, ServerStorage 13.6k (almost all backups), StarterGui 7.3k.

## Still open
- Badge ids are 0: create the 9 badges (see the Codex image brief), then paste the ids.
- Content beyond location 2 for retention.
- The till test filled Daniel's test shelves with Diamond packs during the playtest, so his save has about 2.7M more cash than before.
