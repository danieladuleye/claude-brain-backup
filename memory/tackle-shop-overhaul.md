---
name: tackle-shop-overhaul
description: "Tackle Soccer Stars monetization pass (2026-11-11): ShopConfig-scaled bundles, Robux packs, pass trials, contextual offers, chase red; plus the two UI laws it surfaced (Workspace billboards take no clicks, SurfaceGui buttons can't be screen-spotlighted)."
metadata:
  node_type: memory
  type: project
  originSessionId: 6e05650b-967a-477c-8eac-3759a79c4a78
  modified: 2026-11-12T04:59:11.713Z
---

Built 2026-11-11 in [[tackle-soccer-stars]] (place 109940126300826, universe 10770729575). Backup: `ServerStorage.Tackle_BeforeShopOverhaul_20261111`.

**Two laws it surfaced**
- A BillboardGui parented in Workspace never receives clicks. Buttons must live in a BillboardGui under PlayerGui with `Adornee` set (the pack Skip button was dead for this reason; now `RS.Game.PackSkipBillboard` cloned per pack by `MonetizationClient.attachPackSkip`).
- A button on a SurfaceGui (even one cloned into PlayerGui) has surface-pixel AbsolutePosition, so TutorialKit `:Button()` spotlights the top-left corner. Use `:World(part)` for those (tutorial step 7, Claim All).

**What exists**
- `RS.Game.Configs.ShopConfig`: one source for card text and delivery. Cash bundles = minutes of `IncomePerSecond` (5m/20m/1h/4h/12h) with old flat amounts as floor; stat bundles = share of current stat. `Catalog.Reward(key, player)` scales to the receiver.
- `Monetization.Offers` (server, DataStore `TackleShopOffers_v1`): one 5-min free trial per pass per player (`TrialEnds<Pass>`, `TrialUsed<Pass>`), 48h Starter Pack window (`StarterOfferEndsAt`), publishes `IncomePerSecond`. `Pass<Name>` is true during a trial; real ownership is `OwnsPass<Name>`.
- Robux packs: PackGolden 3730459947 (R$49), PackLegend 3730459950 (99), PackIcon 3730459953 (199), PackImmortal 3730459956 (399); delivered through the daily pack queue. Passes were unpriced until this day; now on sale at 160/320/200/120/120.
- Clients in `UIControllers`: `ShopClient` (live amounts, timers, trials, all shop motion), `OffersClient` (trial offer after 150s, "keep it?" on trial end, QuickOffer card on Caught/TooWeak, 120s cooldown, never in the strip). Bridges: `PromptMonetizationProduct`, `PromptMonetizationPass`, `ShowPackOdds`.
- `StarterPlayerScripts.ChaseDangerFX`: red edge vignette + heartbeat + FOV kick scaled by nearest chasing guard, red flash on Caught, green on Saved.

**Stress-test law (2026-11-11, cost a restore):** never fire a state-changing remote as a "garbage input" test on a real profile. `Promote` ignores its arguments, so `Promote("x")` promoted Daniel's test account and wiped cash/strength/speed. Fuzz only remotes whose handler you've read, or snapshot attributes first. Restore recipe that worked: `store:ListVersionsAsync("P_"..userId)` + `GetVersionAsync` on `TackleSoccerCards_Studio_V1` to read the pre-change save, then set attributes on the server and `Collection.ApplyPurchase(p, id, {Cash=n})` + `SaveNow`. A prepared-but-unprompted product leaves a 30-min intent lock in `TackleMonetizationIntents_StudioV1` (`I_<userId>_<productId>`): mark it `Used=true` to clear.

**Also from that pass:** buttons cloned from Gift/Buy templates inherit `Active=false` (their scripts switch it on at runtime), so every clone needs `Active=true`. Panels grow on short screens via `fit()` in `MainMenuController` (up to 1.45x, 90% of viewport, only when viewport height < 560). Shop messages go through `TackleNotify`, not SetCore. `eval_server_runtime` shares the game's module VM (ApplyPurchase, Offers, ShopConfig all live), and `LogService:GetLogHistory()` is the reliable error read.

**Later the same day:** Call Weather products (WeatherGold 3730573394 R$29, WeatherDiamond 3730573395 R$49, WeatherBlood 3730573396 R$79, WeatherAurora 3730573399 R$99, WeatherRainbow 3730573402 R$149): server-local, stacks up to 3, 5 min, `callWeather` in `Monetization.Main` mirrors the admin `setWeather`. Promote needs a server token (`Promote("ask")` then `Promote(token)`, 8s, wrong token burns it). Funnels added: `PassTrial` (Offered/Started/Ended/Bought), `ContextOffer` (Shown/Clicked/Bought) via `RS.Game.OfferAnalytics`; customs `RobuxPackBought`, `ServerLuckBought`, `PackSkipBought`, `WeatherCalled`, `StarterPackBought`, `PassBought`, `PromotionReached`. In Studio the Analytics service only bumps `workspace` attributes `TackleFunnel_*` / `TackleEconomy_*`. Caught/TooWeak offer shows only from the 3rd miss per session (vault rule: never sell on a first failure). Vault monetization notes live at `Documents\Assets\Roblox Sauce\Research Libraries\...\04_Growth\01_MONETIZATION_AND_PLAYER_TRUST.md` (Assets is under Documents, not Desktop).

**TextScaled law:** setting `TextWrapped = false` silently turns `TextScaled` off. Never set wrapped false on a scaled label; keep the box one line tall instead. This made every shop second line render at 14px for hours.

**Traps**
- Open Cloud key is only in the User env var; the Studio MCP `manage_monetization` can't see it. Use curl with multipart: POST `developer-products/v2/universes/{u}/developer-products`, PATCH `game-passes/v1/universes/{u}/game-passes/{id}`.
- Prices shown in Studio are regional (80% of default: 49 shows as 40).
- The QuickOffer card must stay clear of Slide/Drop (bottom centre); it sits at (0.1, 0.42) left-centre.
