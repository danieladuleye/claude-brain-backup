# Start Your Own Country (`New game idea`) — Detailed Build & Systems Summary

**Place:** `New game idea` (`placeId: 95166932374498`, `universeId: 10781274130`)  
**Latest Saved Version:** **Version 146** (51 audited scripts, **0 compile errors**)  
**Target Style & UI Spec:** Pure Scale (`Offset = 0`), Montserrat ExtraBold `Double` drop-shadow typography (`Sibling` ZIndex: black parent + white `Double` child shifted up), `ScaledSize` strokes, white inner strokes at `Transparency = 0.875`, crisp corners (`0, 2` buttons / `0, 4` modals), zero em-dashes or pipes, zero stud overlays on new UI, exact sound IDs from `Tackle Soccer Stars!` & `My Soccer Card Empire`.

---

## 1. Core Gameplay & Economy Loop

### Building Costs, Escalating Sinks & Refunds (`BuildCatalog` + `BuildService` + `BuildController`)
- **Simulation-Balanced Economy Curve** (`BaseIslandTax = $15/s`, Starting Cash = `$500`, **12% copy-cost escalation** per duplicate):
  | Building | Category | Base Price | Base Income | Lv.5 Max Income |
  | --- | --- | --- | --- | --- |
  | `Road` | Roads | `$20` | `$1/s` | `$7/s` |
  | `PineTree` | Decor | `$35` | `$1/s` | `$7/s` |
  | `Streetlamp` (`Lamp`) | Decor | `$45` | `$2/s` | `$15/s` |
  | `Cottage` | Homes | `$75` | `$4/s` | `$30/s` |
  | `Park` (Fountain) | Services | `$180` | `$7/s` | `$52/s` |
  | `WaterTower` | Services | `$320` | `$11/s` | `$82/s` |
  | `Farm` | Workplaces | `$520` | `$16/s` | `$119/s` |
  | `Townhouse` | Homes | `$950` | `$26/s` | `$193/s` |
  | `Bakery` | Workplaces | `$1,800` | `$44/s` | `$326/s` |
  | `WindTurbine` | Services | `$3,400` | `$75/s` | `$556/s` |
  | `Clinic` | Services | `$6,800` | `$135/s` | `$1,001/s` |
  | `Bank` (Grand Bank) | Workplaces | `$16,000` | `$280/s` | `$2,076/s` |
- **Live Price Badges on Build Cards:** Every card in `BuildDock` shows its live escalating price (green when affordable, red when saving up).
- **Server-Validated Refunds:** Deleting a building refunds **100%** within 60 seconds of placement, or **70%** after 60 seconds.
- **Lv. 1–5 Building Upgrades:** Every income building (`Income >= $4/s`) gets a `ProximityPrompt` (`E` / tap) to upgrade up to Lv. 5 (`2.1x` cost scaling, `+65%` income per level, 4-layer `VfxLibrary.EmitUpgradeBurst`, `GlowUp` SFX, live billboard update).

### Passive Tax & Stacked Multipliers (`EconomyService` + `WeatherService`)
- Pays `TaxPerSecond * 3` into `player:GetAttribute("Cash")` every 3 seconds, driving `CashController`'s rolling counter, `+$n` popups, and `CashGain` SFX.
- **Live Stacked Multiplier Formula:**
  `TaxPerSecond = BaseTaxPerSecond * WeatherMult * BoostMult * MutationBonus * LawMult * CountryLevelMult * MoodMult`

### Floating Cash Icon Drops (`CoinDropService` + `CoinDropController`)
- Placed income buildings periodically pop out an **invisible carrier part** holding a crisp **`BillboardGui`** with your exact HUD Cash Icon (`rbxassetid://79959892011850`) + rocking animation + MSCE green-yellow `+$n` label.
- Walking within 14 studs magnetically pulls the drop into the player with a shrink-in animation, star sparkle burst, rising pitch combo chime, and server-validated cash payout.

### Laws System (`LawConfig` + `LawService`)
- 5 playable laws with real Tax & Mood tradeoffs and instant visual obedience from every mini-citizen:
  - `Hop` (`+20% Tax, -5 Mood`), `TallHats` (`+15 Mood, -5% Tax`), `SpeedRun` (`+35% Tax, -12 Mood`), `DanceDay` (`+25 Mood, -10% Tax`), `GoldRush` (`+25% Tax, +10 Mood`).
- Replicated via `ReplicatedStorage.LawState` + `PassLawRequest` RemoteEvent + `/law <id>` chat command.

