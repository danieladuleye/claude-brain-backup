---
name: rodeo
description: "Rodeo! — restarted in place 100244874804126 'Rodeo (New)' (2026-08-13). Zone-driven follow/mount built on constraints + VehicleSeat. Old place 138938579297834 abandoned."
metadata: 
  node_type: memory
  type: project
  originSessionId: d41bdbd5-fdd9-4a92-bdce-247d9538285f
  modified: 2026-12-05T04:55:56.663Z
---

# Rodeo!

## 2026-12-04 (later): SHELVED. Read this first.

Daniel shelved the Rodeo rework the same day, before building. Reason: it needs **2+ players at once** (ride-and-knock-off arena), and he's low on funds — a multiplayer-minimum game costs more to sponsor to reach critical mass, and ad players are low-quality (see [[strategy-shift-2026-12-04]], the solo-first-is-economics rule). Pivoting to a SOLO collectible-creature front-page bet instead (see [[strategy-shift-2026-12-04]] + IDEAS doc in `Documents\Assets\01 Projects\TrendWatch`). The fresh-start notes below are kept as reference if Rodeo is ever revived with bots.

## 2026-12-04: FRESH START (now superseded by the shelf note above).

Daniel is restarting Rodeo from scratch in a **brand new empty place**, not continuing Rodeo (New).

- He opens **three places in Studio**: the new empty one (where the rework gets built), **old Rodeo** `138938579297834`, and **Rodeo (New)** `100244874804126`. The two existing ones are there to **read from and port out of**, never to build in.
- Everything below in this note is now reference material: it is what those two places already solved (follow rendering, VehicleSeat driving, camera steering, charging, rounds, bots, saving, eggs, menus). Port the proven parts, do not rewrite them from memory, and do not drag the clutter across.
- Build it with the **Success Formula** driving the design, Christmas release target. Asset sources: his **BuiltByBit** packs, `D:\Assets`, his own places, plus custom UI we make ourselves. See [[ui-assets-and-restraint]], [[assets-folder-rule]], [[downloaded-ui-kits-2026-11-24]].
- He expects the current toolset used properly: official `Roblox_Studio` MCP for meshes/avatars/animation/screen capture, `robloxstudio` for runtime eval and profiling, Blender MCP for models, the build and UI skills.
- Do NOT ask him again what "starting afresh" means. This is the answer.

**Why:** Rodeo (New) is functionally rich but he wants the rework to be its own clean place built to the formula.
**How to apply:** open the empty place, port from the other two, check [[backlog-2026-11-28]] and [[success-formula]] before deciding scope.

---

**2026-11-23: Rodeo is the ACTIVE game again.** Daniel chose it over anime (he calls anime tower defense saturated) and Build a Treehouse. Plan: update the UI in Rodeo (New), wire up the pets, then look for sponsors. No MaterialVariants this time. The pet standard is the remodelled raccoon and its new animation, in the place called "Experience". Some other pets need model rework. Lane check: vault `90 - Research Inbox/2026-11-23 - Ride Your Pet Lane Check for Rodeo`. The old place's Gojo, laser eyes and YouTuber characters were optional admin extras, so don't port them.

Ride an animal, charge other players, knock them off the arena.

**Live place: `100244874804126` ("Rodeo (New)").** The old place `138938579297834` is abandoned
for being old and cluttered, not for being broken (it booted clean and its round loop and bot AI
both worked, so port from it rather than rewrite). Confirmed bug found there: audio
`rbxassetid://139690195905064` on `SFX.Effects.S4` is unapproved, and elim SFX picked randomly
from that folder, so one in eight eliminations was silent. Check every audio ID loads.

## Map layout (hand built by Eriol)

```
Map
  Lobby   Baseplate (top Y=0), SpawnLocation, Teleporter/Trigger
  Arena   Arena (top Y=0, centred X=-115.8)
Template  the mount: a body Part with a Seat welded on
```

Both floors top out at Y=0 and nothing sits under them, hence the void guard.

## Code

