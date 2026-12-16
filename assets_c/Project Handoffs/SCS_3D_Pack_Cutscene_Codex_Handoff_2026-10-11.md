# Soccer Card Shop: 3D Pack-Opening Cutscene Handoff to Codex

**Date:** 2026-10-11  
**Status:** Paused at the user's request. Prototype implemented in a separate Roblox Studio test place; **not integrated into the main game and not published**.  
**Goal for Codex:** Take over the existing prototype, preserve the parts the user likes, finish the remaining visual/performance polish, verify on devices, and plan a safe integration only after approval.

> **IMPORTANT: Do not start over, replace the current 3D cutscene with a flat UI/ViewportFrame, add random extra screen UI, or edit the production pack opener yet. Inspect what is already authored in Studio before changing anything.**

## 1. Where the work lives

| Purpose | Studio location |
| --- | --- |
| **Cutscene laboratory** | Local Studio window **`Place1`** (`game.PlaceId == 0`, not a published Roblox place) |
| **Active cutscene implementation** | `game.StarterPlayer.StarterPlayerScripts.SimulatorHatch3DController` (enabled `LocalScript`, about **29.2 KB** as checked at handoff) |
| **Real 3D pack template** | `game.ReplicatedStorage.SCS_3D_Hatch.Pack` (`MeshPart`) |
| **Real 3D card template** | `game.ReplicatedStorage.SCS_3D_Hatch.Card` (`Part`, thin, two SurfaceGuis) |
| **Temporary playback parts** | Client-local `workspace.SCS_Hatching_LocalOnly` (generated at runtime; not the source template) |
| **Blur used during playback** | `Lighting.SCS_Hatch3DFocus` (`DepthOfFieldEffect`, runtime) |
| **Archived versions, backup scripts, original UI and sound references** | `game.ServerStorage.SCS_PackCutsceneLab_20261011` |
| **Actual main production game** | Studio window `Card game thing`, published place ID **`118444757719309`** |
| **Production card layout reference** | `game.ReplicatedStorage.CardShop.Modules.FootballCardVisual` in the main game |
| **Production featured physical card reference** | `workspace.Plots["Plot 1"]["Featured Cards"]["Best Card"].Card` in the main game |

The Studio Bridge instance ID at this handoff was `instance:wqx-rwo` for `Place1` and `instance:17e-vb3` for the main game, **but these are session-dependent identifiers**. Re-discover connected Studio instances rather than hardcoding them.

### Live template details

- Imported `Pack` template is a real textured **MeshPart**, nominal source size **3.9 × 5.3 × 0.6 studs**. Playback scale is `templatePack.Size * 1.40`.
- Imported `Card` template is a thin **Part** (original source dimensions about **7.599 × 10.639 × 0.01 studs**), cloned/resized to **5.24 × 7.34 × 0.055 studs** for playback.
- Two independent surfaces: **`CardSurface`** (front) and **`CardSurfaceBack`** (reverse), each with an `Image` ImageLabel. **Both faces use the exact same card background image.** The back hides its `FootballCardContent` so it displays **card artwork only, without player information**. The front contains the actual image, OVR, name, nationality, and stats.
- The current script is the authoritative source. The older V1/V2 UI-based approaches are archived, not active.

## 2. Core user brief: visual rules you must preserve

**The intended reference is the satisfying bounce, timing and reveal of a modern Pet Simulator-style egg hatch, translated to actual football packs and 3D cards.** The prototype has reached a state the user likes. Iterate rather than discarding it.

