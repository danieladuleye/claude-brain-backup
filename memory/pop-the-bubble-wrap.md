---
name: pop-the-bubble-wrap
description: "Pop the Bubble Wrap, the incremental prototype built 2026-11-15 in an unsaved Place1 while Daniel showered: layout, asset ids, what's verified and what isn't."
metadata:
  node_type: memory
  type: project
  originSessionId: 3c4c5e79-0dd2-4630-bf86-ab2cdcbffea2
  modified: 2026-11-15T20:23:27.377Z
---

Built 2026-11-15 after the long chart study ([[chart-study-2026-11-15]]). Daniel agreed on the incremental lane and said "make the prototype juicy, dopamine, bouncy... perfection" while away. I picked the concept myself ([[be-the-captain]]): a bubble wrap popping incremental. Lane check: only bubble-wrap obbies exist, all under 25 CCU. **Not approved as the game yet; it's a prototype for him to judge.**

**Place:** the Studio window titled Place1, PlaceId 0 (unsaved, unpublished). Backup: `Documents\Assets\01 Projects\PopTheBubbleWrap\PopPrototype_v1.rbxm`, sources in `...\PopTheBubbleWrap\src`, art in `...\art`.

**Layout:** `Workspace.Map` (cardboard box: Floor, walls, tape, Spawn), `Workspace.Zones.Zone1-3` (Sheet plus `Bubbles` parts with a SpecialMesh sphere and an Index attribute, Gate with ProximityPrompt `Unlock` and BillboardGui `Sign`), `Workspace.FX.Burst` (emitters Puff, Flakes, Gold, Rainbow), `ReplicatedStorage.Pop` (Config, Remotes), `ServerScriptService.Pop` (PopServer, Data), `StarterPlayerScripts.PopClient` (Hud, Sfx), `StarterGui.GUI` built from Card Empire's RCStyleReference (kept in `ServerStorage.EmpireRef`), `SoundService.PopSounds`. Card Empire lighting applied; the default baseplate is in `ServerStorage.Old_Default`.

**Zones:** Small (3-stud bubbles, value 1), Big (6, value 12, 2.5K), Giant (11, value 150, 60K). Config holds the grid numbers that the bake used; `Config.BubblePosition` matched every baked part with zero error.

**Loop:** walk on bubbles to pop them, jump-land for a 2.2x ground pound, tap/click/drag (R2 on console) to pop at range. The client pops instantly and batches to the server every 0.08s. The server validates (zone owned, refill time, flat distance, 140 pops/s cap), pays zone value x rarity x Pop Value x combo (1 + combo/100, cap 3x), and rolls each refill's rarity (Golden x10 at 1/45, Rainbow x100 at 1/500, times luck). Upgrades: Power, Value, Refill, Luck (cost = base x growth^level). Tutorial has 5 hint steps. Owner `!reset` and `!tutorial` are in ([[owner-dev-commands]]). DataStore `PopTheBubbleWrap_v1`, in memory only while PlaceId is 0.

**Assets:** MaterialVariants WrapCardboard (image 127893765265083) and WrapPlywood (120569164788903); bubble icon image 127056606721377. Pop sounds are Creator Store uploads 119697580657161, 126269603852501 and 138141619924726; they load in Studio, but non-Roblox audio may not play live. Swap them if they go silent.

**Verified:** all six scripts compile in Studio, luau-lsp is clean apart from require resolution, every GUI/FX/sound path the client indexes exists, and the grid math matches the bake. **NOT verified:** any runtime behaviour. No playtest was run (needs Daniel's go), and the GUI was never seen on screen because Studio was minimized, so layout, feel and pacing are untested. Known risk: a touch drag both rotates the camera and pops.

**Push trick that worked:** serve the src folder with `python -m http.server 8765 --bind 127.0.0.1`, then in execute_luau use `HttpService:GetAsync("http://127.0.0.1:8765/File.luau")` and `ScriptEditorService:UpdateSourceAsync`. This avoids pasting long sources.

**REJECTED by Daniel the same day:** "wack like buns, already been done, popping isn't realistic or satisfying, these types of games are basically dead, +1 Speed Keyboard Escape is dying off." Keep the place only as a parts bin.