```
ReplicatedStorage/Shared/Config          all tunables
ServerScriptService/Modules/World        resolves the baked Workspace layout
ServerScriptService/Modules/Teleport     safe character placement
ServerScriptService/Modules/TouchZone    reusable trigger volume
ServerScriptService/Modules/AnimalRig    template -> working mount
ServerScriptService/Modules/AnimalService one mount per player, mode switching
ServerScriptService/Server/Main          boot
StarterPlayer/StarterPlayerScripts/MountDriver  rider side driving
```

## How follow and mount work

**Mode is positional, no prompts.** Floors carry a `MountMode` attribute (`follow` on the lobby
baseplate, `mount` on the arena). A 0.25s loop reads the player's position and switches. Adding a
new area just means setting the attribute in Studio.

**Follow is pure constraints, not per-frame CFrame writes.** `AlignPosition` + `AlignOrientation`
point at a `MountFollow` attachment inside the owner's HumanoidRootPart. Both ends are local to
whoever owns the physics, so it needs zero per-frame server work and has no network lag. This is
the main upgrade over old Rodeo, which pushed CFrames from the server every frame and stuttered.

**Mount uses a VehicleSeat.** `AnimalRig` swaps the template's plain `Seat` for a `VehicleSeat` on
each clone (the template is never modified). That hands us `Throttle` and `Steer` on PC, mobile
and gamepad for free, with no custom input code. `MaxSpeed`/`Torque`/`TurnSpeed` are zeroed so the
built in vehicle physics does not fight the driver script. Driving runs on the rider's client
because the server gives them network ownership, so steering is instant.

## Bugs hit while building this, all fixed

- **Seats grab anyone who brushes them.** The mount seated its own owner the moment it caught up
  while following. Fix: `seat.Disabled = true` in follow mode, false only in mount mode.
- **AlignOrientation snapped and threw the rider off.** `setMounted` left the constraint CFrame at
  identity while the body faced some other way, and the correction was violent enough to eject the
  player about 40ms after sitting. Fix: seed `face.CFrame` from the body's current yaw.
- **Walking or jumping pops a rider out of the seat.** Fix: zero `WalkSpeed`/`JumpPower`/
  `JumpHeight` while mounted, restore from saved values on dismount. Dismount is positional now,
  so blocking manual exit is correct. The mode loop also re-seats anyone still on the arena, so
  the rule self heals.
- **Touched only fires when you walk in**, so anyone already standing on a pad never triggers it.
  `TouchZone` pairs Touched with a `GetPartBoundsInBox` sweep.
- **Unseating is not instant.** Breaking `SeatWeld` and setting `Sit = false` only lands on the
  next physics step; pivoting in the same frame gets undone. `Teleport` disables the seat for 0.5s
  and waits on Heartbeat for the humanoid to stand. See [[rig-seating-and-anims]].

- **Teleporting flings the mount and throws the rider.** The follow constraint drags the mount
  across the map to catch up, and it arrives carrying that speed, which launches the rider off on
  landing. Fix: `AnimalService.snapToOwner(player)` after every teleport, which pivots the mount
  next to its owner and zeroes both velocities. Call it anywhere a player is moved a long way.

## Follow is client rendered, not simulated (2026-08-13 rewrite)

Researched how the big pet games do it. The answer: render followers **on the client, on
RenderStepped, anchored, with no physics at all**. The jitter everyone reports on the devforum
comes from a fixed lerp alpha like 0.15, which moves further per frame the higher the framerate.
Use `alpha = 1 - math.exp(-rate * dt)` instead and it is identical at 30 or 240 fps.

So `FollowRender` (LocalScript) draws every following mount locally: anchored body, exponential
smoothing on position and rotation separately, a raycast to sit it on the floor under the slot, a
sine bob scaled by movement speed, and banking worked out from how fast the owner's yaw swings.
Nothing replicates, so it costs the server nothing and every client sees it smooth.

Measured: over 169 frames of continuous circular motion the gap held between 3.57 and 3.59 studs,
worst frame to frame change 0.023 studs. The old AlignPosition version visibly sprung around.

**AlignPosition is gone entirely.** Only `AlignOrientation` survives, and only for riding. Deleting
the Config keys it used without deleting its assignments is what caused the "value of type nil
cannot be converted to a number" warnings, so if follow tuning changes again, check AnimalRig.

## Steering: the mount faces the camera (learned from old Rodeo)

