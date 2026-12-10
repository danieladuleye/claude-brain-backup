---
name: loading-screen-port
description: "The cinematic loading screen ported from 'ruin the event' into Split a Slime (2026-08-15): what it depends on, and the camera-handoff law."
metadata: 
  node_type: memory
  type: project
  originSessionId: e17e4887-4232-4191-bb74-6d22f810d0be
  modified: 2026-08-15T21:57:57.820Z
---

`ReplicatedFirst.LS` in Split a Slime (`82958929239357`) -- **Eriol renamed it from `LoadingScreenNew`** and has been editing the template himself (UIShadows added, other tweaks). His art/layout edits are HIS; do not revert or restyle them. Copied from **test place "ruin the event"** (`97508229839810`) via `export_rbxm` -> `import_rbxm`. The GUI template is a CHILD of the LocalScript, so script + art move as one instance. See [[split-slimes]].

## STREAMINGENABLED IS WHY `Cameras.Cam1` WAS "MISSING"

`workspace.StreamingEnabled` is **true** in Split a Slime. The camera markers are one-stud parts hundreds of studs from spawn, so they had not replicated by the time this ReplicatedFirst script -- which runs before anything else -- asked for them. **No WaitForChild timeout fixes that; the part genuinely is not there yet.**

The cure is `workspace.Cameras` being a **Model** with `ModelStreamingMode = Persistent` (the property only exists on Models, not Folders): persistent models are always replicated to every client immediately, wherever the player stands. Same trick for anything else a ReplicatedFirst script must see.

**Per-plot shots:** `Cameras.Plot1..Plot6` each frame that plot's podium + stall from the same pad-LOCAL offsets (cam `(28, 16.1, 34)`, look `(-8, 5.1, 76)`) -- plots are rotated, so the framing has to be defined in local space and converted per plot. `Cam1` stays as the fallback. The plot cannot be resolved up front (PlotService publishes the `Plot` attribute a moment after join, and blocking would hold a black screen), so the screen OPENS on the fallback and `retarget()` rewrites `BaseCF`/`BaseLookTarget`/`pathPositions` when the attribute lands -- the springs are untouched, so it glides rather than cuts. Guarded on `CamActive` so it cannot fight the exit transition.

## THE FADE-LIST LAW (what "stuff stuck on screen during the tween" always is)

`FadeAllUI`'s `fadeObj` is a **list of classes**, so it can only fade what someone remembered to add. Anything missing stays fully opaque -- and because the ScreenGui is not destroyed until `Cleanup:Run()` at the very END of the camera move, the leftover sits on screen for the whole 2.8s flight. Adding UIShadows to the panel hit exactly this (UIShadow has a scalar `Transparency` like UIStroke; it just was not in the list).

Two fixes, and the second is the one that matters: patch the class in, AND **switch the whole ScreenGui off at `FADE_OUT_TIME * 1.4`** so nothing can outlive the fade whatever gets added next. `Enabled = false`, not Destroy -- `Cleanup:Run()` still owns teardown, and destroying would pull the panel out from under its own tweens.

**Companion bug found the same way:** `State.Active` only went false at the END of the transition, so the idle loop and the transition loop both wrote `vig.ImageTransparency` every frame of the flight -- one pulsing the full-screen vignette dark, one fading it out. It only looked right because the transition connects to RenderStepped second and wins the frame. Now `State.Exiting` is set when the exit begins and the idle loop backs off. One writer at a time.

## THE CAMERA HANDOFF LAW (the reason the original read as a cut)

**Roblox's default camera does NOT resume from where your scripted camera stopped.** It starts at its OWN zoom radius -- **12.5 studs** -- so a scripted camera that ends 6 studs from the subject snaps ~6.5 studs backwards the instant `CameraType` flips to Custom. That jump *is* the "bad handoff"; no amount of easing before it helps.