- **Keep it genuinely 3D.** Use the **actual MeshPart** for the pack and **actual thin 3D Parts with double-sided SurfaceGuis** for cards. No ImageLabel facsimile of a pack, and no ViewportFrame stand-in for the main sequence.
- **No added HUD or clutter during the cinematic.** Do not add progress titles, close buttons, captions, currencies, rarity banners, decorative overlays, etc. Lab hotkeys can remain invisible.
- **No sounds yet.** The user explicitly requested visual timing first after earlier sounds were badly mismatched. SFX assets are archived for eventual timing work.
- **No particle emitters, glowing rings, random sparks, or full-screen flashes.** One narrowly specified effect is permitted: **small white 2D Frame squares behind each card on landing**.
- **Do not dim the background with a Frame.** Use depth-of-field blur, leaving the underlying world visible.
- **Card backs:** identical card background artwork, zero player UI. Front reveals initially as **blank card artwork only**.
- **Content populates only *after* the physical card has flipped.** Bring its existing `SurfaceGui` descendants in, sequentially: portrait → OVR / position / flag → name → six statistics. Allow each card to finish before the next flips.
- **Reveal order** is **left → right → center**, with the center being the best/rarest card and strongest payoff.
- **3-card row centered in frame**; spaces are equal. Current target X offsets relative to camera stage: `{-5.96, 0, +5.96}`.
- **Juice, not chaos:** clear three-beat pack anticipation, subtle squash/stretch, a confident hatch, springy 3D flips, a short face-up anticipation pause, then a quick push back/down followed by small-square burst. Camera response must be restrained (previous iteration shook much too much).
- **Text sizing:** SurfaceGui card labels use `TextScaled = true` and contextual `UIStroke` with `StrokeSizingMode = ScaledSize`, stroke thickness within **0.04–0.10**. **No `UITextSizeConstraint`.** Text must be large/readable without overtaking portraits.
- **Respect different types of football player portraits.** The production `FootballCardVisual` module sizes and positions headshots differently from Action/Team of the Week/Team of the Year portrait art. These rules are already ported into the lab script; keep them.
- Keep the UI family recognizable from the production game, which uses **Fira Sans**, rather than introducing Montserrat or generic fonts.
- No regressions in mobile, camera control, skip/replay, or visual occlusion.

## 3. Implemented animation and architecture

### Runtime lifecycle

`SimulatorHatch3DController` starts the Hall of FUT example with `task.defer(function() newRun(4) end)`. `newRun` sets up a client-only scene, clones/reuses real pack/card instances, configures images and SurfaceGui text, applies depth-of-field, sets the camera to `Scriptable`, hides mobile virtual controls, and runs a timed choreography using `RunService.RenderStepped`.

The scene is in a local `Folder` named `SCS_Hatching_LocalOnly`. Source templates in `ReplicatedStorage.SCS_3D_Hatch` are not mutated as live gameplay assets. The script does not award cards, charge Robux, save state, or call server remotes. **Sample catalog data and odds are demonstration-only.**

### Current timeline (seconds from `newRun`)

| Time | Beat |
| ---: | --- |
| `0.78` | Pack finishes introductory approach/bounce |
| `1.03` | First pack hit |
| `1.58` | Second pack hit |
| `2.20` | Third, strongest pack hit |
| `2.70` | Final wind-up/compression begins |
| `3.20` | Pack hatches/disappears |
| `3.39` | Three physical cards fan out |
| `4.18` | Left card flip begins |
| `5.72` | Right card flip begins |
| `7.26` | Center jackpot flip begins |
| `9.05` | End-of-sequence settle and freeze |

The left/right/center timing was **just lengthened** to allow breathing room around the added card landing impact. These values are in the `ANIM` table near the top of the controller and should be tuned against real playback, not assumed perfect.

### Pack motion

- Procedural spring values (`animSpring`) govern mesh width, height, rotation and vertical movement.
- First three hits grow slightly in strength, then a subtle pre-opening compression; earlier large/wild deformation was reduced because it looked unnatural.
- The mesh uses a lower/body pivot calculation to preserve the appearance of contact as it tips, and updates physical size less frequently than CFrame to reduce stutter.
- The camera uses deterministic decaying recoil impulses and small FOV shifts rather than random constant shaking.
- The actual pack texture swaps with four sample tiers.

### Card flight, 3D flip, and content reveal

- Three real cards eject, move into a row, and physically rotate `yaw` from `0` to `math.pi`.
- The camera/part pose is aligned so the back initially faces the viewer, then the real front appears as the card turns.
- Only **one side SurfaceGui is enabled at a time** to avoid rendering both faces continuously; swap occurs around the halfway point in the flip.
- `prepareReveal`, `revealItem` and `finishReveals` manage individually staggered entrance animations on existing card descendants using `UIScale`, transparency tweens and dark contextual strokes.
- The OVR is animated upward after the other fields begin appearing. Text writes are throttled; replays reuse card models rather than recreating all surface GUI layouts.