Old Rodeo's `AnimalController` documented the whole scheme in its header. The mount **always faces
the camera**, so steering is really camera control, and that one idea is what made it work on every
device:

- PC: soft shift lock, mouse turns the camera, Alt frees the cursor.
- Mobile: custom follow camera, thumbstick sideways steers, forward/back drives.
- Console: default camera plus camera relative movement.

Its mouse lock trick: re-apply `MouseBehavior = LockCenter` **every frame** from
`BindToRenderStep` at `RenderPriority.Camera - 1`. The default control scripts keep resetting it,
so a one-off assignment silently stops working.

It also **destroyed every Seat** on the mount (`AnimalManager` line ~741) and played a sit
animation (`rbxassetid://119560872496377`) instead, which keeps the Humanoid free so
`MoveDirection` reports input on all platforms. Worth knowing if VehicleSeat ever gets in the way.

**What the new one does better:** old Rodeo only used a custom camera on mobile and left PC on the
default one, so the two platforms felt different. `MountCamera` is one scriptable camera driving
every platform: mouse delta when locked, right stick on gamepad, and the movement stick's sideways
push on touch (which doubles as A/D on keyboard). Wall raycast, exponential smoothing, and it
always restores `CameraType` and the cursor on detach.

**Tuning fights that mattered:**
- `AlignOrientation` adds its own lag on top of the driver's smoothing. Steering trailed the camera
  by 28 degrees until `Responsiveness` went to 200 and `FaceRate` to 30. Now 8.6 degrees.
- `RigidityEnabled = true` looks like the obvious fix and is a trap: forcing the orientation of an
  assembly carrying a welded rider throws them off the arena. Keep it false.

## Charging

Client asks, server decides. `CombatService` owns cooldown, hit test and knockback. The sweep runs
each Heartbeat for the charge window, needs the target within `HitRadius` and roughly in front
(`ForwardDot`), and hits each victim once.

**The knockback must be applied by the VICTIM's client, not the server.** First version had the
server take the assembly with `SetNetworkOwner(nil)`, write a velocity, then hand it back. That
costs a full round trip each way, and Eriol's report was exact: delayed on both screens, and on the
attacker's screen the victim just teleported off. The fix is that the server only *decides* and
sends a `Hit` remote with direction and force; the victim's client applies it to the assembly it
already owns, so it starts on their very next frame and everyone else sees ordinary smooth physics
replication. **Never grab network ownership to apply an impulse.** Ownership now stays with the
victim through the entire stun, verified in a real 2 player playtest.

**Cartoon feel:** disable the upright `AlignOrientation` for the stun duration so the mount actually
tumbles, add a random `AssemblyAngularVelocity` spin, and use a big vertical pop (52). Staying bolt
upright is what made a hit look like a slide instead of a wipeout. Mounts also barge each other on
plain contact via a separation push in the driver, so a scrum feels like bumper cars.

Charging also sets `ChargeUntil`, which the client reads for the speed boost (measured 75.6 vs the
normal 46) and for the reduced steering that makes it commit like a real lunge.

## Round cycle and failure cases

10s intermission with the arena shut, then 3:50 live. The pad is gated by a `gate` callback on
TouchZone returning `RoundClock.isRoundLive()`, and when the round ends everyone in the arena is
sent home through the same fade used by the pad.

- **Falling off is an elimination, caught immediately.** An arena guard runs every 0.2s and checks
  each mounted player against the floor bounds plus a margin, and against a fall depth below the
  surface. Waiting for the old void guard at Y -150 meant a long drop still mounted with a
  scriptable camera, which is exactly what felt like the controls had broken. The void guard is
  still there as a last resort for anything under the map.
- **Empty arena ends the round early**, after a 25s grace so people have time to walk in, then 12
  consecutive empty seconds. An empty *server* is not a failure, it just idles.
- `travelling[player]` guards every transition so two overlapping moves cannot strand someone
  behind the fade.
- `sendToLobby` calls `setFollowing` **before** teleporting, so walk speed, jump, seating and the
  camera are all restored before the player lands.

## Leaderstats