What actually makes it seamless:
1. **Match the distance.** Land on `clamp(12.5, player.CameraMinZoomDistance, player.CameraMaxZoomDistance)` from the subject. This is the one value the engine will not take from you.
2. **The look direction carries over for free** -- the default camera seeds its yaw/pitch from the camera's current CFrame. Only distance needs matching by hand.
3. **Write pose, Focus and FOV BEFORE flipping CameraType.** Writes made after the flip land on a camera the engine already owns and are overwritten next frame. Set `camera.Focus` too; leaving it stale is a second, subtler jump.
4. **Kill the spring lag before the handover.** A spring is always slightly behind its target -- that is what makes it feel alive -- but "slightly behind" at the moment control changes is a pop, because the engine takes over from the TRUE pose. Ease the spring output into the exact target over the last ~0.45s (`HANDOFF_SETTLE`) and fade the roll/wobble out with it. Alive for the whole flight, dead still exactly on its mark at the switch.

## What had to change to make it work here (do not re-break)

- **`SetCoreGuiEnabled(All, true)` at the end was REMOVED.** Porting it verbatim would have been a real bug: this game runs the custom **Satchel** hotbar, which deliberately turns the Roblox Backpack CoreGui OFF (ReminderController toggles it too). Blanket re-enabling puts the default backpack on screen next to the custom one. Nothing in this loading screen ever disables CoreGui, so nothing needs to re-enable it.
- **Hiding the UI is not one ScreenGui.** The source place had one (`Interface`). This game has three authored (`GUI`, `UpgradeGui`, `ReminderGui`) plus two that build themselves *partway through the load* (Satchel hotbar, TopbarPlus). A one-shot pass misses both and they pop in over the loading screen. Fix: hide everything present, keep a `PlayerGui.ChildAdded` watcher hiding new arrivals for the duration, and **restore each to its REMEMBERED `Enabled`, never blanket-true** -- `ReminderGui` legitimately starts disabled.
- **`workspace.Cameras.Cam1`** is the shot: an anchored, invisible, `CastShadow = false` part (an invisible part still drops a shadow, and this one sat over the pad). Framed on Plot1's podium + food stall at `(-28, 16, -244)` looking at `(8, 5, -286)`. Timeouts cut 30+10 -> 5+2; they are a fallback for a missing part, not a load wait, and the old numbers froze the player on black for 40s.
- **THE TUTORIAL RACE.** `TutorialService` opens the walkthrough `SETTLE` (1s) after plot assignment, but this screen covers the view for ~9s -- so the welcome toast and first quest played to a covered screen and the player arrived mid-walkthrough. Fixed with the `FinishLoading` RemoteEvent the script already fires: server stamps `LoadingDone` on the player, `begin()` waits for it, with a **25s grace** so a client that never reports still gets a tutorial. A `!tutorial` replay skips the wait.
- Nothing in `StarterPlayerScripts` writes `CameraType`/`CameraSubject` (all controllers only read `CurrentCamera`), so nothing fights the Scriptable camera.

## Polish applied on top of the original
- **The bar is honest**: it only preloaded the character, so it hit 100% regardless of whether anything streamed. Now preloads `SlimeModels` (60 variants) + every ScreenGui, and the bar **cannot pass 95%** until preload finishes; `HARD_CAP 25s` stops a bad asset trapping anyone.
- The template's `Loading` label read a static "LOADING..." and was never touched by code -- now carries the percent, **floored not rounded** (rounding shows 100% while the bar is visibly short).
- **Mobile**: `GetMouseLocation()` returns the last TOUCH point on a phone, so the parallax froze or snapped. Touch devices (`TouchEnabled and not MouseEnabled`) now get a slow two-sine drift instead. Mobile is the priority platform.
- Typewriter steps by **utf8 character, not byte** -- `string.sub(text, 1, i)` renders half-codepoints as mojibake the moment anyone adds an emoji.
- Copy/art: title -> "Split a Slime!", subtitle -> "(Roll. Split. Get rich!)", accent orange -> the game's slime green `88,195,106`, tips replaced with short slime ones, all four labels set to **Fredoka One** (the game's font per `SlimeShared.Text`; Montserrat Heavy is only the ALT face for dense numeric UI). The two sibling labels both named `Label` were renamed `Title`/`Subtitle` (the `FindFirstChild` trap).

Verified by compile check + a staged StarterGui screenshot over the real camera shot; **not yet run in a live playtest** (see [[studio-mcp-reconnect]] for why `start_playtest` fails with several Studio windows open).
