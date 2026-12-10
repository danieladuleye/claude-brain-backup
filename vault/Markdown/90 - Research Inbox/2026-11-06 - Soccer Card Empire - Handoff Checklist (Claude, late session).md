---
tags: [roblox, card-shop, handoff, checklist]
status: handoff, for whoever picks this up next (Claude or Codex)
reviewed: 2026-11-06
---

# My Soccer Card Empire: handoff checklist (end of 2026-11-06 Claude session)

Place 118739277643069. Everything below was edited in Edit mode; nothing was published. [x] = done and verified in a playtest, [~] = done but only partly verified, [ ] = open.

## Done this session

### Cars
- [x] Roundabout cars rebuilt from real cars, as 3 body types:
  - Sedan, based on the Corolla
  - Hatch, based on the Golf
  - SUV, based on the RAV4
- [x] The Blender script and files are in `Assets\03 Blender and 3D\Cars\v2`. The templates are in `ServerStorage.CarMeshes` (TrafficSedan, TrafficHatch, TrafficSUV).
- [x] Wheels roll at road speed (CarClient). CarClient was also made cheaper: one BulkMoveTo per car, and cars more than 450 studs from the camera are skipped.

### Audit
- [x] Economy, performance and boot audit. Report: `2026-11-06 - Soccer Card Empire - Economy Performance Boot Audit.md`.
- [x] The hired cashier now hurries when there's a line. Before, the till capped sales, so the Greeter, signs, Promoter pass and Customer Rush product did nothing.
- [x] Conveyor packs on far plots are no longer animated. The shelf prompt loop runs at 10 Hz.
- [x] Tutorial-kit dead branch fixed, and the duplicate Badges table removed.

### Images and icons
- [x] Codex image brief written: `2026-11-06 - Soccer Card Empire - Codex Image Brief.md`.
- [x] Premium icon swapped to the outlined version: `rbxassetid://108211736115905`, in PackCards.PremiumIcon.

### Second floor
- [x] **Invisible upstairs belt.** Two scripts captured an already-hidden state as the authored one:
  - SecondFloorService saved a beam's state when it first saw it
  - ShopBuild did the same for part transparency

  Both now read the authored attributes first (`FloorPreviewEnabled` on beams, stamped in Edit; `Full*` and then `FloorPreview*` on parts).
- [x] **Customers never went upstairs** because no upstairs shelves were stocked: the stocker only filled floor 1. There is now a second stocker, `UpStocker`, that takes from Conveyor2 and fills floor-2 shelves. Customers then queued upstairs.
- [x] **Second Register is now a real till** on floor 2:
  - `Shop.SecondRegister`, in every plot. It's a copy of that shop's counter, at the same spot for layout 1 and moved 45 studs in x for layout 2.
  - It shows when UpCashier is bought, with an `UpCashier` NPC.
  - Upstairs shoppers queue in `shop.upQueue` and pay there.
  - Measured: 5 upstairs sales in 20 seconds while the ground till kept working.
  - Keep-out zones were added upstairs in both layouts, and the upgrade detail text changed.
- [~] Upstairs stations (arcade, play table and others) now get visitors, who climb the stairs (`ShopCore.Climb` and `ShopCore.Descend`). Not verified in a playtest.

### Tycoon build-up
- [~] **Every location now builds up as a tycoon.** Location 2 used to start fully built. The location-1-only gates were removed in ShopBuild, ConveyorService, ShopCore.IsOpen, SecondFloorService and UpgradeService.refreshPads.
  - `migrateLocation` in ShopBuild.Migrate keeps already-running locations built. Verified: your Location 2 stayed built.
  - **Not verified on a fresh location.** A dry run on an unowned plot left the walls invisible. That's probably a side effect of testing on a vacant plot, but it needs a real check.
- [~] **The second floor builds too.** New `PackCards.UpBuildSteps` adds a "Build Upstairs Belt" pad (free, at x 0, z 60.5, floor 2). The upstairs pads, belt and stocker wait for it, and old saves with upstairs upgrades migrate as built.
  - Verified: your belt stayed built and visible.
  - The pad itself isn't verified on a freshly opened floor.

### Settings
- [~] On/Off toggles: the selected side keeps its colour and gets a white inner outline; the other side greys out (a `Dim` frame and `SelectedStroke` under each button's `Fraso`). Not viewed in a playtest yet.

## Open (Daniel's latest asks, not started)
- [ ] **NPCs get stuck at the bottom of the stairs.**
  - Code: `takeStairs` in ShopCore, near `STAIR_X, STAIR_LOW_Z, STAIR_HIGH_Z = -51.75, 73, 101` and `CLEAR_X = -45`. Those are measured for layout 1.
  - `stairSpot` turns them with the plot. Check that Location 2's stairs match (layout 2 also has a second flight on the right).
  - First `ShopCore.WalkTo(rig, stairSpot(... CLEAR_X, bottom, STAIR_LOW_Z), true)`, then three `moveStep` legs with a 1.6 second limit each. Look at which leg fails. Customers walking up from the ground floor are the likely case.
  - Fix idea: a stepped, waypointed route plus a fallback that tweens the rig up the run when a leg fails, instead of failing (`bail()`).
- [ ] **Speech bubbles stack** on top of each other (screenshot: "Boss is here!", "The rare stuff's up here!", "sales are looking good"). Several NPCs speak at once: FloorHelper, the boss greeting, the cashier. Fix: one bubble per head, and a global cooldown on the client SoldFx "Speak" handler.
- [ ] **Let the player work the upstairs register themselves**, or leave it to the cashier, like the ground till. CheckoutEngine and CheckoutV3Client are tied to `shop.queue`, `Shop.Counter` and `CashierZone`. They need to serve `upQueue` from a `SecondRegister/CashierZone`.
- [ ] **A different checkout activity for each till** (upstairs, Location 2, Location 2 upstairs), for progression. Design first.
- [ ] Playtest a fresh Location 2 from 1000 cash: the pad order (conveyor, counter, walls, windows, sign) and the walls appearing.
- [ ] Playtest opening a fresh second floor: the "Build Upstairs Belt" pad, then the upstairs pads.
- [ ] Look at the Settings toggles in game.
- [ ] Older items: badge ids (create on Creator Hub), Creator Hub settings (server size 6, description, genre, questionnaire), capture and delete `_ThumbnailStage`, content past Location 2.

## Notes
- Playtests ran on Daniel's own save. Test shelf fills added about 3M cash, and location switching left him at Location 1.
- Scripts changed this session: ShopCore, ShopBuild, UpgradeService, ConveyorService, SecondFloorService, MetaService (untouched), PackCards, CarClient, ConveyorClient, ShopClient, SettingsController, TutorialKit.Tutorial. They all compile; luau-lsp is clean on the server ones.
