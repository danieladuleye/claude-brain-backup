---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (console-and-mobile-input)
---

# Console Mobile and VR Input Laws

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

Learned fixing Split a Slime's console support (`split-slimes`). Daniel targets console + mobile + VR on every game ([[Target All Platforms]]), so these apply everywhere.

## PS5 vs XBOX: THERE IS NO BRAND API, AND YOU DO NOT NEED ONE

`GuiService:IsTenFootInterface()` tells you it is a console, **not which one**. There is no GetPlatform for the make.

The supported route is **`UserInputService:GetStringForKeyCode(keyCode)`** -- hand it a KeyCode, get back THAT pad's own name, because Roblox already knows what it is running on:

```
Enum.KeyCode.ButtonA  ->  "ButtonA"      on Xbox
Enum.KeyCode.ButtonA  ->  "ButtonCross"  on PlayStation
```

Strip the `Button` prefix for prose. `ReplicatedStorage.SlimeShared.InputGlyphs` wraps this (`.Name(keyCode)`, `.IsGamepad()`, `.IsTouch()`, `.OnChanged(fn)`). **Never hardcode "A"** -- that told PlayStation players to press a button their controller does not have. ProximityPrompts already do this internally, which is why the podium prompt shows the right glyph unaided.

## VR IS NOT "CONSOLE WITH A HEADSET"

They share some input shape, but VR adds one hard constraint neither console nor mobile has: **the player owns the camera.** In VR the camera IS their head. Writing to it -- a scripted flight, an FOV ramp, a shake, even a lerp -- moves the world under someone who did not move, which is the mechanism of VR motion sickness. That is comfort and safety, not polish. So `InputGlyphs.IsVR()` exists to make code **refuse** to do things, not do them differently.

**Detect:** `VRService.VREnabled` (LocalScript only). **Audit the whole game for camera WRITES** (`camera.CFrame/CameraType/FieldOfView/CameraSubject =`) -- in Split a Slime the entire game touched the camera in exactly two places, and both were hazards:

- **`ReplicatedFirst.LS`** ran a full choreography: scriptable camera, Catmull-Rom path, breathing FOV, micro-shake, and a 2.8s bezier flight to the character. In VR all of it is skipped -- `CamActive = false` neuters `UpdateCamera`, `TransitionCam` returns before its first write, and the RUN block is wrapped. VR still gets the panel, bar and tips (Roblox renders a ScreenGui as a floating panel in VR), just with its own head-tracked view. Also neutralised there: the **BlurEffect** (in a headset reads as your eyes failing, not depth of field) and the **screen-space vignette** (a black sheet welded to your face).
- **`Juice.shake`** writes an offset onto the camera. It now refuses in VR **before** the config check and before the player's own toggle, because neither should be able to switch discomfort back on.

**`VRService.AvatarGestures = false`, set on the SERVER** (the docs require server-side). Roblox's guidance is to disable it for "weapon systems incompatible with IK-driven gestures" -- this game's core verb is a hammer with a client-played swing, and IK would fight the animation over the same arms.

**VR gets prompts, with `ClickablePrompt = true`** -- there is no mouse, and `VRService.LaserPointer` defaults to `Pointer`, so a clickable prompt is exactly what that pointer is for. Check VR **before** gamepad: a headset also reports a gamepad, and the clickable-vs-button answer differs.

## AUDIT IT WITH THE DEVICE SIMULATOR, AND CHECK THE CONTROLLER BEFORE "FIXING"

`set_device_simulator` + `capture_screenshot` renders the real UI at real phone resolutions (Galaxy A06 800x360 is the honest small case). Two traps found doing exactly that:

- `capture_device_matrix` **fails on restore** if the previous device was a desktop preset and the entries set `orientation` -- desktop presets reject orientation. Set devices one at a time and restore explicitly.
- **Measuring StarterGui in edit mode lies.** Toggling `Visible` directly bypasses HudController, and every panel appeared to slide under the top bar. It does not: `HudController.CHROME` slides `Top` off by `(0, -0.4)` whenever a panel opens. Verified before changing anything, and there was nothing to change. Reproduce the controller's behaviour before believing a layout bug.

## THE FIVE WAYS CONSOLE AND MOBILE SUPPORT BREAK SILENTLY

