# Universal ReplicatedStorage SharedModules Kit (2026-12-29)

Standalone, zero-dependency `--!strict` Luau module library designed for drop-in reuse inside `ReplicatedStorage/SharedModules` across all of Daniel's Roblox games.

- **Dedicated Private Repository:** `https://github.com/danieladuleye/roblox-shared-modules`
- **Drag-and-Drop Roblox Model:** `dist/SharedModules.rbxm` (compiled with `rojo 7.8.1`, `24.3 KB`)
- **Designed to complement (zero overlap with):** the 39 low-level modules already in `danieladuleye/studio-plugins/mv/Library` (`Signal`, `Trove`, `Promise`, `Net`, `SaveData`, `Spring`, `Zone`, `Hitbox`, `Ragdoll`, etc.).

## 12 Modules Included (`src/SharedModules/`)

1. `DailyRewardsKit.luau` (Shared/Server): 7/14-day streak calendar, UTC rollover, grace days, streak wrap/reset, `HH:MM:SS` countdown.
2. `QuestAndMissionKit.luau` (Shared/Server): Daily/Weekly/Career mission ledger, target filtering, clamped progress, claim-once guard, UTC category refresh.
3. `CodeRedemptionKit.luau` (Shared/Server): Case-insensitive promo/LiveOps code registry, start/expiry UTC windows, minimum account-age gate, single-use ledger, built-in rate limiter.
4. `UpgradeTreeKit.luau` (Shared Pure): Closed-form O(1) geometric/linear upgrade cost curves, instant `x1 / x10 / MAX` bulk-buy solver, prestige multipliers.
5. `ComboAndHitStreakKit.luau` (Shared Pure): Decay-window combo/hype engine (`1.0x -> 3.0x`), anti-spam hit floor, tier-change signals, best-streak tracking.
6. `LiveEventSchedulerKit.luau` (Shared/Server): Deterministic UTC global event schedule synced across all servers via Unix time + timed boost stacker and expiry pruner.
7. `SettingsAndAccessibilityKit.luau` (Shared/Server): Sanitized player settings (`SoundMuted`, `MusicVolume`, `SfxVolume`, `ReducedMotion`, `ShowDamageNumbers`, `HideOtherEffects`, `AllowTradeRequests`) mirrored onto `Player` Attributes.
8. `AnalyticsFunnelKit.luau` (Server): Safe `AnalyticsService` wrapper (`OnboardingFunnel`, `FunnelStep`, `Economy`, `CustomEvent`) with automatic per-player step deduplication and Studio-safe `pcall`.
9. `BadgeAndMilestoneKit.luau` (Server): Throttled `BadgeService` awarder with in-memory ownership cache, duplicate suppression, milestone auto-awarding, and unpublished-place safety.
10. `DeviceAndInputBadgeKit.luau` (Client): Live `PC` / `Touch` / `Gamepad` detector, automatic PlayStation/Xbox/Keyboard glyph helper, and one-line cross-platform `ContextActionService` binder.
11. `CameraJuiceKit.luau` (Client): Trauma-squared damped camera shake and FOV impact punch that auto-yields to `Scriptable` cutscenes and respects `ReducedMotion`.
12. `NotificationBannerKit.luau` (Client): Non-overlapping Toast Stack (max 3), restrained Top Global Banner, and 3D Floating World Popups (`Scale` UDim2, `TextScaled`, `ScaledSize` strokes, Fira Sans Heavy, zero stud textures).

## Verification Status
- `lune run tests/run_tests.luau`: **7/7 automated unit test suites passing** (normal flows, UTC rollover boundaries, NaN/malformed inputs, cap enforcement, spam/rate limiting, boost stacking).
- `selene src/SharedModules` (`std = "roblox"`): **0 errors, 0 warnings, 0 parse errors**.
- `stylua --check src tests`: **Passed**.
- `rojo build default.project.json -o dist/SharedModules.rbxm`: **Built cleanly (24,258 bytes)**.
- Engine-service wrappers (`AnalyticsFunnelKit`, `BadgeAndMilestoneKit`, `DeviceAndInputBadgeKit`, `CameraJuiceKit`, `NotificationBannerKit`) have not been live-playtested inside Roblox Studio yet.
