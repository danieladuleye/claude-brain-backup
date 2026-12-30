# Drop-In Strict Luau Templates (`templates/luau/`)

Production-ready, `--!strict` Luau building blocks designed for Rojo + Wally + Rokit projects.

| Module | Context | Purpose |
|---|---|---|
| `BufferNet.luau` | Shared / Server | Binary `buffer` packet packers/unpackers with NaN/Inf/length guards + per-player token-bucket rate limiter |
| `DataStoreSessionLock.luau` | Server | `UpdateAsync` session locking, `DataLoaded` attribute guard, exponential backoff retry, autosave, and `BindToClose` flush |
| `ParallelActorWorker.luau` | Actor (Server/Client) | `--!native` + `--!optimize 2` `BindToMessageParallel` pattern with `task.synchronize()` before DataModel writes |
| `HitboxShapecast.luau` | Client + Server | `workspace:Spherecast` melee sweep (start outside capsule) + ping-capped server reach validation |
| `PityAndLootTable.luau` | Server | Policy-compliant weighted RNG + hard pity counter + `PolicyService` `ArePaidRandomItemsRestricted` check |
| `SocialInviteAndBoost.luau` | Client + Server | `SocialService:PromptGameInvite` wrapper + capped friend-in-server multiplier |
| `StateMachine.luau` | Shared | Typed Finite State Machine (`enter` / `step` / `exit`) for combat states and simple AI |
| `ComboAndTelegraph.luau` | Shared / Client | Decaying Combo Meter tracker + readable ground-ring `DangerTelegraph` |
| `JuiceService.luau` | Client | Quadratic Trauma camera shake (`T^2 * math.noise`), non-blocking `Animator` hitstop, FOV kick, and squash & stretch |
| `SpringModule.luau` | Client / Shared | Damped harmonic spring solver (sub-stepped at `<= 0.05s`) for recoil, UI bounce, and pet follow |
| `ProceduralIKFootPlant.luau` | Client | R15 `IKControl` + slope-normal raycasting for ground-adapting foot placement |
| `ClientVFXPool.luau` | Client | Zero-GC `ParticleEmitter` object pool with cap protection |
| `AudioGraphHelper.luau` | Client / Shared | Modern `AudioPlayer -> AudioFader -> AudioEmitter` `Wire` rig + `AcousticSimulationEnabled` + pitch jitter |
| `UnifiedLightingPreset.luau` | Client / Shared | `Lighting.LightingStyle` (`Soft` / `Realistic`) + `Atmosphere` + ACES `ColorGradingEffect` presets |
| `UIScaleButtonJuice.luau` | Client | Crisp vector `UIScale` hover/press juice (avoids `CanvasGroup` mobile blur) honoring `ReducedMotionEnabled` |
| `StyleSheetTheme.luau` | Client / Shared | Programmatic `StyleSheet` + `StyleRule` + `@PreferredInputGamepad` `StyleQuery` setup |
| `SecureTradeEscrow.luau` | Server | 2-phase trade escrow with 3s anti-bait-and-switch cooldown and double-commit guard |
| `HapticAndMobileZone.luau` | Client | `HapticService` vibration pulse + `PreferredInput` mobile/gamepad detector |
| `MatchmakingQueueMemory.luau` | Server | `MemoryStoreService` SortedMap cross-server queue + `TeleportAsync` party transfer |
