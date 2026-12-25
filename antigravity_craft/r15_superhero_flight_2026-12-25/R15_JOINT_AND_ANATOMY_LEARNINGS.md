# R15 Joint Anatomy, 3D Posing & VFX Engineering Learnings (2026-12-25)

Hard-won lessons verified directly against a live R15 mannequin and `Animator:StepAnimations(1/60)` in Roblox Studio.

---

## 1. Measured R15 Rig Geometry (Scale 1, `+X` Right, `+Y` Up, `-Z` Forward)
- **Rest Sole Below `HumanoidRootPart`:** `3.1924` studs (`hrp.Size.Y / 2 + HipHeight = 1.0 + 2.1924`).
- **All `*RigAttachment`s have zero rest rotation** (except `RightGripAttachment` `-90° X`).
- **Slanted Upper Arm:**
  - `UpperTorso.RightShoulderRigAttachment = (+0.9716, +0.5975, 0)`
  - `RightUpperArm.RightShoulderRigAttachment = (-0.5005, +0.4189, 0)` (sits on the **inner face** of the arm!)
  - `RightUpperArm.RightElbowRigAttachment = (0, -0.3550, 0)`
  - True upper-arm bone vector is slanted `b1 = (+0.5005, -0.7739, 0)` (`|b1| = 0.9216`); forearm `L2 = 0.8069`; wrist-to-hand-bottom `0.2896`.
  - Exact slanted max reach from shoulder to wrist is `sqrt(0.5005^2 + (0.7739 + 0.8069)^2) = 1.6581` studs (NOT `L1 + L2 = 1.7285`).
- **Legs:** `Hip -> Knee = 0.9206`, `Knee -> Ankle = 1.0099`, `Ankle -> Sole = 0.2620`.

## 2. Verified Rotation Axis Signs
- **`LowerTorso` / `UpperTorso` / `Head`:** `rx < 0` pitches forward, `rx > 0` arches back; `ry > 0` turns left; `rz > 0` rolls CCW from behind (banks left).
- **`UpperArm`:** `rx > 0` swings forward/up (`+168°` sky punch); `rx < 0` sweeps back; `+Z` abducts right arm outward, `-Z` abducts left arm outward.
- **Elbows (`*LowerArm`) — Pure 1-Axis Hinge:** `rx > 0` ONLY (`4°..138°`). Never negative `rx`, never `ry`/`rz` shear.
- **Knees (`*LowerLeg`) — Pure 1-Axis Hinge:** `rx < 0` ONLY (`-4°..-142°`). Never positive `rx`.
- **Ankles (`*Foot`):** `rx < 0` plantarflexes toes sleekly back (flight); `rx > 0` dorsiflexes flat.

## 3. Critical R15 Blocky Posing Mistakes Caught & Solved
1. **Why overhead arms clip straight into `UpperTorso` & `Head`:**
   - Because `RightShoulderRigAttachment` sits on the arm's **inner face (`-0.5005`)**, raising an arm via `Rz > 90°` or arbitrary 3D IK pole twist flips that `0.5005` offset inward, literally shoving the `1.0`-wide arm block into the neck and head.
   - **Fix:** Always compose shoulder rotations as `Rx(pitch) * Rz(±abduct) * Ry(±smallTwist)` with `abduct >= 6°` and `|twist| <= 12°` (`shoulder()` helper). Verify arm center in `UpperTorso` local space stays `|X| >= 1.32`.
2. **Why blocky R15 3-Point Superhero Landings break easily (and the exact geometric solve):**
   - On blocky R15, torso length (`1.847` studs) nearly equals entire arm length (`1.87` studs). Dropping `pelvisDrop` blindly to `-1.62` makes the character look like they are lying flat doing a push-up and leaves no vertical room for the kneeling leg.
   - Putting the kneeling knee *behind* the hip stretches the leg out like lying down; bending the shin `-110°` behind a dropped hip sticks the foot up in the air like a frog.
   - **Fix:** Keep `LowerTorso` **level (`roll = 0°`) and high** (`HipY ≈ 1.01`), dip **only `UpperTorso` (`roll = -12°`)** to drop the punching right shoulder into exact `Y = 0.000` fist contact, and tuck the kneeling right thigh **steeply forward-down under the torso** with the knee grounded and the shin resting flat back along the floor behind the knee.
