# References & Learning Sources (For Future Agents & Animators)

Every internal note, official doc, 3D animation reference, GDC talk, biomechanics breakdown, VFX asset ID, and verification pipeline used to build and audit `r15_superhero_flight_2026-12-25`. Future AIs picking up R15 animation, flight physics, or VFX should read these first instead of guessing.

---

## 1. Internal Repo Sources (`danieladuleye/claude-brain-backup`)

### Core Roblox R15 Animation Vault (`fwjelaa` 131-note library)
Path root: `vault/Markdown/80 - Imported Libraries/fwjelaa vault/08 Animation/`
- **Engine Internals & Animator Math:**
  - `01 Core Concepts/How the Animator Really Behaves.md` — Exact measured Roblox Animator behavior (reversed legacy `Cubic`, `CubicV2`, rotation-vector interpolation vs `nlerp`, float32 clock, `0.3s` end fade, `Core = 1000` priority quirk).
  - `01 Core Concepts/KeyframeSequence Keyframe and Pose Reference.md` — Top-level `HumanoidRootPart` pose (`Weight = 0`), zero limb translation rule, leaving-key easing semantics.
  - `01 Core Concepts/Playback, Priorities and Blending.md` — Priority layering, weight budgeting, and fade math.
  - `01 Core Concepts/Frame Order and RunService Timing.md` — Why procedural `Transform` writes MUST happen in `RunService.PreSimulation` (never `RenderStepped`).
- **Rigging, Joints, Welds & Skinning Weight:**
  - `02 Rigging and Anatomy/Rigs and Joints.md` — `Motor6D` vs `AnimationConstraint` vs `Bone` vs `WeldConstraint`/`RigidConstraint`/`BallSocketConstraint`.
  - `02 Rigging and Anatomy/R15 Rig Anatomy and Attachments.md` — Exact R15 attachment hierarchy and slanted upper-arm offsets.
  - `02 Rigging and Anatomy/Motor6D Math and CFrame Composition.md` — `Part1.CFrame = Part0.CFrame * C0 * Transform * C1:Inverse()`.
  - `02 Rigging and Anatomy/AnimationConstraint and Physically Simulated Characters.md` — Modern Avatar Joint Upgrade (`AnimationConstraint` replacing `Motor6D` on default R15 rigs).
  - `02 Rigging and Anatomy/Bones and Skinned Meshes.md` & `Weight Painting and Skinning for Roblox.md` — Max 4 vertex influences per vertex, 0 weight on root bone, rigid accessory binding via `RigidConstraint`.
  - `02 Rigging and Anatomy/Accessories and Armor That Follow Animation.md` — `Massless`, `CanCollide = false`, `CanQuery = false`, `CastShadow = false` rules so attachments don't ruin assembly center of mass.
- **Code-Authored Clips, Testing & Production Runtime:**
  - `06 Pipelines and Tooling/Authoring Clips in Code.md` — Safe segment rotation caps (`< 120°`, never exact `180°`), exact loop seam closure.
  - `06 Pipelines and Tooling/Testing Animations in Studio.md` — Edit-mode `Animator:StepAnimations(dt)` harness (manual `Motor6D` construction + waiting for `track.Length > 0`).
  - `08 Snippets/Snippets - Lua Keyframe Player Core.md` — Faithful Lua `KeyframeSequence` player matching native `Animator` within `0.084°` (we achieved `0.0000°–0.0396°` on our 10 flight clips).
- **Biomechanics, Flight, Camera FX & VFX Sync:**
  - `03 Craft and Motion/Human Swing Biomechanics.md` & `Flight Flocks and Path Animation.md`
  - `05 Gameplay Integration/Camera Shake and Camera FX.md` — Non-compounding `Camera - 1` undo / `Camera + 1` apply envelopes & trauma² Perlin noise shake.
  - `05 Gameplay Integration/VFX Timing with Animation.md` — Frame-locked `KeyframeMarker` sync (`GetMarkerReachedSignal`).