### Country Progression, Onboarding Goals & Playtime Rewards
- **`CountryProgressService`:** Live Population, Jobs, Mood (0–100, `0.75x–1.35x` tax), and Country Rank (`1 Camp` → `2 Village` → `3 Town` → `4 City` → `5 Kingdom` → `6 Empire`, `1.0x–2.5x` tax) with level-up global banner celebration.
- **`OnboardingRewardService` + `OnboardingController`:** Clean pure-Scale top-center goal pill guiding new players through 5 quick steps (`Cottage` → `Road` → `Farm/Bakery` → `Lv.2 Upgrade` → `Village Rank`) with server cash rewards and auto-hide on completion.
- **`PlaytimeRewardsService` + `PlaytimeController`:** 8 escalating session milestones (1m–60m) awarding Cash + Boosts and driving the live `!` badge on `HUD.Right.Rewards`.
- **`DataService`:** Safe `pcall`-guarded `DataStoreService` persistence for `Cash` and `PlacedBuildings` (position, rotation, mutations) on join/leave, 60s auto-save, and `BindToClose`.

---

## 2. Living Town, World Ambience & Pro VFX

### Living Mini-Citizens & Stylized Road Cars (`CitizenController`)
- Placing `Cottage` / `Townhouse` homes spawns stylized ~2.1-stud mini-citizens (client-side anchored rigs, zero Humanoid overhead, capped at 24) who walk between homes, workplaces, parks, and roads — and **visibly obey every active Law** (hopping, giant top hats, 2.25x sprinting, spinning dance party, golden shimmer).
- Placing 2+ `Road` tiles spawns stylized mini-cars cruising along connected roads with headlights that turn on automatically at night/storms.
- **Interactive Boops:** Click/tap any mini-citizen for a comical 720° spin-jump + Montserrat speech bubble; click/tap any mini-car for a honk + 2.5x turbo boost.

### Auto-Connecting Driveways & Road Intersections (`WorldAmbienceController`)
- Placing any building beside a `Road` stretches a matching sidewalk apron + driveway/walkway (`Back.Out`, 0.28s) cleanly into the road edge.
- Placing `Road` tiles orthogonally side-by-side seamlessly bridges their asphalt and yellow center dashes.
- **Ambient Details:** Spinning `WindTurbine` blades reacting to storm wind, cozy glowing yellow windows & `Streetlamp`s at night/storms, animated `Grid8x8` chimney smoke, and 2-layer fountain jets + surface ripples.

### Pro Multi-Layer VFX Architecture (`VfxLibrary` + `VfxTextures` + `WeatherController`)
- Audited `Slime RNG` and `Tackle Soccer Stars!` emitters and rebuilt VFX around 4 core rules:
  1. **`LightInfluence = 0`** on every emitter (clean saturated colors & unlocked `Brightness`).
  2. **Proper `FlipbookLayout` + `OneShot`** on verified sprite sheets (`18869359075` `Grid8x8` curling smoke, `13818306392` `Grid4x4` fire, `121906725244716` `Grid8x8` shockwave).
  3. **Snappy `Drag` deceleration (`2.5–8.0`)** and ease-out `Size`/`Transparency` curves.
  4. **Multi-layer `ZOffset` stacking** (`-1` flat ground ring → `0` flipbook body → `1` braking `VelocityParallel` sparks → `2` hero accents).
- **Seasonal Weathers:** `Sunny`, `GoldenHour` (3-layer glowing sunset orb, zero black-box halo, sun rays, amber motes), `Rainy` (true vertical rain streaks, storm clouds, flat `VelocityPerpendicular` puddle rings locked to `Y = 2.06`, 3D lightning), `Snowy` (turns island grass snowy white, **freezes infinite ocean into walkable slippery `Enum.Material.Ice`**, soft round falling snowflakes, frost mist), `Nightfall` (starry sky, fireflies, glowing town windows).
- **Rare Events & Admin Abuse Weathers:** `BloodMoon`, `CosmicStorm` (Aurora Borealis beams + animated `Grid4x4` flaming meteors + `Grid8x8` shockwaves), `Tornado` (wandering 3D funnel + `Grid8x8` dust vortex), `RainbowParty` (admin disco spotlights + stars).
- **6 Original Non-Blinding Building Mutations (`MutationConfig`):** `Gilded` (2x), `Overclocked` (3x), `Sakura` (3.5x), `Glacier` (4x), `Solar` (5x), `Monarch` (8x) — each with a flat ground aura ring + bespoke multi-layer VFX.

---

## 3. UI, Audio, Loading Screen & Performance

- **Exact `My Soccer Card Empire` Building Income Billboards (`BillboardStyle`):** Bottom-aligned Montserrat ExtraBold `Double` shadow + MSCE green-yellow `CashGradient`, positioned using true highest solid roof vertex `maxY` + `StudsOffsetWorldSpace = (0, H*0.5 + 0.75, 0)` so billboards never clip into sloped roofs.
- **Redesigned Admin Panel (`HUD.Main.Admin`) & Toggle (`HUD.Right.Admin`):**
  - Visible in Edit mode with the exact **Admin Hammer icon** (`rbxassetid://125972997491505`); hidden at runtime only for non-admins.
  - Built in Daniel's exact 3D bottom-lip `Fraso` button style with 4 tabs: **Weathers**, **Mutations**, **Boosts & Cash**, and **Fun & Eggs**, wired to `AdminAbuseRemote`.