3. **Why OBB clipping checks can lie:**
   - Skipping `UpperArm -> UpperTorso` or shrinking boxes to `0.42 * Size` hides real visual shoulder/head intersections. Audit at `0.485 * Size` across ALL arms vs `Head`, `UpperTorso`, `LowerTorso`, `UpperLeg`, plus `LeftLeg` vs `RightLeg`, and enforce shoulder socket outward seating (`|X| >= 1.32`).
4. **Behind-Camera Gameplay Readability:**
   - Always inspect every flight pose from **rear 3/4 gameplay camera**.
   - On `FlyBoostLoop` (Superman 1-fist-forward), cant the punching right arm outward `+16°` so the player camera behind the character sees the fist clearly past the head.
   - Differentiate `FlyForward` (Delta-Wing both arms swept back at `-54°` diagonal) from `FlyBoostLoop` (`-76°` horizontal 1-fist-forward rocket) so pressing Shift creates an unmistakable silhouette change.

## 4. Roblox Joints, Welds, Weight & Runtime Gotchas
- **Three Animatable Joints:** `Motor6D`, `AnimationConstraint` (default on modern R15 avatars under Avatar Joint Upgrade — never check only `IsA("Motor6D")`!), and `Bone` (skinned meshes, max 4 vertex weights, 0 weight on root, rigid props via `RigidConstraint`).
- **Non-Animatable Welds & Weight Safety:** Any cosmetic/VFX part attached to a character must be `Massless = true, CanCollide = false, CanQuery = false, CanTouch = false, CastShadow = false`.
- **Flight Physics Safety:** Never use `MaxForce = math.huge` on `LinearVelocity` (causes collision explosions); scale finite `MaxForce = max(8000, AssemblyMass * Gravity * 4.5)`. Disable `FallingDown` and `Ragdoll` locally while flying.
- **`KeyframeSequence` Rules:** Top-level `HumanoidRootPart` Pose has `Weight = 0`; zero translation on limbs; **never legacy `Cubic`** (reversed — always `CubicV2` or `Linear`); keep segments `< 120°` (add midpoint breakdown keys on big swings like `FlyTakeoff` and `FlyBoostStart`); exact first==last key on loops; map `AnimationPriority.Core` (`1000`) to `-1` when sorting.
- **Edit-Mode `Animator:StepAnimations` Trap:** `Animator:LoadAnimation()` loads asynchronously in Edit mode — always wait for `track.Length > 0` before calling `StepAnimations(1/60)` or transforms stay `CFrame.identity`.
- **Luau Typecast Syntax Trap:** Leading `;(expr :: any).Prop = val` immediately after `then` triggers a Luau parse error (`Expected identifier when parsing expression, got ';'`). Assign to a typed local (`local jAny: any = joint; jAny.Transform = ...`) instead.

## 5. Layered VFX Craft Rules Verified
- Stack 2D textured `ParticleEmitter`s / `Trail`s rather than neon primitive spheres.
- Preload all texture IDs via `ContentProvider:PreloadAsync`.
- Always call `Trail:Clear()` right before enabling trails to avoid teleport streaks.
- Keep smoke/dust at `LightEmission <= 0.12` and `LightInfluence = 0.18..0.25` so bright lighting/Bloom never washes them into white blobs, and offset ground dust emitters upward by ~half particle radius to prevent floor bisection.
- Set `FlipbookLayout = Enum.ParticleFlipbookLayout.Grid4x4` (`OneShot`) on `Streaks` (`16867530947`), `InkSmoke` (`11822996479`), `StylizedSmoke` (`16867354344`), `ImpactRing` (`115257157082446`), `FlashImpact` (`14379744080`), and `ShockSheet` (`16477162837`).
- Drive flight aura, wind-swirl slipstream, speed streaks, and trail lifetime continuously from `speedRatio = clamp((speed - 16) / (BoostSpeed - 16), 0, 1)`.
