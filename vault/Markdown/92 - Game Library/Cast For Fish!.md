# Cast For Fish!  (universeId 10775759810, placeId 131424283721618, link https://www.roblox.com/games/131424283721618)
studied 2026-11-26 | CCU 11,932 (snapshot 2026-11-26-1) / 11,880 (live API) | visits 3,356,268 | likes 93.6% (2,357 up / 162 down) | favourites 183,687 | created 2026-11-10 | updated 2026-11-25T14:05Z | maxPlayers 5 | creator Cmnbltz Studios (group)

Sources for numbers: the snapshot JSON, https://games.roblox.com/v1/games?universeIds=10775759810 and https://games.roblox.com/v1/games/votes?universeIds=10775759810

- **Core loop and INPUT**
1. Throw your fishing line as far as you can (description: "Throw your line as far as you can and see what bites! The further you cast, the luckier you get").
2. Distance sets the zone (20 zones from Shallows to Throne of the Gods); the catch is one of 182 fish in 12 sizes up to INFINITE (1 in 125,000) with Gold/Diamond/Rainbow/Void mutations (description).
3. A catch cutscene exists (pass "Skip Cutscenes" R$149).
4. Place catches in your pond to earn cash every second; fill the Index (description).
5. Train Cast Power, buy baits and rods; server events (Thunderstorms, Auroras, Blood Moons) mutate the fish in your pond (description).
A comment says rebirth exists: "Getting the tidefather for the first rebirth is really hard" (https://www.youtube.com/watch?v=jKg-2HE5_0Y).
Input: the same distance throw, but the reward roll has three layers (zone x size x mutation) plus shared weather events. Aiming not stated.
- **Reward, and the RETURN ENGINE**: Pond income per second, Index completion, server events that mutate fish in your pond (appointment-like, shared but solo-safe), rebirth, Offline Pro pass (R$99, implies offline income).
- **Predecessor / wave, and what is NEW vs copies**: The richest clone: the parent has one roll (distance -> animal); this adds size and mutation rolls and weather events. Created 2026-11-10, 16 days; 11.9k CCU. Wave overview: see `_Wave - For Animals clones.md`.
- **Monetization**: 7 passes: x2 Training Power R$120, x2 Luck R$199, Auto Cast R$149, Skip Cutscenes R$149, x2 Cash R$80, VIP R$149, Offline Pro R$99. Source: https://apis.roblox.com/game-passes/v1/universes/10775759810/game-passes?passView=Full&pageSize=100.
- **Packaging**: Title: plain Cast For Fish! (drops Animals, keeps For). Icon: avatar with an arcing rod line and a cartoon shark. Thumbnail: the parent's arc composition with a three-headed black sea beast labelled "1 IN 5.95T". Description opens with the rhythm "CAST. CATCH. COLLECT." and states concrete numbers (20 zones, 182 fish, 12 sizes). Updated 2026-11-25. Likes 93.6%, favourites 183.7k = 5.5% of visits. Created 2026-11-10, maxPlayers 5.
  - Favourites per visit: 5.47%. Session length (Little's law, PROVISIONAL): 23 min. Basis: visits rose by 3,430 between the snapshot's details fetch and my live pull about 6.77 minutes later; this assumes my machine clock is UTC-6 and the snapshot stamp is UTC (unverified). Second snapshot 2026-11-26-2.json: pending (did not exist when I finished); recompute from it.
- **Why players enjoy it (evidence)**: https://www.youtube.com/watch?v=jKg-2HE5_0Y "EVERY FISH I CAUGHT, the money kept EXPLODING..." 166k views (BemmyBlock) and https://www.youtube.com/watch?v=GEWNnkvWKq8 99.7k views. Top comments: "What is the game name?" (14 likes), "Game name" (10 likes), "game name??" (3 likes): the video titles hide the name so viewers have to search for it (inference). Another creator's viewer wrote "cast for fish is really fun" (https://www.youtube.com/watch?v=6woet8nCC-8).
- **Clips and resources**:
- https://www.youtube.com/watch?v=jKg-2HE5_0Y 166k views
- https://www.youtube.com/watch?v=GEWNnkvWKq8 99.7k views
- https://www.youtube.com/watch?v=AQdNGP1eIkE codes 330 views
- **Verdict for Daniel**: Do NOT build the loop. Best FEEL lesson: one throw resolves into a layered reveal (zone, size, mutation) and the game states its numbers (182 fish, 12 sizes, 1 in 125,000), which gives chase targets; weather events are a shared-timer return engine that still works solo. Reveal can be UI only (no custom animation). Fits Daniel's solo and no-ragdoll rules, but it is still the parent's loop.

Not verified: no gameplay played (not allowed). Thumbnails were viewed via https://thumbnails.roblox.com/v1/games/icons and /multiget/thumbnails. YouTube transcripts failed (none returned, then HTTP 429); Reddit fetch was blocked.