`StatsService` owns `leaderstats` with **Eliminations** and **Wins**, plus a per round tally.
`CombatService` records who last hit each player; when the arena guard eliminates someone it calls
`consumeAttacker` within a 7s credit window and credits that attacker. An uncaused fall credits
nobody (tested explicitly). At round end most eliminations takes the Win, a tie means nobody wins.

## Money and the elim feed

`EconomyService` owns the balance server side. Every change also writes a `Money` **player
attribute** so anything else can read a balance without another remote, while the `Cash` remote
carries the delta the HUD needs for its earn animation. Rewards: 25 per elimination, 150 for the
round win. `spend` refuses to go negative. **No DataStore yet, balances are session only.**

`CurrencyClient` rolls the number up rather than snapping (a number that jumps reads as a static
label, one that counts reads as something you just earned), punches the label and icon, and floats
a `+N` off the icon. Values abbreviate as K/M/B to match the placeholder Eriol designed.

`FeedClient` improves on old Rodeo's two ways:
- Old Rodeo passed the victim as their own killer when nobody was responsible, so a fall read as
  "they eliminated themselves". Here `killerUserId == 0` hides the attacker slot entirely.
- Old Rodeo called `GetUserThumbnailAsync` for every single row, refetching the same face on every
  kill. Thumbnails are now cached per user id.
Rows slide in, fade out, cap at 5 with the oldest dropping first, and newest sits on top via a
descending `LayoutOrder`.

## Saving

`DataService` persists Money, Eliminations and Wins to `RodeoPlayerData_v1`. **The rule that matters:
a FAILED load must never save.** Saving after a failed load writes fresh defaults over real data and
wipes the account, which is the classic way Roblox games lose progress. A failed load means the
player runs the session on defaults and nothing is written back. Load retries four times, save three,
plus a 120s autosave and a `BindToClose` that waits for the writes.

Economy and Stats both `DataService.waitFor(player)` before reading, and `DataService.init()` runs
first in Main. In Studio it will refuse to save unless **Studio Access to API Services** is on in
Game Settings, and the module prints that exact instruction rather than a raw 403.

## Menus

`MenuClient` drives the four HUD buttons and three panels. One panel at a time, the HUD chrome
slides out while a panel is open (verified: HUD x 11 to -371 and back), panels scale up with a Back
ease, and Close/Escape/gamepad B all route to the same close. It publishes `_G.RodeoMenu`
(`open`/`close`/`toggle`/`invite`/`current`) so other client scripts drive menus through it rather
than reaching into the GUI, which keeps the one-at-a-time rule intact.

Invite uses `SocialService:CanSendGameInviteAsync` then `PromptGameInvite`, the platform's own
sheet. Do not hand roll one, it already knows the friends list and works on every device.

## Ported from split slimes (2026-08-13)

Eriol wants Rodeo's UI to match split slimes, so three modules came across into
`ReplicatedStorage.Shared`:

- **ButtonAnimator** — hover grow, press squash, `liftIcon` (icon grows and tilts about 7 degrees),
  `popOpen`/`popClosed`, `bindAll`. **It animates a UIScale named `ButtonScale`, never `Size`.**
  That is the whole point: tweening Size fights UIAspectRatioConstraint and UIGridLayout, which is
  exactly the bug my first Rodeo menu had. Its `bound` table is weak keyed and NOT an attribute,
  because attributes survive `Clone` and cloned rows would silently get no juice.
- **Spring** — a damped oscillator that chases a moving target and carries velocity across a target
  change. The coin flight needs it because the HUD label MOVES when the chrome slides, and a tween
  baked to a fixed endpoint snaps sideways mid flight.
- **SoundPlayer** — looks up `SoundService.UI.<name>`, no ops when the sound is missing, so the
  animation modules can voice themselves before any audio exists.