### Latest requested mini-firework effect

`createLandingBurst`, `startLandingBurst`, `animateLandingBursts`, and `resetLandingBursts` implement the authorized effect:

- **24 small white `Frame` squares**, each with starting `BackgroundTransparency = 0.5`, created once per card under a local `BillboardGui` (`CardLandingSquares`). No Roblox `ParticleEmitter`.
- Billboard set to `AlwaysOnTop = false`, `ZIndexBehavior = Sibling`, square `ZIndex = 1`, and a **world-depth offset of `(0, 0, -1.35)`** intended to render behind the card faces and other cards. **Must still verify real occlusion with side/angled views**; ZIndex does not govern drawing order across independent 3D GUI planes.
- Two staggered rings (14 + 10 squares) burst radially from the card center, appear outside the physical card silhouette, decelerate, shrink slightly, and fade from 0.5 transparency to invisible. Effect duration currently about **0.60 seconds**.
- Current `startLandingBurst` is triggered at **flip start + 0.72 seconds**, after the proposed physical landing hit.
- Squares are **behind the card**, not splashed over the portrait or in front of other cards. This is a key user requirement.

### Latest card pause, push-back/down and burst

The most recent edit implements: flip duration about **0.43 s**; a short face-up hold; a backward/downward hit beginning around **flip start + 0.55 s**, settling around **+0.72–0.99 s**; and burst at **+0.72 s**. In code look for `landingIn`, `landingOut`, `landingDisplacement`, `z` and `y` near the card pose calculation.

**Note:** The code currently makes the burst coincide with the beginning of recoil recovery, not necessarily the visual moment of maximum landing force. Evaluate visually and synchronize the peak of the 3D hit, little white-square burst, and initial descendant-pop. The user specifically wants the card to **pause → move backward/down → land → mini-firework**, with emphasis on impact timing.

## 4. Current performance work and remaining risks

Already implemented:

- Renders **one physical SurfaceGui face per card at a time** (front or back), not both together throughout.
- `CardSurface.PixelsPerStud = 86`, `CardSurfaceBack.PixelsPerStud = 56` during configuration, down from much more expensive surface densities.
- Mesh resizing is throttled at approximately **36 Hz** while 3D CFrame movement continues at render rate.
- OVR text changes are throttled at approximately **24 Hz** and skipped if the visible value has not changed.
- Real models, card surfaces and burst squares are **reused on replay**, not destroyed/rebuilt on every preview.
- Preload of the small set of sample image assets via `ContentProvider:PreloadAsync` in a separate task.
- `safeUpdate` catches errors in render updates rather than endlessly spamming them.
- Mobile virtual controls are hidden for the cinematic and restored when the LocalScript is destroyed.

**Known issues to finish / verify:**

1. The user reported **noticeable lag/stutter on the last/center card reveal**, especially around the layered SurfaceGui content populating and 3D flip. The latest modifications space flips farther apart and skip redundant final `finishReveals()` writes, **but the last edit has only passed syntax checking, not a fresh end-to-end playtest**.
2. Earlier Studio microprofiler sessions showed roughly **49–50 ms median frame times** even after hiding the cutscene scene in a baseline run. This indicates a large Studio/rendering overhead and means the script cannot be blamed for the entire frame time, but real device FPS still requires validation. Sampling script-side time alone is inadequate.
3. The just-added two-ring 24-square burst looked cleaner in a still screenshot for the **first card**, but **its occlusion against other cards, its exact hit synchronization, and the last-card path are not fully validated**.
4. `DepthOfFieldEffect` is created/controlled by the local cutscene. Before integration, preserve any pre-existing world effects and restore prior camera/lighting state robustly on *every* exit/failure path, not just `script.Destroying`.
5. Current sample cards, ranks and `1 in N` odds are **hardcoded lab examples**, not linked to a production roll. Avoid accidentally turning mock data into actual player rewards or economic values.
6. Inspect SurfaceGui image layouts and card labels on lower-end phones. Last-stage text reveals create multiple tweens (including UIStrokes); reduce redundant work instead of removing the intended staged effect.
7. Cutscene does not automatically close or restore gameplay view when it finishes because this is a **lab preview**. Production integration needs proper lifecycle ownership, skip, cancel, death/reset, disconnect and prompt-lock cleanup.

