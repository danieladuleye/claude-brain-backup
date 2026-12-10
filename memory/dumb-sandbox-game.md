---
name: dumb-sandbox-game
description: "\"[EMOTES!]a dumb sandbox game — full architecture after the July 2026 de-AI rewrite (services/controllers layout, where everything lives)"
metadata: 
  node_type: memory
  type: project
  originSessionId: 9476beaf-a32e-4841-aa02-f3f646fd6567
---

Roblox place "[EMOTES!]a dumb sandbox game" (placeId 83018231757816). Fully restructured on 2026-07-09: all logic in ModuleScripts, humanized code style per [[human-code-style]].

**Architecture:**
- `ServerScriptService/Main` (Script) boots everything in `Services/` — each service is a ModuleScript with `.init()`: RagdollService, TrafficService, AIFriendService (+AIDialogue), PlayerStatsService, GamepassService, WelcomeBadgeService, GroupTagService, BlockPlacementService, NukeService, RainbowPartsService.
- `StarterPlayerScripts/ClientMain` boots `Controllers/`: ButtonEffectsController (boots first — others register button actions on it via `bindAction`), RagdollController, FirstPersonController, TeleportController, MusicController, TopbarController, AIChatController, EmotesController, NotificationsController, NukeEffectsController, GamepassButtonsController.
- `ReplicatedStorage`: `Remotes/` (all RemoteEvents, static), `Packages/` (VoxBreaker, Icon/TopbarPlus), `Modules/` (GameConfig = all IDs, PlacementValidator, PortalPrompts), `Assets/` (Rig, Block, Vehicles).
- Cross-system calls go through module requires (tools require SSS services directly) — no `_G`, no BindableEvents-in-PlayerGui.
- Tool scripts (PlantBomb, RocketLauncher Server/Rocket, BlockPlacer placeclient) stay inside their Tools but require the services.
- All persistent ScreenGuis have ResetOnSpawn=false (controllers grab refs once).
- `ServerStorage/SaveforLater` = parked content ("Rather" portal minigame, slowMo); it expects ReplicatedStorage.Modules/Remotes/Highlight names — don't move those.
- AI friend NPC chats via external endpoint https://thug-beta.vercel.app/api/chat.
- NukeService owns MarketplaceService.ProcessReceipt — if another dev product is added, receipt routing must be centralized.