- **Boosts Bar (`HUD.BoostsBar` + `BoostController`):** Bottom-right corner, tight `0.012` padding, `UIAspectRatioConstraint = 0.78`, animated hover/tap tooltip.
- **Verified Audio (`ReplicatedStorage.Modules.Sfx` + `ButtonController`):** Restored exact `Tackle Soccer Stars!` / `My Soccer Card Empire` sound IDs; wired automatic Hover (`Tick`), Click (`Tap`), Close (`Close`), and Upgrade (`GlowUp`) sounds across all buttons.
- **Custom `ReplicatedFirst.LoadingScreen`:** `CanvasGroup` single-property fade, curated `PreloadAsync` (HUD icons & VFX textures only), neon-green progress bar, tips, 2.2s Skip button, and 10s timeout safeguard.
- **Performance Suite (`PerformanceController` + `ServerOptimizationService`):** Distance-based VFX & Light culling (`120` studs desktop / `65` studs mobile), rolling FPS adaptive rate throttling (`< 36 FPS`), `LowGraphics` attribute API, `CanTouch = false` / tiny shadow stripping, and `MeshPart.RenderFidelity = Performance`.
- **Official Roblox `AnalyticsService` (`AnalyticsTracker`):** `LogOnboardingFunnelStepEvent` + `LogEconomyEvent` (Sources & Sinks) wired across placement, upgrades, refunds, passive tax, cash drops, onboarding goals, and Easter eggs.

---

## 4. Easter Eggs & Admin Commands (`@yo_aduns`)

- **Playable Easter Eggs (`EasterEggService` + `EasterEggController`):**
  - **Golden Treasure Yacht** cruises past the island (first at 18s, then every 2.5m) — click to boop for `+$250` + star burst.
  - **Shoreline Mystery Message Bottles** wash up on the island edge (first at 10s, then every 55s) — click or press `E` for funny notes, cash, Luck 2x, or summoning the yacht.
  - **Tiny Citizen (`tiny`) / Giant Ruler (`giant`) / Normal (`normal`)** chat size toggles.
  - **Shooting Star Wishes** (press `F` when a shooting star streaks across the sky for `+$400` + 60s Luck 2x).
  - **Secret Chat Phrases:** `quack`, `boing` (20s super bounce), `disco` (15s rainbow highlight), `wish`.
  - **10-Jump Trampoline Ruler** (golden foot trail + `+$150`) & **Edge-of-the-World Heroic Ocean Vault** (`> 155` studs out launches you back + `+$250`).
- **Admin Chat Commands:** `/addcash`, `/subcash`, `/setcash`, `/tax`, `/weather <id>`, `/boost <id> <mult> <sec>`, `/mutate <id>`, `/law <id>`, `/resetbuilds` (`/clearbuilds`), `/duck`, `/star`, `/tiny`, `/giant`, `/normal`, `/announce`, `/adminhelp`.

---

## 5. Clean Script Inventory (51 Total — 0 Compile Errors)
- **`ServerScriptService`:** `Main`, `AnalyticsTracker`, `BuildService`, `EconomyService`, `BoostService`, `LawService`, `CountryProgressService`, `WeatherService`, `MutationService`, `CoinDropService`, `PlaytimeRewardsService`, `OnboardingRewardService`, `EasterEggService`, `ServerOptimizationService`, `DataService`, `AdminService`.
- **`StarterPlayerScripts`:** `ClientMain` + 16 Controllers (`ButtonController`, `CashController`, `NotificationController`, `UIController`, `WeatherController`, `BoostController`, `WorldAmbienceController`, `PlaytimeController`, `OnboardingController`, `CitizenController`, `EasterEggController`, `CoinDropController`, `PerformanceController`, `AdminController`, `WaterController`, `BuildController`).
- **`ReplicatedStorage.Modules`:** `Format`, `Sfx`, `ButtonAnimator`, `Motion`, `BuildCatalog`, `BuildJuice`, `BillboardStyle`, `VfxTextures`, `VfxLibrary`, `WaterVfxTextures`, `WeatherConfig`, `MutationConfig`, `BoostConfig`, `LawConfig`, `PlaytimeRewardsConfig`.
- **`ReplicatedFirst`:** `LoadingScreen`.
- **Intentionally Left Clean for Hand Design:** `HUD.Main.{Shop, Rewards, Settings, Laws, Land}.Inside` (minimal templates ready for your custom layouts).