## 5. Studio verification completed, and what was *not* verified

**Confirmed at handoff:**

- Script exists and is enabled; `loadstring(script.Source)` succeeds without syntax errors on the current **29,186-byte** LocalScript.
- Separate pack and card templates exist and are genuine `MeshPart` / `Part` instances.
- Disabled UI-based V1/V2 prototypes and old overlays are archived in `ServerStorage`.
- No `Hatch3DOverlay` exists as an active top-level `StarterGui` element. No new screen UI or sounds were added in this latest phase.
- One screenshot in the most recent earlier playtest showed a white-square burst visibly emerging around the first card, with the portrait and OVR populating afterwards.
- The three cards displayed at their final centered positions with large portraits, readable statistics and different gold/TOTY art in earlier test screenshots.
- No runtime warnings/errors were observed in the sampled earlier test logs.

**Not yet confirmed:**

- The **last edit after testing** (delaying the second/center flips and preventing redundant end-of-sequence GUI writes) was successfully compiled, but **the Studio playtest stopped and was not restarted afterward**, because the user asked us to stop and hand off. Do not claim this version was fully tested.
- Full mobile/console smoothness and occlusion of bursts in all views.
- First-card, right-card, center-card and replay/skip behavior after all current edits in the same run.
- That the result is perfect, release-ready, or integrated into the main game.

## 6. How to preview and debug in Place1

1. Open the **`Place1`** Roblox Studio window and make sure `SimulatorHatch3DController` is enabled.
2. Press **Play**. Sample tier 4 launches automatically.
3. Invisible lab shortcuts:
   - `1` = Bronze sample
   - `2` = Gold sample
   - `3` = Destined for Glory sample
   - `4` = Hall of FUT sample (highest)
   - `T` = replay current sample
   - `Space` = skip to all cards revealed
   - `Escape` = restart current sample
4. To inspect a precise timestamp in the running local client without pausing Roblox itself:

```lua
game.Players.LocalPlayer:SetAttribute("HatchLabPauseAt", 5.10)
```

Press `T` to replay with this cap. Advance the attribute to inspect later beats; set to `nil` to resume normal progression. Especially inspect **about `4.7–5.1`, `6.3`, `7.7–8.4` seconds** with the updated timeline.

5. The spawned stage lives under `workspace.SCS_Hatching_LocalOnly`. For each `Real3DCard1/2/3`, inspect `CardSurface`, `CardSurfaceBack`, and `CardLandingSquares`. Confirm art/text staging, current physical `CFrame`, which SurfaceGui is enabled, and whether the burst squares are properly hidden behind the part.
6. Use a small desktop view, iPhone landscape simulation, and normal Studio viewport. Always look at screenshots, not only compiler output.
7. Keep Studio playtests deliberate; the user previously requested **at most two** per iteration in the main game, and expects edits batched and verified before any publication.

## 7. Prioritized next tasks for Codex

### P0: Finish the exact requested landing feel

- Watch the actual current cutscene first. Make small, deliberate adjustments, **not** a wholesale redesign.
- Get the feel of **flip → very short face-up hold → clean, physical push backward/down → landing micro-rebound → controlled burst**. Check that the character portrait/text isn't visible during the spin.
- Inspect the revised 24-square burst. Tune its radius/velocity/delay to have a small but unmistakable crisp impact rather than random floating noise. Keep white, small frames, approximately 50% initial transparency, behind the card. Do not add real particle emitters or screen-wide effects.
- Verify burst never renders on top of other cards in front/overlap. If the BillboardGui method leaks through, use a more reliable 3D-attached render surface with depth testing, while **still drawing only 2D Frame squares**.
- Keep the whole three-card composition symmetrical, with equal gaps.

