---
tags: [roblox, research, card-shop]
status: community-observation
verified: 2026-11-01
---

# Card shop sim loop research and release systems

Label: Community observation. Reviews and guide pages, not telemetry. Several results were low-quality mirrors, so only the repeated claims are kept.

## What reviews of TCG Card Shop Simulator say

- The hook is the balance between stocking and checking out, plus the gamble of a pack ([GosuGamers](https://www.gosugamers.net/entertainment/news/79177-review-tcg-card-shop-simulator-is-easy-to-get-into-and-dangerously-hard-to-put-down), [The Xbox Hub](https://www.thexboxhub.com/tcg-card-shop-simulator-review/)).
- Repeated complaints: a slow start, expensive slow licences in the middle, repetition late on ([CGMagazine](https://www.cgmagonline.com/review/game/tcg-card-shop-simulator-pc/), [GameSpew](https://www.gamespew.com/2026/09/tcg-card-shop-simulator-review/)).
- Roblox rivals exist: TCG Card Shop Simulator, Card Shop Friends, My Card Shop. All lean on codes ([Destructoid](https://www.destructoid.com/tcg-card-shop-codes/), [Pro Game Guides](https://progameguides.com/roblox/tcg-card-shop-codes/)). No CCU data was found, so check the charts before any launch decision.

## What that changed in our build (place: Place1 card shop)

Design responses, untested with real players:

- Slow start: first pad at $400, roughly a minute or two of selling by estimate.
- Grind: visible next-goal bar read off the pads, cheapest first.
- Repetition: rush hour, collectors paying double, perfect-sale tip streak, pity counter and a rare perfect pack, Index rows that pay a permanent bonus, and a reset that keeps the shop.

## Confirmed in a Studio playtest

- A `BindableEvent` deep-copies any table it fires. A "data loaded" signal that passes the profile gives listeners a copy, so their edits never reach the save, and nothing errors. Listeners must fetch the live table by player. Found with a save round trip that read the DataStore back.

- `AnalyticsService:LogOnboardingFunnelStepEvent` is the current onboarding call, per the engine docs read 2026-11-01.
- A BillboardGui sized in studs fills the screen when the camera ends up beside it. Sizing in pixels fixes it for labels that must always read.
- Stock saved into the player data instead of refunded on leave removes a quiet exploit: refunding sealed stock at its sale price paid out 1.5x for rejoining.