### Craft Studies, Locomotion Repairs & Scorers
- `vfx/TIPS.md` & `vfx/water_polar_vfx_gen/` — 2D layered texture VFX pipeline, 5-step Polar Coordinates trick, Tackle Lighting bloom threshold trap (`LightEmission <= 0.15` on dust/smoke), and visually verified zero-401 `VFX.rbxl` textures.
- `pet_anim_fix_2026-12-15/` & `workshop/` (`anims_v4.py`, `sakuga_poses.py`, `FIX_REPORT.md`) — Slanted-bone 2-bone IK, elbow pole vectors, swing-twist wrist clamping, ground-fitting, and automated `armcheck` penetration thresholds.
- `tools/scorers/` (`anim_score.py`, `vfx_layers.py`, `vfx_score.py`) — Objective pose/arc/silhouette/VFX layering audits.
- `vault/Markdown/10 - Animation/`, `31 - Craft Pro Tips/`, `33 - Craft Deep Dives/` — 315-video curriculum & 10 tier summaries.

---

## 2. External 3D Animation, Game Feel & Biomechanics References

### Books & Industry Talks
- **Richard Williams — *The Animator's Survival Kit*** — Core timing/spacing, breakdown poses, anticipation, overshoot, overlapping action, successive breaking of joints, and weight/gravity.
- **Jonathan Cooper — *Game Anim: Video Game Animation Explained*** — Gameplay-first responsiveness, zero slow-out into impacts, 360° behind-camera silhouette readability, moving holds, and state-machine blending.
- **Frank Thomas & Ollie Johnston — *Disney Animation: The Illusion of Life*** — 12 Principles applied in 3D space (Line of Action, solid posing, arcs, follow-through).
- **Masahiro Sakurai — *Creating Games* (YouTube series)** — Hitstop/impact accenting, camera FOV/shake punches, crisp anticipation silhouettes, and readable telegraphing.
- **BioWare — GDC 2019 (*Anthem* Flight & Locomotion Animation)** — Multi-layered flight posing (Hover vs Cruise vs Boost silhouette differentiation), coordinated aerodynamic banking, additive head counter-roll/look-into-turn, and camera FOV-to-speed scaling.
- **Cascadeur Documentation & Physics Breakdowns** ([cascadeur.com/learn](https://cascadeur.com/learn)) — Center of Mass (CoM) placement inside the support triangle, angular momentum, fulcrum mechanics, and ballistic jump/landing arcs.

### 3D Superhero Landing & Flight Pose References
- **3-Point Superhero Landing Anatomy Breakdowns** (`posemaker.org`, `posemy.art`, `mint.gg`, `budgetpixel.com`) — Support triangle geometry (forward-planted foot + rear kneeling knee/shin + grounded fist on kneeling side), `45°–55°` forward spinal C-curve, spinal counter-rotation, shoulder dip on the punching side, counterweight trailing arm, and defiant upward cervical gaze ("body crushed low, head proud").
- **Roblox R15 Flight & Landing Workflows (Moon Animator 2 & Blender):**
  - Official Roblox Creator Documentation — [Rigging & Avatar Anatomy](https://create.roblox.com/docs/art/modeling/rigging), [Animation Editor & `KeyframeSequence`](https://create.roblox.com/docs/animation), [`Animator`](https://create.roblox.com/docs/reference/engine/classes/Animator), [`AnimationConstraint`](https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint), [`LinearVelocity`](https://create.roblox.com/docs/reference/engine/classes/LinearVelocity), [`AlignOrientation`](https://create.roblox.com/docs/reference/engine/classes/AlignOrientation), and [`UserInputService.PreferredInput`](https://create.roblox.com/docs/reference/engine/classes/UserInputService).
  - Official Roblox R15 Blender Rig Templates & Blender-to-Roblox export workflows (Graph Editor F-Curve vector/auto-clamped tangents for sharp drop-to-impact deceleration).
  - Moon Animator 2 R15 IK & easing-curve workflows (Expo/Quad acceleration into landing impact, subtle overshoot recoil into hero hold).

---

## 3. Verified Zero-401 True-Alpha Roblox VFX Texture Catalog

All 17 IDs below were verified in `Place1` (`Edit` + console check: **0 HTTP 401 errors**). Always preload with `ContentProvider:PreloadAsync`:

| Name | Asset ID | Format / Required Settings |
|---|---|---|
| `RadialRing` | `rbxassetid://11058965417` | Single alpha shock/Mach ring |
| `WispRing` | `rbxassetid://18765326355` | Single alpha concentric ripple swirl |
| `ImpactRing` | `rbxassetid://115257157082446` | **`Grid4x4` flipbook (`OneShot`)** |
| `ImpactShards` | `rbxassetid://16892268625` | Single alpha radial star burst |
| `InkSmoke` | `rbxassetid://11822996479` | **`Grid4x4` flipbook (`OneShot`)**, keep `LightEmission <= 0.12` |
| `StylizedSmoke` | `rbxassetid://16867354344` | **`Grid4x4` flipbook (`OneShot`)**, keep `LightEmission <= 0.12` |
| `Streaks` | `rbxassetid://16867530947` | **`Grid4x4` flipbook (`OneShot`)** (NOT a single frame!) |
| `DiamondSpark` | `rbxassetid://16879828729` | Single alpha spark (`VelocityParallel`) |
| `ShardSpark` | `rbxassetid://16879808635` | Single alpha shard spark (`VelocityParallel`) |
| `Dot` | `rbxassetid://16878181512` | Single alpha energy mote |
| `WindSwirl` | `rbxassetid://7216847656` | Single alpha air swirl |
| `BeamFlow` | `rbxassetid://12781828706` | Single alpha `Trail` / `Beam` ribbon |
| `SoftDisc` | `rbxassetid://1084982817` | Single alpha soft glow |
| `FlashImpact` | `rbxassetid://14379744080` | **`Grid4x4` flipbook (`OneShot`)** |
| `StarGlare` | `rbxassetid://17062452122` | Single alpha core star flash |
| `ShockSheet` | `rbxassetid://16477162837` | **`Grid4x4` flipbook (`OneShot`)** |
| `CraterStain` | `rbxassetid://17067103637` | Alpha-safe ground `Decal` (never use black-backed crack textures as decals) |

---

## 4. Verification Protocol Used (Reproducible by Any Agent)
1. **Live Rig Measurement:** Measure exact `Size` and `*RigAttachment.CFrame` directly on a spawned `CreateHumanoidModelFromDescriptionAsync(..., Enum.HumanoidRigType.R15)` model — never assume hardcoded bone lengths or zero shoulder slant.
2. **Full-OBB + Socket Audit:** Check `0.485 * Size` OBB overlap across all arm/hand parts vs `Head`, `UpperTorso`, `LowerTorso`, `UpperLeg`, plus `LeftLeg` vs `RightLeg`, and verify upper-arm centers stay `|X| >= 1.32` in `UpperTorso` local space.
3. **Multi-Angle Visual Inspection:** Capture Front 3/4, Side Profile, and **Rear-Gameplay 3/4** screenshots of every key pose and visually inspect every single one before compiling clips.
4. **Real `Animator:StepAnimations(1/60)` A/B Parity Test:** Build `Motor6D`s manually on two Edit-mode R15 rigs, register each `KeyframeSequence` via `KeyframeSequenceProvider:RegisterKeyframeSequence`, wait until `trA.Length > 0`, step both native `Animator` and `KeyframePlayer` at `1/60`, and assert max angular delta `< 0.1°`.
5. **Compile & Console Check:** Run `loadstring(sc.Source, sc.Name)` across every Luau script and verify zero HTTP 401 texture errors in Studio console output.