**Chrome model** (`MenuClient`): a declarative `CHROME` table of `{name, offset}` so each piece
slides off whichever edge it already sits against, `Interactable = false` while gone, a 0.45 shade
behind panels, `SLIDE_OUT` Quint/In 0.24 vs `SLIDE_IN` Back/Out 0.28, and **reduced motion** support
(`GuiService.ReducedMotionEnabled` or the player's own `SetMotion` attribute) that sets position
instantly. Plus **reconcile**: watch each panel's `Visible`, because if anything else hides a panel
the `current` flag goes stale and the chrome stays parked off screen forever with nothing on screen
to explain why.

**Coin flight** (`CurrencyClient`): even angular spokes plus jitter (pure random clumps and reads as
a bug), upward bias so coins have weight, stagger so a payout is a stream not a sneeze, birth pop,
and the label pops **on each coin arriving, not when the balance changes**. Coins live in their own
ScreenGui at DisplayOrder 50 so they still read while the chrome has slid away. The server sends the
kill position so coins fly off the actual elimination. Spending flinches the wallet inward instead.

## Leaderstats must be DERIVED, never incremented

Old Rodeo's board went stagnant because it incremented the leaderstat IntValue **and** the saved
table as two separate writes. Two counters that can disagree eventually will. In Rodeo (New) the
**profile is the only truth** and `StatsService.repaint` pushes it onto the IntValues; nothing ever
increments a leaderstat directly. A 1s repaint loop also runs, so a value written by anything else
is corrected within a second. Verified by setting the board to 999 by hand and watching it snap back
to the real 2 within 1.4s.

## Bots

`BotService`. The population design is what was worth taking from old Rodeo: aim for a **total
fighter count**, not a fixed bot count, so bots fill whatever players do not and drain as humans
arrive, **one per tick** so the arena never pops in or empties at once. When draining, remove the bot
**farthest from any player**, since nobody is fighting it and its departure goes unnoticed. Verified:
1 human fighting gives exactly 4 bots, stable, none falling off.

Driven kinematically (anchored body, CFrame per frame) rather than with physics. A bot does not need
to feel anything, and it keeps them out of the network ownership dance the player mounts are in.
Knockback is a velocity integrated by hand, so a hit always launches them identically.

They steer away from the lip via `EdgeCaution` before chasing anyone, because a bot that follows a
player off the side just eliminated itself. Killing one pays money, stats and a feed row exactly
like a player kill.

**They fight with a state machine, not a beeline.** A bot that drives straight at you at full
throttle reads as a homing missile and then orbits you forever once it arrives. Real players back
off for a runway, line the shot up, commit in a straight line, then reset. So: HUNT, RUNUP (back off
to `RunupDistance` when the charge is on cooldown, which is what kills the orbit), COMMIT (barely
steers, same as a player mid lunge), RECOVER, EVADE (sidestep out of the lane, never reverse, on a
per bot reaction delay so they do not flinch as one). They also lead the target and target each
other when no player is around, weighted so a player at equal range always wins the pick.

**Two bugs worth remembering:**
- **Bots flew into the sky.** Gravity was only applied while OFF the floor, so a knockback's upward
  pop never decayed while over the arena. Gravity must run whenever the body is above the ground
  height, full stop. Max height is now 2.36 studs.
- **`find_and_replace_in_scripts` is case INSENSITIVE by default.** Replacing
  `CombatService.setBotService(BotService)` also matched the definition
  `function CombatService.setBotService(botService)` and mangled it into a syntax error. **Pass
  `caseSensitive: true` whenever the pattern differs from another string only by case.**

**Rider:** `ReplicatedStorage.Rig` ported from old Rodeo (R6, 7 parts). Welded at the ROOT only, not
seated (a real seat would let a passing player claim the bot's mount), with the Animate LocalScript
deleted because it never runs on a server spawned rig and a manual hip rotation giving the seated
pose instead. Avatars come from `GetHumanoidDescriptionFromUserId`, cached, players in the server
first then a fallback list.

**Interaction worth knowing:** bots only spawn while the round is live, and the empty-arena watcher
ends a round early when no HUMAN is in the arena. So a lobby-only server cycles rounds and holds
zero bots, which is correct, but it means bot behaviour must be tested with a player actually
standing in the arena.

## Eggs

One egg for now (`ReplicatedStorage.Egg`, the white single part one). `EggConfig` is weight based,
not percentage based, and the odds in the UI are computed from the weights so the panel can never
advertise numbers the server does not roll. `EggService` charges and rolls **before** telling the
client anything, so disconnecting mid hatch cannot reroll. The shop opens by walking up to
`Map.Lobby.Shop.Trigger` and closes when you leave, no prompt.

**`ModelViewport` replaces Module3D.** What Rodeo's got right and I had missed: park the model at
`(0, 10000, 0)` (a ViewportFrame renders its own world but the model still physically exists, so at
the origin you drop a copy of every shop item onto the map), force the viewport **square** or the
model stretches with the frame, and strip the model on the way in (anchored, no collide/touch/query,
**no CastShadow**). What I changed: Rodeo needed a hand tuned `DepthMultiplier` per call site, so the
distance is now solved from the bounding sphere and FOV; spin is per second not per frame.

**THE SCROLLING FRAME TRAP (cost me a broken layout).** A child sized in **Scale** inside a
ScrollingFrame resolves against the **CanvasSize, not the visible frame**. Setting the canvas from
the content therefore grows the rows, which grows the content, which grows the canvas: my rows ran
away to 7,262px tall and a 61,294px canvas. **Size ScrollingFrame children in OFFSET** (computed from
the frame's real height so they stay responsive) and leave the canvas to `AutomaticCanvasSize`.

Also: an ImageLabel carrying a placeholder asset renders Roblox's grey "missing picture" glyph, which
reads as broken UI. Hide the label until real art exists rather than showing the placeholder.

## The hatch stage

Eriol's note was "let nothing else be visible in the 3d and 2d environment". So the hatch does not
play in the world at all: `StarterGui.Hatch` is a full screen overlay with an opaque backdrop, the
main HUD switched off, and a ViewportFrame containing **only** the egg. Isolation by construction
rather than by hoping nothing wanders into shot.

- Reveal shows the **real model** (currently `ReplicatedStorage.Template` standing in for every
  animal), scaled up with `Model:ScaleTo`. A name alone is a receipt; seeing the thing is the payoff.
- Rarity colour is derived from the reward's weight, so tuning odds recolours the reveal with no
  second table to maintain.
- Click, tap, Space or gamepad A skips to the reveal.
- **The watchdog is mandatory.** The hatch hides the HUD and seizes the camera, so if it is ever cut
  short the player is left with no interface and a frozen camera. The restore is scheduled up front
  and runs regardless. Tested by destroying the egg mid animation: HUD and camera both came back.
- The sunburst spins on a **looping TweenService tween**, not RunService: no per frame cost and
  nothing to disconnect when a row dies. Rotation does not affect draw order.

## Testing note

`eval_client_runtime`'s `role` parameter does **not** route to separate clients in a multiplayer
playtest: both `client-1` and `client-2` reported the same LocalPlayer. So A/B comparing two
players' screens is not possible with it. Measure server side instead, and set the second player up
by moving their **mount model** (which carries the welded rider) rather than pivoting their
character, since pivoting a seated character fights the seat weld and flings them out of bounds.

## HUD and transition

`GUI > Top > Timer > {Timer, Location}` is Eriol's, wired by `RoundClock` (server) and `HudClient`
(client). The phase clock is server side so everyone shares one countdown; the status line is per
player and reads the `ZoneName` attribute off whichever floor they are standing over. Updates only
send when the text changes. The transition is a black `Cover` frame in a separate `Transition`
ScreenGui, built in edit mode so it stays restylable, and it has a watchdog that clears the screen
if a reveal ever goes missing.

## Verified live

Follow holds a steady 7.9 stud gap and rests exactly on the ground (body Y 0.49 vs 0.50 half
height). Walking onto the arena auto-mounts, returning to the lobby auto-dismounts and restores
walk speed. W drives at the full 46 studs per second with the rider staying seated. Teleport pad,
void recovery, seated teleport and the dead player guard all pass. No errors in the log.

## Style rules Eriol enforces here

No `[Bracket]` prefixes in prints, he calls that an obvious AI tell. Few comments, only where
genuinely needed. See [[human-code-style]] and the no dash rule in it.

## Open

39 animal models were cloned in then pulled back out; Eriol is redoing them later. When they
return they need: PrimaryPart set, loose parts welded, GoldenSnail unanchored, Dragon has no Seat,
and materials to SmoothPlastic.

Related: [[success-formula]], [[edit-mode-parts-only]], [[target-all-platforms]],
[[studio-edit-persistence]].
