---
tags: [rodeo, design-doc, rework, plan]
status: APPROVED by Daniel 2026-12-04 ("yes now continue"). Backlog item 6 (Rodeo rework design doc).
---

# Rodeo rework: the plan

Related: [[2026-11-28 - Daniel's Backlog (queued while usage was out)]], [[2026-11-23 - Ride Your Pet Lane Check for Rodeo]]

## Why rework at all
The lane check (2026-11-23) found the "ride it" games that work are pet collection loops
(90 to 97% likes). Pure PvP knock-off arenas sit at 73 to 78%. Old Rodeo was only the arena.
The rework fuses the two: the pet you collect IS what you fight on.

## The new core loop
Hatch a pet → ride it into the arena → knock others off → last one standing wins money →
hatch better pets → repeat.

- **Pets are the progression.** Rarer pets are bigger, faster or heavier (harder to knock off).
- **Lobby overlooks the arena.** Waiting players watch the round live, which is the hook.
- **Pets follow you in the lobby** (flex), and become your mount in the arena.
- **Fast rounds:** 8s intermission, 75s round.
- **Bots fill empty seats** so a solo player always has a fight (proven in Rodeo (New)).

### Success Formula check
- EXPLODE: knock-offs are clip moments, and the lobby is a live audience.
- LAST: collection, rarities, an index, bigger pets to chase.
- EARN: eggs (coins and Robux), server luck, extra pet slots.

## How the pet works (taken from old Rodeo, not reinvented)
- The pet is a rigged animal with its own Humanoid and animations.
- The client moves it kinematically: its own gravity and ground raycasts, no physics drive.
- The rider is welded on and plays a sit animation. No Seat; anything that is plumbing
  (hitboxes, trigger pads) is invisible.
- The mount faces the camera, so steering is camera control on every platform.
- A knockback briefly switches it to physics, then back.

## Build order (each step playable before the next)
1. **Greybox map.** Flat greys. Lobby raised at the arena's edge, one invisible ride-in pad.
2. **Port Daniel's UI from Rodeo (New).** Currency, HUD buttons, Eggs/Shop/Inventory frames,
   Hatch, ElimFeed, Timer. Rebuilt in two passes (import_rbxm is dead).
3. **One pet, end to end.** Port one rigged animal from old Rodeo. Follow in the lobby, ride in
   the arena.
4. **Round loop + charge + knock-off + bots.**
5. **Egg → hatch → pet inventory → equip.**
6. **Saving.**

## HUD layout (built 2026-12-04, Edit-mode screenshots only, not wired yet)
Built in Studio from Daniel's own pieces: Rodeo (New) `GUI`, `Hatch` and `Transition`, plus old
Rodeo's `GameUI` and `SpectateUI` (kept in `ServerStorage.UIReferences`). Cartoony, with Tackle
Soccer Stars as the style reference.

- **Scoreboard** top centre, `[Money] [Clock] [Wins]`. The clock's status line shows "In Lobby",
  "Next round in N" or "N riders left". Money moved off bottom left, where the mobile thumbstick
  sits; old Rodeo already had it across the top.
- **Menu tiles** (Shop, Pets, Settings, Invite) on the left middle, lobby only.
- **LobbyBar** (AFK, Spectate) bottom centre, lobby only. These are clones of the HUD tiles, so
  the screen keeps one style.
- **Charge** bottom right, arena only. The mobile jump button is off while riding, so the thumb
  is already there. Old Rodeo's bright button, kept loud because it is the one hot action.
- **SpectateBar** bottom centre, only while spectating.
- **ElimFeed** top right, under the Roblox top bar.
- **Style pass:** Fira Sans Heavy throughout, all 75 `UITextSizeConstraint`s removed, every pixel
  stroke made ScaledSize (border strokes `px / min(parent size)`, text strokes 0.06).
- **Still to build** with the round system: the KO popup, the coin flight to the wallet, the
  "final two" banner, the winner banner, and a cooldown fill on Charge.

## Kept from today's attempt
Tackle Soccer Stars lighting, and the boot loaders (`Main`, `Client`, `Config`, `Net`).
Everything else in the place gets wiped.
