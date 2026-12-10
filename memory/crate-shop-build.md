---
name: crate-shop-build
description: "Split a Slime's weapon-crate reskin: the 4-crate/16-sword build, the PTL numbers it copies, the shard deviation, and the two Studio MCP transfer traps (import_rbxm dead, MeshId unwritable)"
metadata: 
  node_type: memory
  type: project
  originSessionId: cea9891e-80a2-4dd3-9d55-54c7d708b4b0
  modified: 2026-09-03T23:53:23.114Z
---

The food shop became the **crate shop** in [[split-slimes]] on 2026-09-03. Direction and economics are in [[blades-for-bread]] / the reskin doc; this is what actually got built and the traps hit on the way.

**Shape (copied from Protect the Loot, place 103537180609971).** 4 crates x 4 swords, closed pools, odds fixed at **50/28/15/7** in every crate. Prices 2,500 / 15,000 / 120,000 / 900,000; stock 3-7 / 2-5 / 1-3 / 1-2 re-rolled on the same **300s bucket** the food shelf used. Damage bands **deliberately overlap** (45-110, 95-200, 180-380, 350-1500) so a lucky cheap roll beats an unlucky dear one and no crate ever becomes dead content. Price climbs 6-8x per crate while power climbs ~2x — cost outrunning power IS the sink.

**The one deliberate deviation from PTL: duplicates pay SHARDS, not cash.** PTL pays 12,000 cash for a Common dupe out of a 450 crate — a 26x return — so once you own a crate's four swords that crate prints money. That is fine there because crates are a collection mechanic and units/base upgrades are the real sink. Here the crates ARE the sink, so cash dupes would turn the drain into a faucet. Shards buy weapon upgrade levels and nothing else.

**Files:** `SlimeShared.SwordsConfig` + `CratesConfig`, `SlimeServices.CrateService` (server rolls, never the client), `SlimeControllers.CrateController` (cards, crate viewports, drifting odds strip), `SlimeControllers.CrateOpenController` (the world-stage opening, ported from Rodeo New's `EggClient`). Remotes: BuyCrate (RF), CrateOpened, CrateStock. Plot models renamed `Food` -> `Crates` on all 6 plots; ShopController + HudController's PROXIMITY_PANELS/tutorial gate/telemetry follow the name.

## The transfer traps (these cost the most time)

**`import_rbxm` is dead through the MCP proxy — every size, every time.** `export_rbxm` writes the file fine; the import always returns "Proxy request failed (500): Request timeout" and lands nothing. Don't retry with smaller batches, it is not a size problem. **Workaround that works:** serialise the geometry to a compact string in the source place (`execute_luau` returning meshid|size|cf|colour|material per part), paste it into the destination place, rebuild there. Stash the blob in a StringValue first so a retry never needs it pasted twice.

**`MeshPart.MeshId` is not writable** (`lacking capability NotAccessible`). Use `AssetService:CreateMeshPartAsync("rbxassetid://<id>", {CollisionFidelity, RenderFidelity})`, then set Size/Color/Material. Cache per mesh id and clone — 16 swords share meshes.

**Unions cannot be rebuilt from properties, and no tool moves them.** PTL's crates are UnionOperations with no MeshId, `import_rbxm` is dead, and `upload_asset` needs an Open Cloud key that was not configured. Nothing programmatic works. **The answer is to ask: a Studio copy-paste between two open places takes the user five seconds and preserves Unions exactly.** Do that instead of burning a session on transfer tricks. Interim blocky chests were built from parts and then replaced by the pasted originals, so the opening must handle BOTH shapes — a two-piece crate whose `Lid` is thrown clear, and a single Union that simply bursts. Look for the parts, never assume them.

**`execute_luau` timing out does not mean it failed.** Several long builds returned a proxy timeout while Studio kept running and completed the work. Always re-query state before redoing anything — 7 of 8 swords were already built when the call "failed".

**`set_script_source` has a size ceiling.** A ~15KB controller timed out; splitting into a base write plus an `edit_script_lines` append against a `-- PART2` anchor worked.

Related: [[roblox-timing-and-input-laws]], [[studio-edit-persistence]], [[my-evil-lair]].

## A per-frame writer beats any external sweep (and the world is the set)

The crate opening empties the world by snapshotting and hiding everything, then restoring. Two slime nameplates floated over the blank stage anyway, through a whole opening. Cause: `PlateController` rewrites `plate.Enabled` **every Heartbeat** from the player's name setting, so anything switched off from outside is back within a frame. A faster re-sweep does not fix this and cannot — it is a race against a per-frame writer.

**The fix that actually shipped: reassert every frame, and hide the CAST not the WORLD.** `SlimeRareRoll` had solved this long ago and I reinvented it badly first. The technique is now extracted as `ReplicatedStorage.Modules.CutsceneStage`: hide only dynamic actors (colony slimes, raiders, other players, roll FX) with **`LocalTransparencyModifier`** (client-only, never fights replication), catch new instances with `DescendantAdded`, and call `enforce()` from the caller's render loop so you simply write last. Verified 12/12 nameplates hidden for a whole opening.

Two corollaries. **Blanking the whole workspace is the wrong instinct** — it leaves the prize in empty sky with no ground, which reads as a broken game; the world is the set. And a per-property suppression flag on the owning controller (my first fix) works but is inferior: it needs every write site gated and every restore path un-gating, and it only solves one controller.

Viewport tiles got `uprightAngle` (default 90) added to `Viewport3D`'s autoUpright: a long blade stood vertically in a SQUARE tile is framed by its own length and renders as a hairline with dead air either side. At 52 degrees it gets the box corner to corner, ~1.4x the room. That is why inventory art has always been drawn on the diagonal.