### P1: Resolve the last-card hitch

- Profile the final flip and the period when portrait/name/stats/OVR become visible. Measure time spent in UI surface updates, TweenService work, image decoding, physics/mesh resizing, and Studio render overhead separately.
- Consider reducing active display updates while each card finishes, caching UIStroke references, reducing concurrent entrance tweens, prewarming card art, avoiding unnecessary `Visible/Enabled/Text` reassignments.
- Verify the new duration, stagger and early-exit optimization; the final stage must settle without a sudden visual jump or duplicate content animations.
- Check repeatedly replaying, skipping at every phase, and restarting with another rarity sample. No animation leaks, stuck camera, or repeated GUI creation.

### P2: Professionalize and prepare for future production integration

- Once visuals are accepted, refactor the single large LocalScript into reusable modules (stage builder, springs/timeline, card faces/reveals, landing-square burst, lifecycle) without changing the approved look.
- Add clean `Start(packType, rolledCards)`, `Skip()`, `Destroy()`/`Cancel()` semantics and a completion signal for the production opening flow; preserve existing server-authoritative loot and receipt handling.
- Handle all interrupts: character reset, another prompt, concurrent pack opening, player leaving, graphics changes, and camera/blur restoration. The main game already has a cutscene proximity-prompt guard; use it instead of inventing competing controls.
- Reconnect SFX **only when authorized** and sync sounds precisely to authored timeline beats.
- Do not migrate into `Card game thing` or publish until the user approves the cutscene and asks for integration.

## 8. Archived earlier approaches and available rollback points

Inside `game.ServerStorage.SCS_PackCutsceneLab_20261011`:

- `PackOpeningUI` (archived original production UI copy)
- `StarterPackOddsUI` and `SFX` (archived source/sound references)
- `UIAnimation`, `PackOpeningConfig`
- `Archived_PackCutscenePrototype_V1` (old UI-based experiment)
- `Archived_CutsceneV2Controller`, `Archived_CutsceneV2` (old 2D experiment)
- `Archived_Hatch3DOverlay` (removed unwanted screen overlay)
- `Archived_Simulator3D_PreSizeBlur_20261011`
- `SimulatorHatch3DController_BeforePerformance_20261011`
- `SimulatorHatch3DController_20261011_BeforeSurfaceOptimization`
- `SimulatorHatch3DController_BeforeWhiteSquareBurst_20261011`
- **`SimulatorHatch3DController_BeforeLandingPolish_20261011`** (most recent backup before the two-ring square-burst / push-back-down polish)

Use these only for reference or rollback. **The active script in StarterPlayerScripts is the current source of truth.**

## 9. Explicit handoff boundaries

- **Do not touch the production cutscene yet.** Its existing flow still runs in the main game.
- **Do not publish anything** without the user's explicit go-ahead after verifying changes.
- Avoid moving unrelated Studio assets or touching economy, monetization, plot systems, cards inventory, gifting, or server code; those are separate workstreams.
- Keep all final user-facing text simple and readable, if any is introduced later; the cinematic itself currently has **no extra UI**.
- **No automatic claim that an animation is bug-free** because it compiled. Provide real screenshots and runtime results for the first, right, center, skip, and replay paths.

---

### Short handoff prompt to give Codex

> Continue the Soccer Card Shop **3D pack-opening prototype** in the **Place1** Roblox Studio window. Read this entire handoff, inspect the current `StarterPlayer.StarterPlayerScripts.SimulatorHatch3DController` and `ReplicatedStorage.SCS_3D_Hatch` templates, and watch a complete playback before editing. The user likes the current simulator-style true 3D pack/card sequence; do not replace it. Finish the tiny white Frame-square burst behind each card, the brief flip pause then backward/downward landing impact, and especially the stutter during the final center-card reveal. Preserve no extra screen UI, no sounds, no ParticleEmitters, real double-sided physical card SurfaceGuis, type-sensitive portraits, large TextScaled labels, and restrained camera shake. Test end to end; keep work in Place1; do not publish or integrate into the main game without permission.
