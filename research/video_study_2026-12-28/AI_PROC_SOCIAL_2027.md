# Hybrid Boss AI, Procedural Dungeons & Co-Op Virality (2026–2027)

## 1. Boss & Enemy AI: Hybrid Architecture (FSM/BT + Utility Scoring)
- **Finite State Machine (`templates/luau/StateMachine.luau`):** Best for player combat states (`Idle -> Windup -> Active -> Recovery -> Stunned`) and simple arcade bosses. Avoid pure FSMs for complex multi-phase bosses ($N^2$ transition explosion).
- **Behavior Tree (Macro Phases):** Controls phase transitions (Phase 1 vs. Phase 2 at 50% HP, Enrage, Interrupts).
- **Utility AI (Micro Attack Selection):** Scores each candidate attack from 0.0–1.0 based on range, cooldown, and recent-use penalty so the boss feels organic and reactive instead of looping the same deterministic script.

---

## 2. Procedural Dungeon Generation (Two-Layer Hybrid)
Never run raw Wave Function Collapse (WFC) on an entire dungeon macro-layout—it produces contradictions and unplayable dead ends.
1. **Macro Layer (Mission / Room Graph):** Generate an abstract graph of rooms (`Start -> Combat -> Key -> Locked Door -> Treasure -> Boss`) using graph grammars or BSP. Validate connectivity & key-before-door ordering via BFS/A* *before* spawning any geometry.
2. **Micro Layer (Local WFC / Modular Kits):** Feed the room graph's doorway sockets into local WFC/modular room assembly to dress walls, cover, and props without blocking the path.

---

## 3. Co-Op Virality (`SocialService` + Friend Multipliers)
- **Client Invite Prompt (`templates/luau/SocialInviteAndBoost.luau`):** Always guard `SocialService:CanSendGameInviteAsync(player)` and `PromptGameInvite(player)` in `pcall`. Pair with custom `ExperienceInviteOptions.InviteMessageId` from Creator Dashboard.
- **Server Friend Boost:** Award a capped co-op bonus (e.g., `+10%` per friend in server, capped at `+30%`) and display it clearly in HUD so players actively invite friends without punishing solo play.