1. **One-shot input detection.** PromptController decided prompt enablement ONCE at boot and only re-checked on a `PreferredInput` *change* -- but on console PreferredInput is already Gamepad from frame one, so it never fires. One bad early read (pad not registered, ten-foot flag not set) disabled every prompt in the game permanently. **Re-evaluate on `PreferredInput` + `LastInputTypeChanged` + `GamepadConnected/Disconnected`** (that is what `InputGlyphs.OnChanged` bundles), and re-sweep a few times while the platform settles -- doubly so under StreamingEnabled, where the prompts are hundreds of studs away and do not exist yet at boot.

2. **`GamepadEnabled and not KeyboardEnabled and not MouseEnabled` is NOT a console test.** Roblox reports a virtual keyboard on console, so that compound never passes there. Use `PreferredInput`.

3. **Selectable is not selected.** Buttons were `Selectable = true` and HudController focused one when a PANEL opened -- but the top bar is not a panel, so on the tutorial's Start step **nothing was ever selected and the confirm button had no target**. That is "it says press A and nothing happens". If your UI *names* a button, something must own `GuiService.SelectedObject`. Track what you focused so you never yank focus off something the player chose themselves.

4. **Touch left on the 3D fallback.** Prompts were gated to gamepad only, so phone players had to aim at and tap the podium's `Clicker` part -- **0.8 x 3.3 studs** on a 360-pixel-tall screen. Touch now gets a prompt too, and **`ClickablePrompt` must be TRUE** there or it draws but ignores the tap. Desktop deliberately keeps the ClickDetector (a mouse aims precisely and the quieter world button is the authored design); gamepad keeps ClickablePrompt false since the button activates it.

5. **Sliders are drags, and a pad cannot drag.** Every path wanted MouseButton1/Touch at a screen position, so the Settings sliders were focusable and completely inert on console. Bind D-pad + stick nudges gated on `GuiService.SelectedObject == thisSlider` (or six sliders react to one press), in **steps** (5%) not analogue, and commit per nudge since there is no release to commit on.

## THE MCP HARNESS CANNOT DRIVE MOST OF THIS — KNOW WHAT YOU CAN ACTUALLY PROVE (2026-09-02, Place1 hotbar)

`simulate_mouse_input` / `simulate_keyboard_input` go through VirtualInputManager, which fakes *events*, not a device. Five limits, all discovered the hard way:

1. **`MouseEnter` / `MouseLeave` NEVER fire.** Hover-driven UI cannot be tested this way at all. Verified with probe connections: zero events from any synthetic click. Symptom: your hover code looks dead when it is fine.
2. **Gamepad KeyCodes arrive as `UserInputType.Keyboard`.** Sending `ButtonR1` yields `Keyboard / KeyCode.ButtonR1`, so a ContextActionService gamepad bind correctly ignores it. You can verify the bind EXISTS with `ContextActionService:GetAllBoundActionInfo()` — that is the honest proof — but not that it fires.
3. **Synthetic keyboard input flips `PreferredInput` to `KeyboardAndMouse`**, which silently defeats any touch-only branch you were trying to test, even with the device simulator on.
4. **Device-simulator coordinates do not map.** `capture_screenshot` pixels and simulated-device coords are both wrong for `simulate_mouse_input`; real click points are `AbsolutePosition + AbsoluteSize/2 + GuiService:GetGuiInset()`, and even that breaks under the simulator.
5. **`execute_luau` runs in its OWN Luau VM.** `_G` is NOT shared with game LocalScripts, so a `_G` test hook set by a LocalScript is invisible to it (and vice versa). Do not bother adding one.

**What to do instead:** drive the real code path through a property the engine exposes. `GuiService.SelectedObject = button` genuinely fires a SelectedObject listener and exercises the whole show/hide path — that is how the hover panel got verified. Otherwise verify structurally (is the action bound, is the hint hidden) and **say plainly which paths you could not execute** rather than implying they were tested.

**`PreferredInput` can read `KeyboardAndMouse` on a touch device** (the Studio simulator does this at boot, and it also keeps `MouseEnabled = true`). Keep it as the primary signal but fall back to `TouchEnabled and not MouseEnabled`, which cannot lie about there being no mouse. This is the same class as the one-shot-detection bug: it settles a second or two after boot, so the re-sweep is what actually saves you.

