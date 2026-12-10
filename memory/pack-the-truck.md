---
name: pack-the-truck
description: "Pack the Truck! movers game — lobby place done (teleport kit unpacked), game place not built yet, locked MVP scope"
metadata: 
  node_type: memory
  type: project
  originSessionId: 4c192ed6-e710-4c97-bcbf-b84ada345021
---

Roblox game "the moving experience" (gameId 10488378958). Working title: **Pack the Truck!**

**Concept (locked 2026-07-11):** move furniture out of a house, pack the truck before time runs out, furniture must physically fit and survive a short delivery drive. Carrying must feel good: controlled movement while held, real physics when dropped. MVP = 1 house, 1 truck, 12-15 blocky furniture pieces (different weight/value/shape/fragility), solo + 4-player co-op, grab/carry/rotate/throw, fragile items, truck capacity %, delivery sequence, money + 3-4 upgrades (carry speed, strength, rotation/grip, truck straps), 1-3 star rating. Prototype must answer: is squeezing furniture through doors funny, is packing satisfying, is the delivery tense.

**Structure:** Place2 (placeId 74701832317294) is the LOBBY, not the game place. On 2026-07-11 the "Lobby Teleport System" kit was unpacked there into proper services: Zone + SafeTeleport → ReplicatedStorage.Modules, QueueRemote → ReplicatedStorage.Remotes, QueueServer → ServerScriptService, PartyUi → StarterGui, QueueClient → StarterPlayerScripts, TeleportZones (4 zones + LobbyPos) → workspace. Zones raised +0.4 so floor beams sit on the baseplate; SpawnLocation moved next to LobbyPos. Tested in playtest: enter zone → party → countdown → teleport attempt (HTTP 403 in Studio is normal).

**TODO:** `QueueServer` line 19 `PlaceId = 106820657973810` is still the kit author's placeholder — must be set to the real game place id once the game place exists. The game place itself (house, truck, carry system) is not built yet; a full scaffold was drafted this session but deleted because it was mistakenly put in the lobby place.

Style rules apply: [[human-code-style]], [[ui-scale-only]], [[target-all-platforms]].
