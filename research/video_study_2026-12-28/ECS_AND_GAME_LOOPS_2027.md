# ECS (`Jecs`) + `ProfileStore` & Breakout Game Loops (2026–2027)

## 1. Modern Server Architecture: `ProfileStore` + `Jecs`
Instead of mixing DataStore tables directly into gameplay loops, separate **Persistence** from **Runtime Simulation**:
1. **Persistence (`ProfileStore`):** Handles async DataStore loading, session-locking, auto-save loops, and `Profile:EndSession()` on leave.
2. **Hydration (On Join):** Once `profile.Data` loads, spawn a `Jecs` entity for the player and map persistent tables into typed components (`Wallet`, `InventoryRef`, `Stats`) via `world:set()`. Use first-class entity relationships (e.g., `Owner(PlayerEntity, ItemEntity)`) for clean inventory/equipment graphs.
3. **Simulation (`Jecs` Systems):** Combat, economy ticks, and buffs query and mutate archetype-packed components in RAM at 60 Hz with zero DataStore coupling.
4. **Serialization (Autosave / Leave):** A lightweight serializer reads dirty `Jecs` components back into `profile.Data` for `ProfileStore` to persist.

---

## 2. Why Modern Breakout Roblox Loops Work (Case Study Matrix)

| Game | Genre / Core Verb | Short Loop (Sec–Min) | Long Loop (Days–Weeks) | Psychological Engine |
|---|---|---|---|---|
| **99 Nights** | Co-op Survival Horror | Scavenge/build by day -> survive escalating night | Hitting the 99-night survival milestone | **Day/Night contrast** (safety vs. dread) + **Milestone anchoring** ("just one more night") |
| **Steal a Brainrot** | PvP Autonomous Collector | Buy meme units -> collect passive cash -> raid/defend | Completing rare un-stealable vault collection | **Weaponized social friction** (theft alerts + slow carry) + **Revenge loop** + meme RNG |
| **Dead Rails** | Moving-Base Extraction | Shovel coal, shoot waves, loot stops along rail | Reaching end of line / max train upgrades | **MAYA principle** (familiar linear track + gritty Wild West twist) + **Co-op role codependency** |
| **Grow a Garden** | Cozy Idle Stock-Market | Buy seeds -> plant/water -> harvest mutations -> sell | Mutation index completion & wealth leaderboards | **Asynchronous offline growth** (anticipation on return) + **Global timed restock FOMO** |

### Core Design Rules Extracted
- **Emotional Spikes Beat Generic Grinds:** Pair a low-friction core verb with sharp emotional peaks (dread, revenge, co-op clutch, or rare-roll anticipation).
- **Natural Session Truncators & Open Loops:** Day/night cycles, train stops, and offline growth timers create clear "one more beat" hooks and a concrete reason to return tomorrow.
- **Clip-Worthy Social Friction:** Slowed movement while carrying stolen loot, server-wide rare stock drops, and shared co-op roles naturally generate TikTok/Shorts clips without paid marketing.
