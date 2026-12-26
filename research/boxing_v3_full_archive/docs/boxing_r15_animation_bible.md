# AAA Roblox R15 Boxing Animation Engineering Bible (60 FPS)

> **Target Platform:** Roblox R15 Blocky Rig (`HipHeight = 2.0`, `HumanoidRootPart` center at `Y = 3.0` studs above canvas, total standing height `~5.2` studs)  
> **Timeline Standard:** Locked **60 FPS** (`1 frame = 16.667 ms`)  
> **Coordinate & Sign Convention (Verified Right-Hand Rule in Roblox Local Joint Space):**
> - **Axes:** `+X` = Right, `-X` = Left, `+Y` = Up, `-Y` = Down, `-Z` = Forward (toward opponent), `+Z` = Backward.
> - **Joint `Pose.CFrame` (`Motor6D.Transform`):** `Part1.CFrame = Part0.CFrame * C0 * Transform * C1:Inverse()`. Standard R15 blocky `C0`/`C1` have identity orientation, so `Pose.CFrame` Euler angles `(rx, ry, rz)` act directly in parent local axes:
>   - **`LowerTorso` / `UpperTorso` / `Head`:**
>     - `rx < 0` = pitch **Forward** (bow / tuck chin); `rx > 0` = pitch **Backward** (lean back / chin up)
>     - `ry < 0` = yaw **Right** (CW from above -> **Orthodox bladed**, left shoulder forward `-Z`, right side back `+Z`); `ry > 0` = yaw **Left** (CCW from above -> squares up / rotates right side forward)
>     - `rz > 0` = roll/tilt **Left** (`-X`); `rz < 0` = roll/tilt **Right** (`+X`)
>   - **Arms (`LeftUpperArm` / `RightUpperArm`, hanging along `-Y` at rest):**
>     - `rx > 0` = flex arm **Forward & Up** (toward `-Z`); `rx < 0` = extend arm **Backward**
>     - `LeftUpperArm`: `ry < 0` = internal rotation (forearm crosses inward `+X`), `rz < 0` = abduct flare outward (`-X`), `rz > 0` = adduct tuck inward (`+X`)
>     - `RightUpperArm`: `ry > 0` = internal rotation (forearm crosses inward `-X`), `rz > 0` = abduct flare outward (`+X`), `rz < 0` = adduct tuck inward (`-X`)
>   - **Elbows (`LeftLowerArm` / `RightLowerArm`):**
>     - `rx > 0` = flex/bend elbow forward-up (`0°` = straight, `+95°` = 90° guard/hook bend, `+125°` = tight high guard)
>     - Forearm Pronation/Supination (`LowerArm` / `Hand` `ry` when arm is raised forward):
>       - **Left arm pronation (palm down):** `ry = -75° to -90°`; **neutral (thumb up):** `ry = 0°`; **supination (palm up):** `ry = +75°`
>       - **Right arm pronation (palm down):** `ry = +75° to +90°`; **neutral (thumb up):** `ry = 0°`; **supination (palm up):** `ry = -70° to -90°`
>   - **Legs (`LeftUpperLeg` / `RightUpperLeg`, `LowerLeg`, `Foot`):**
>     - `UpperLeg rx > 0` = hip flexion (thigh swings forward `-Z`); `rx < 0` = hip extension (thigh back `+Z`)
>     - `LowerLeg rx < 0` = knee flexion (shin bends backward `+Z`, e.g., `-35°` athletic bend, `-85°` deep weave)
>     - `Foot rx < 0` = plantarflexion (toes down / **heel lift**); `Foot rx > 0` = dorsiflexion (toes up)
> - **Roblox Easing API Rule:** **NEVER use deprecated `Enum.PoseEasingStyle.Cubic`** (it has an In/Out direction inversion bug between Studio Editor and Runtime). Always use **`Enum.PoseEasingStyle.CubicV2`**, **`Linear`**, **`Constant`**, or **`Elastic`** (sparingly for micro-settle/whip). For quartic/quintic fighting-game acceleration curves (extreme snap), either use `CurveAnimation` (`FloatCurve` cubic tangents) or insert a **1–2 frame mid-acceleration breakdown key** with `CubicV2 / In` -> `Linear` -> `CubicV2 / Out`!

---

## 1. Real-World Boxing Biomechanics & R15 Landmark Geometry

### 1.1 Default R15 Blocky Landmarks (Relative to `HumanoidRootPart` Center `(0, 0, 0)`)
| Landmark | Coordinates `(X, Y, Z)` in Studs | Notes |
|---|---|---|
| Ground / Canvas Plane | `(0, -3.00, 0)` | `HipHeight = 2.0` + half HRP height (`1.0`) |
| Ankle Pivots (Standing) | `(±0.50, -2.60, 0)` | Foot height `0.40`, bottom at `-3.00` |
| Hip Pivots | `(±0.50, -0.60, 0)` | Bottom of `LowerTorso` |
| Waist Joint (`LowerTorso -> UpperTorso`) | `(0, -0.20, 0)` | Core rotational torque hinge |
| Shoulder Pivots | `(±1.35, +0.85, 0)` | Torso edge `±1.0`, arm width `1.0` |
| Chin / Neck Pivot | `(0, +1.10, -0.35)` | Target to protect behind lead shoulder |
| Eye / Temple Line | `(0, +1.60, -0.55)` | Head center `(0, +1.60, 0)`, size `1.2³` |
| Opponent Chin (Combat Range) | `(0, +1.20, -2.85 to -3.15)` | Straight punch target |
| Opponent Temple (Hook Range) | `(+0.10, +1.25, -2.25 to -2.55)` | Curved mid-range target |
| Opponent Liver (Opponent's Right Ribs = Our Left `-X`) | `(-0.22, +0.35, -2.15 to -2.40)` | Shovel-hook target (`45°` upward diagonal) |

### 1.2 Exact Orthodox Fighting Stance Anatomy (Neutral Base Pose — Frame 0 of Every Clip)
All animations **must start and end in this exact canonical stance** (or clean stance-offset transitions) so animation blending and combo cancels have zero pop.

- **Foot Base ("Two-Track" Stagger — Never Tightrope):**
  - **Lead (Left) Foot:** `(-0.62, -2.80, -0.78)` — angled **35°–42° inward** (`LeftUpperLeg ry = -20°`, `LeftFoot ry = -15°` relative to bladed hips so global foot yaw ≈ `-38°`). Flat-to-ball contact, knee flexed softly.
  - **Rear (Right) Foot:** `(+0.72, -2.72, +0.82)` — shoulder-width lateral offset (`1.34` studs track width), angled **45° right** (global yaw ≈ `-45°`), **rear heel lifted `0.15` studs off canvas** (`RightFoot rx = -18°`) like a loaded piston.
  - **Weight Distribution:** **52% Rear / 48% Lead** (balanced counter-ready; shifts dynamically between 60/40 and 40/60 during rhythm bounce).
- **Ground-Lock Pelvis Height Formula:**
  $$\Delta Y_{\text{LowerTorso}} \approx L_{\text{upper}}(\cos \alpha - 1) + L_{\text{lower}}(\cos(\alpha - \beta) - 1) - \Delta Y_{\text{stagger}}$$
  For the neutral orthodox stance: **`LowerTorso.Position = (0, -0.22, +0.05)`**.
- **Pelvis & Spine Curvature (Bladed Profile + C-Curve):**
  - `LowerTorso`: `rx = -6°` (subtle athletic forward hinge), `ry = -38°` (bladed right side back), `rz = +3°` (slight weight into lead hip).
  - `UpperTorso` (`Waist`): `rx = -10°` (thoracic C-curve crunch protecting solar plexus), `ry = -6°` (total shoulder blade angle = **-44°**), `rz = -3°` (levels shoulders slightly while keeping lead shoulder subtly elevated).
  - `Head` (`Neck`): `rx = -14°` (**chin tucked tightly down into collarbone/lead deltoid!**), `ry = +42°` (eyes locked dead-center down `-Z` over lead brow), `rz = -4°`.
- **Leg Joint Angles (Orthodox Base):**
  - `LeftUpperLeg`: `(+28°, +10°, -8°)` | `LeftLowerLeg`: `(-36°, 0°, 0°)` | `LeftFoot`: `(+8°, 0°, +6°)`
  - `RightUpperLeg`: `(-14°, -12°, +10°)` | `RightLowerLeg`: `(-28°, 0°, 0°)` | `RightFoot`: `(-18°, 0°, -8°)` *(heel up!)*
- **Guard Arm Angles & Hand Targets (Zero Blocky Clipping!):**
  - **Lead (Left) Arm:** Fist forward at eye/cheek level `(-0.52, +1.06, -1.28)`, elbow tucked over ribs `(-0.88, +0.28, -0.70)` with `12°` outward clearance so blocky arm doesn't pierce `UpperTorso`:
    - `LeftUpperArm`: `(+54°, -18°, -14°)` | `LeftLowerArm`: `(+92°, -15°, 0°)` | `LeftHand`: `(-6°, -20°, 0°)` (semi-pronated inward, lead shoulder naturally elevated to shield left jaw).
  - **Rear (Right) Arm:** Fist glued near right cheekbone/jaw `(+0.48, +1.04, -0.68)`, elbow tight over right floating ribs `(+0.82, +0.22, -0.10)`:
    - `RightUpperArm`: `(+34°, +24°, +12°)` | `RightLowerArm`: `(+118°, +10°, 0°)` | `RightHand`: `(+4°, +10°, 0°)` (palm facing inward toward right cheek).

### 1.3 Ground-Up Kinetic Chain & Pro Style DNA
Real elite boxing power follows strict **proximal-to-distal kinematic sequencing** (confirmed by 3D mocap & force-plate studies):
$$\text{Ground Reaction Force (Foot Pivot)} \xrightarrow{+1\text{–}2\text{f}} \text{Pelvis (`LowerTorso`)} \xrightarrow{+2\text{–}3\text{f}} \text{Thorax (`UpperTorso`)} \xrightarrow{+1\text{–}2\text{f}} \text{Shoulder Protraction} \xrightarrow{+1\text{–}2\text{f}} \text{Elbow/Fist Whip}$$
- **X-Factor (Hip-Shoulder Separation):** On power punches (Cross, Hook, Uppercut), `LowerTorso` rotates **20°–35° ahead** of `UpperTorso` for **2–3 frames**, visibly coiling the blocky waist seam like a torsion spring before `UpperTorso` violently snaps through to catch up!
- **Style Influences Integrated:**
  - **Muhammad Ali (Idle / Footwork):** Elastic calf-spring pendulum bounce (stretch-shortening cycle on the balls of the feet) keeping COM lively and zero-telegraph.
  - **Mike Tyson (Peek-a-Boo / Slips / Uppercut-Hook):** High cheekbone guard, squared-up pendulum weight transfers during rolls, deep knee-driven level changes keeping eyes locked forward, explosive upward hip torque on uppercuts.
  - **Canelo Álvarez / Gervonta Davis (Hooks & Liver Shot):** Outside angle step + heavy front-foot load, compact tucked-elbow shovel trajectory (`45°`) on body hooks, compressed devastating torque on uppercuts.
  - **Floyd Mayweather (Pull-Counter / Shoulder Roll):** Diagonal rear hip hinge rather than leaning the lower back straight backward; lead deltoid acts as an angled deflection ramp while eccentrically loading the right hip for an instant Cross counter.

---

## 2. AAA Fighting Game Animation Principles (SF6 / Tekken 8 / Fight Night / Ippo / UBG)

### 2.1 The 5-Phase 60 FPS Combat Cadence
Real-world punches take 300–550ms from first muscle firing, but AAA 60 FPS fighting games compress startup for game feel while amplifying visual readability:
| Archetype | Startup / Antic (Frames) | Snap / Acceleration (Frames) | Active / Apex Hold (Frames) | Overshoot / Follow-Thru (Frames) | Recovery / Recoil (Frames) | Total Clip (60 FPS) |
|---|---|---|---|---|---|---|
| **Fast Lead Jab (1)** | `f0–f4` (4f / 67ms) | `f4–f7` (3f) | `f7–f9` (2f hold) | `f9–f11` (2f) | `f11–f21` (10f) | **21f (0.35s)** |
| **Heavy Rear Cross (2)** | `f0–f7` (7f / 117ms) | `f7–f11` (4f) | `f11–f14` (3f hold) | `f14–f17` (3f) | `f17–f32` (15f) | **32f (0.53s)** |
| **Devastating Lead Hook (3)** | `f0–f9` (9f / 150ms) | `f9–f13` (4f) | `f13–f16` (3f hold) | `f16–f20` (4f) | `f20–f36` (16f) | **36f (0.60s)** |
| **Explosive Rear Uppercut (6)** | `f0–f10` (10f / 167ms) | `f10–f14` (4f) | `f14–f17` (3f hold) | `f17–f21` (4f) | `f21–f38` (17f) | **38f (0.63s)** |
| **Lead Liver Hook (3b)** | `f0–f8` (8f / 133ms) | `f8–f12` (4f) | `f12–f15` (3f hold) | `f15–f19` (4f) | `f19–f34` (15f) | **34f (0.57s)** |
| **Slip Left / Right** | `f0–f2` (2f micro-dip) | `f2–f7` (5f fast evade) | `f7–f14` (7f i-frame hold/coil) | — | `f14–f24` (10f snap-back) | **24f (0.40s)** |
| **Bob & Weave (U-Roll)** | `f0–f4` (4f drop) | `f4–f14` (10f U-sweep) | `f14–f18` (4f counter coil) | — | `f18–f28` (10f rise) | **28f (0.47s)** |

### 2.2 Anti-Noodle & Blocky R15 Readability Rules (Non-Negotiable!)
1. **Kill Default Smooth Splines ("Noodle Killer"):** Never use `CubicV2 / InOut` across an entire punch. Use **sharp S-broken contrast**:
   - **Anticipation:** `CubicV2 / Out` (quick coil into tension, lingering at peak load for 1–2 frames).
   - **Launch / Snap (2–4 frames):** `CubicV2 / In` (violent acceleration) or `Linear` over 2–3 frames with a 1-frame **breakdown pose** at 35% extension (`f_snap - 2`) and 85% extension (`f_snap - 1`) — simulating a quartic $t^4$ curve!
   - **Impact / Apex Accent (2–3 frames):** Micro-push (`+0.08` to `+0.15` studs forward, `+3°` extra torso twist) using `Linear` or `CubicV2 / Out` — **never completely frozen dead static** ("moving hold" keeps kinetic tension alive, just like SF6/Tekken/Ippo!).
   - **Recoil / Recovery:** `CubicV2 / Out` (brisk pull-back off the target, slowing smoothly into settled guard with 2–3 frames of torso/head settling overlap).
2. **Distinct Strike-vs-Return Arcs (Anti-Robot Rule):**
   - Never reverse keyframes (`A -> B -> A`)! A reversed punch looks robotic and flat.
   - **Straight punches (Jab/Cross):** Strike straight down the pipe at chin height (`Y = +1.18`); recoil drops slightly `0.12–0.18` studs on the pull-back (`Y = +1.02`) and tracks elbows-down along the defensive cheek line before locking back into guard.
   - **Hooks:** Strike sweeps wide horizontal at shoulder plane (`Y = +1.25`); follow-through carries across centerline (`X = +0.55`), then loops *down-and-in* (`Y = +0.85 -> +1.06`) like a tight teardrop back to the left cheek!
   - **Uppercut:** Drops to hip (`Y = +0.05`), whips straight up through centerline (`Y = +1.42`), then breaks outward-and-down into right cheek guard (`X = +0.55, Y = +1.04`).
3. **Blocky R15 Silhouette Amplification:**
   - Blocky avatars lack fingers, pectoral flexion, and neck tendons. **80% of power readability comes from `LowerTorso` vs `UpperTorso` twist contrast, asymmetric non-striking guard lock, and negative-space framing!**
   - **Opposite Hand Counter-Lock (Anti-Twinning):** Whenever one arm strikes, the non-striking glove MUST lock tighter to the cheekbone (`+6°` elbow tuck, slightly pulled back) — this creates a sharp **bow-and-arrow silhouette** that reads instantaneously from any 3D camera angle.
   - **Elbow Clearance Margin:** Maintain `≥10°–14°` abduction (`rz`) on tucked elbows so `LowerArm` block edges kiss rather than Z-fight/clip through `UpperTorso`.
   - **Virtual Smear / Hyper-Extension Cheat:** On the 1 frame right before impact (`f_apex - 1`), push the striking `UpperArm` position offset forward `0.10–0.15` studs (`Pose.CFrame` translation on `UpperArm` or `LowerArm` along `-Y`) and return it to `0` on `f_apex + 1`. This subtle 1-frame limb elongation sells Hajime no Ippo / UBG whip velocity without breaking blocky proportions!
4. **Combo Chaining & Elasticity Rule:**
   - In multi-punch combos, **the follow-through of Punch N IS the anticipation coil of Punch N+1!**
   - Example (`1-2-3-2`): Cross (2) drives 80% weight onto the lead leg and rotates `UpperTorso` to `+26°` (left) -> that EXACT end-state has the lead hip compressed and left shoulder pulled back, meaning Lead Hook (3) needs **only 3 frames of micro-load** instead of 9!

---

## 3. Complete Move-by-Move 60 FPS Engineering Specifications

> **Angle Format:** `(rx, ry, rz)` in degrees (`CFrame.Angles` order; use `CFrame.fromOrientation(rad(rx), rad(ry), rad(rz))` or `YXZ` consistently so Yaw doesn't gimbal-skew Pitch!).  
> **Hand Target Format:** `(X, Y, Z)` in studs relative to `HumanoidRootPart` center.

---

### Move A: Boxing Idle / Rhythm Bounce (Loop: 48 Frames = 0.80s @ 60 FPS, ~150 BPM Fight Rhythm)
**Biomechanics:** Ali calf-spring pendulum bounce blended with Tyson active head-slot rhythm. Two micro-bounces per 48f cycle (`24f` per beat), asymmetric weight transfer (`Rear 56% -> Lead 54% -> Rear 56%`), subtle breathing chest expansion, micro shoulder-roll and tiny 0.12-stud head weave off centerline so the fighter looks alive, coiled, and predatory.

| Frame | Time (s) | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Guard Hand Targets (L / R) | Foot Action | Easing (`-> Next`) |
|---|---|---|---|---|---|---|---|---|
| **f0** | 0.000 | Beat 1 Bottom (Rear-Loaded) | `(0.04, -0.24, +0.08)` / `(-6, -40, +2)` | `(-10, -6, -2)` | `(-14, +44, -4)` | L `(-0.52, +1.05, -1.26)` / R `(+0.48, +1.03, -0.66)` | Both balls grounded; Rear heel `+0.16` | `CubicV2 / Out` |
| **f6** | 0.100 | Up-Spring Float | `(0.00, -0.14, +0.02)` / `(-4, -37, +1)` | `(-8, -5, -1)` | `(-12, +41, -2)` | L `(-0.50, +1.13, -1.30)` / R `(+0.47, +1.10, -0.70)` | Knees straighten `8°`; ankles spring (`L -4°`, `R -24°`) | `CubicV2 / In` |
| **f12** | 0.200 | Beat 2 Bottom (Lead-Loaded + Micro-Slip L) | `(-0.08, -0.26, -0.06)` / `(-8, -34, +5)` | `(-12, -3, +4)` | `(-16, +36, +2)` | L `(-0.56, +1.02, -1.36)` / R `(+0.42, +1.00, -0.74)` | Weight 54% Lead; Left knee `-40°`, Right knee `-26°` | `CubicV2 / Out` |
| **f18** | 0.300 | Up-Spring + Lead Shoulder Roll | `(-0.02, -0.15, +0.00)` / `(-5, -39, +2)` | `(-9, -7, -2)` | `(-13, +44, -3)` | L `(-0.48, +1.14, -1.24)` / R `(+0.50, +1.11, -0.66)` | Lead shoulder rolls `+5°` up/in; slight exhale | `CubicV2 / In` |
| **f24** | 0.400 | Beat 3 Bottom (Rear-Loaded + Micro-Slip R) | `(+0.09, -0.25, +0.10)` / `(-6, -43, -3)` | `(-11, -8, -5)` | `(-15, +48, -6)` | L `(-0.46, +1.04, -1.20)` / R `(+0.52, +1.02, -0.62)` | Weight 58% Rear; Rear knee `-34°`, Lead knee `-30°` | `CubicV2 / Out` |
| **f30** | 0.500 | Up-Spring Float | `(+0.02, -0.14, +0.04)` / `(-4, -38, +1)` | `(-8, -5, -1)` | `(-12, +42, -2)` | L `(-0.52, +1.13, -1.29)` / R `(+0.48, +1.10, -0.69)` | Elastic calf rebound | `CubicV2 / In` |
| **f36** | 0.600 | Beat 4 Bottom (Centered Ready) | `(-0.04, -0.24, -0.02)` / `(-7, -36, +4)` | `(-11, -4, +2)` | `(-15, +39, 0)` | L `(-0.54, +1.04, -1.34)` / R `(+0.45, +1.02, -0.72)` | Even 50/50 compression, guard tight | `CubicV2 / Out` |
| **f42** | 0.700 | Up-Spring Float (Loop Prep) | `(+0.01, -0.15, +0.04)` / `(-5, -39, +2)` | `(-9, -6, -1)` | `(-13, +43, -3)` | L `(-0.51, +1.12, -1.27)` / R `(+0.48, +1.09, -0.67)` | Re-loading rear ball | `CubicV2 / In` |
| **f48** | 0.800 | Exact Loop Match (`= f0`) | `(0.04, -0.24, +0.08)` / `(-6, -40, +2)` | `(-10, -6, -2)` | `(-14, +44, -4)` | Identical to `f0` | Identical to `f0` | — |

- **Overlapping Action Offset:** Lag `LeftUpperArm`/`RightUpperArm` and `Head` vertical bounce by **+2 frames** relative to `LowerTorso` (`Head` & gloves reach highest point at `f8, f20, f32, f44`, lowest at `f2, f14, f26, f38`)! That 2-frame drag is the #1 secret to fluid, living AAA idle weight.

---

### Move B: Boxing Footwork — Guard Step-In & Lead Pivot (22 Frames = 0.37s)
**Biomechanics:** Never cross the feet! Moving forward: lead foot glides low (`0.08` stud hover) `0.75` studs forward off a rear-foot push (`f0–f8`), rear foot immediately drags/snaps `0.75` studs to restore exact stance width (`f8–f16`), optional 30° lead-foot pivot (`f12–f20`) whips the rear leg around an arc to cut an angle. Guard stays frozen high; hips stay level (no bobbing up on entry).

| Frame | Phase | `LowerTorso` Pos / Rot | Legs & Foot Pivot Specs | Upper Body & Guard | Easing |
|---|---|---|---|---|---|
| **f0** | Stance Load | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | Base orthodox; rear calf pushes (`RightFoot rx = -28°`) | Guard locked tight; chin down | `CubicV2 / In` |
| **f5** | Rear Push / Lead Glide | `(-0.04, -0.26, -0.28)` / `(-9, -36, +4)` | Lead leg extends forward (`LeftUpperLeg +42°`, `LowerLeg -24°`), foot skims `0.08` studs off floor; rear leg drives straight (`RightUpperLeg -26°`, `LowerLeg -14°`) | Slight `+3°` forward torso crunch to stay low under jabs | `Linear` |
| **f10** | Lead Plant (Ball of Foot) | `(-0.06, -0.28, -0.52)` / `(-8, -32, +5)` | Lead foot plants solidly (weight 65% lead); rear knee bends (`-44°`) pulling rear foot forward | Micro-dip in hands (`-0.06 Y`) from plant shock (2f lag) | `CubicV2 / Out` |
| **f16** | Rear Slide + Pivot Cut | `(0.00, -0.24, -0.62)` / `(-6, -42, +2)` | Lead foot pivots **-25° CW** on ball (`LeftFoot` anchor); rear foot swings laterally `+0.45` studs to square new angle | Shoulders stay bladed `-44°` toward new centerline | `CubicV2 / Out` |
| **f22** | Settled Stance | `(0, -0.22, -0.65)` (or `0` for in-place loop) | Full orthodox base re-established (`52/48` split) | Guard crisp, ready to fire | — |

---

### Move C: Crisp Lead Jab — "1" (21 Frames = 0.35s)
**Biomechanics:** Low-commitment linear piston. Rear foot pushes `0.25` studs forward as lead foot micro-steps (`f0–f6`). Minimal hip windup (no telegraph!); lead shoulder surges forward and **rises to shield the left chin**, forearm executes **corkscrew pronation** (`-85°` palm-down) in the final 2 frames before impact (`f5–f7`), locking elbow straight (~`10°` micro-bend to avoid hyperextension). Right hand stays **welded to right cheekbone**. Recoil snaps back slightly lower than strike plane along the guard track.

| Frame | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Striking Arm (Left) Joints | Left Fist Target `(X,Y,Z)` | Guard Arm (Right) | Feet / Weight | Easing |
|---|---|---|---|---|---|---|---|---|---|
| **f0** | Neutral Stance | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | UA `(54, -18, -14)` / LA `(92, -15, 0)` / H `(-6, -20, 0)` | `(-0.52, +1.06, -1.28)` | Glued cheek `(+0.48, +1.04, -0.68)` | 52R / 48L | `CubicV2 / Out` |
| **f3** | Micro-Antic & Rear Push | `(-0.02, -0.26, -0.04)` / `(-8, -42, +4)` | `(-11, -8, -4)` | `(-15, +48, -5)` | UA `(50, -20, -10)` / LA `(98, -10, 0)` *(elbow stays inline, NO flare!)* | `(-0.48, +1.02, -1.16)` | Tightens `(+0.45, +1.05, -0.64)` | Rear heel pushes (`R Foot -26°`), Lead steps `-0.12 Z` | `CubicV2 / In` |
| **f5** | Mid-Snap Breakdown | `(-0.04, -0.25, -0.18)` / `(-9, -32, +4)` | `(-12, -2, -2)` | `(-16, +34, -4)` | UA `(74, -8, -4)` / LA `(48, -45, 0)` / H `(0, -45, 0)` *(starting corkscrew)* | `(-0.22, +1.12, -2.05)` | Locked to cheek | Lead step landing (`-0.25 Z`), hips lead chest by `2f` | `Linear` |
| **f6** | Pre-Impact Smear Frame | `(-0.05, -0.24, -0.24)` / `(-10, -24, +3)` | `(-13, +4, 0)` | `(-17, +22, -6)` | UA `(88, +4, +4)` *(+0.12 Z smear reach)* / LA `(12, -78, 0)` / H `(-8, -75, 0)` | `(-0.04, +1.20, -2.88)` | Right elbow tucked tighter `(+0.75, +0.24, -0.05)` | Weight 65% Lead; Left foot plants flat on impact | `Linear` |
| **f7** | **ACTIVE IMPACT SNAP** | `(-0.05, -0.24, -0.26)` / `(-10, -22, +3)` | `(-14, +8, +2)` | `(-18, +16, -8)` *(chin buried behind left shoulder!)* | UA `(92, +8, +6)` / LA `(8, -88, 0)` / H `(-10, -85, 0)` *(full palm-down pronation)* | **`(0.00, +1.22, -3.02)`** | Welded right jaw `(+0.44, +1.06, -0.58)` | Front ball planted, rear heel up `-24°` | `Linear` |
| **f9** | **Moving Apex Hold (+2f)** | `(-0.05, -0.24, -0.28)` / `(-10, -20, +3)` | `(-14, +10, +3)` | `(-18, +13, -8)` | UA `(93, +9, +7)` / LA `(6, -90, 0)` / H `(-12, -88, 0)` *(micro push-thru)* | `(0.00, +1.23, -3.08)` | Welded right jaw | Solid ground lock | `CubicV2 / Out` |
| **f12** | Fast Recoil (Lower Track) | `(-0.03, -0.24, -0.18)` / `(-8, -30, +3)` | `(-12, 0, 0)` | `(-16, +30, -5)` | UA `(66, -12, -8)` / LA `(68, -40, 0)` / H `(-4, -35, 0)` *(distinct lower return arc!)* | `(-0.34, +1.00, -1.92)` | Holds cheek | Rear leg pulls COM back | `CubicV2 / Out` |
| **f17** | Guard Snap-Lock | `(0.00, -0.22, +0.02)` / `(-6, -39, +3)` | `(-10, -7, -3)` | `(-14, +44, -4)` | UA `(52, -20, -14)` / LA `(96, -15, 0)` *(tiny 4° recoil overshoot)* | `(-0.54, +1.04, -1.24)` | Base | 53R / 47L | `CubicV2 / Out` |
| **f21** | Settle (`= f0`) | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | Base guard | `(-0.52, +1.06, -1.28)` | Base | 52R / 48L | — |

---

### Move D: Heavy Rear Cross / Straight Right — "2" (32 Frames = 0.53s)
**Biomechanics:** Highest linear impact force. Initiated violently from the **rear foot**: rear heel lifts high (`-38°`) and pivots inward **+55° CCW** ("squishing the bug"), driving right knee inward/down and shooting `LowerTorso` CCW **2–3 frames ahead** of `UpperTorso` (**30° X-factor separation** at `f8`!). Weight crashes from `55% Rear` -> **`82% Lead`**. Lead hand pulls back tightly to protect left jaw/cheek as left shoulder pulls rearward (acting as rotational counterweight). Right forearm pronates `+88°` palm-down on impact; right shoulder buries right chin.

| Frame | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Striking Arm (Right) Joints | Right Fist Target `(X,Y,Z)` | Non-Striking (Left) | Feet / Pivot Specs | Easing |
|---|---|---|---|---|---|---|---|---|---|
| **f0** | Neutral Stance | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | UA `(34, +24, +12)` / LA `(118, +10, 0)` / H `(4, +10, 0)` | `(+0.48, +1.04, -0.68)` | Base guard `(-0.52, +1.06, -1.28)` | 52R / 48L | `CubicV2 / Out` |
| **f5** | Coil Load (Rear Hip Compress) | `(+0.06, -0.30, +0.12)` / `(-8, -48, -4)` | `(-12, -14, -5)` *(total -62° windup)* | `(-15, +60, -2)` | UA `(28, +26, +14)` / LA `(124, +8, 0)` *(kept tight, NO cocking hand back!)* | `(+0.54, +0.96, -0.52)` | Extends slightly `-0.10 Z` as range-finder | Weight 65% Rear; Rear knee loads `-38°`, ankle coils `-28°` | `CubicV2 / In` |
| **f8** | **X-Factor Whip (Hips Lead +28°!)** | `(-0.04, -0.28, -0.14)` / `(-11, -6, +6)` *(hips surged +42°!)* | `(-13, -28, -2)` *(chest still lagged at -34° global!)* | `(-16, +34, +3)` | UA `(56, +18, +10)` / LA `(96, +25, 0)` | `(+0.42, +1.04, -1.22)` | Snapping back to left cheek | **Rear foot pivots +45° CCW** on ball, heel shoots up (`R Foot -42°`), right knee drives inward (`R UpperLeg ry +24°`) | `Linear` |
| **f10** | Pre-Impact Smear | `(-0.08, -0.26, -0.30)` / `(-13, +16, +8)` | `(-15, +8, +4)` *(thorax explodes past!)* | `(-18, -22, +6)` | UA `(86, -4, -4)` *(+0.15 smear)* / LA `(22, +74, 0)` / H `(-6, +72, 0)` | `(+0.08, +1.18, -2.72)` | **Welded to left jaw** `(-0.46, +1.04, -0.78)` | Weight **80% Lead** (Left knee `-42°`), rear leg extended straight (`R LowerLeg -14°`, heel high) | `Linear` |
| **f11** | **ACTIVE IMPACT SNAP** | `(-0.10, -0.26, -0.36)` / `(-14, +24, +8)` | `(-16, +20, +6)` *(total +44° CCW — 82° total turn!)* | `(-19, -40, +8)` *(chin hidden behind right shoulder!)* | UA `(94, -10, -8)` / LA `(8, +88, 0)` / H `(-10, +88, 0)` *(full pronation lock)* | **`(-0.04, +1.20, -3.16)`** | Left glove glued left jaw `(-0.48, +1.05, -0.70)`, left shoulder pulled back | Rear foot fully pivoted (`+55°`), ball anchored, weight 85% Lead | `Linear` |
| **f14** | **Moving Apex Hold (+3f)** | `(-0.11, -0.27, -0.40)` / `(-15, +28, +9)` | `(-17, +23, +7)` | `(-20, -47, +8)` | UA `(96, -12, -9)` / LA `(6, +90, 0)` / H `(-12, +90, 0)` | `(-0.06, +1.21, -3.24)` | Glued left jaw | Full committed lean over lead thigh (head stays behind lead toe!) | `CubicV2 / Out` |
| **f17** | Follow-Through / Weight Catch | `(-0.08, -0.28, -0.32)` / `(-13, +16, +6)` | `(-15, +12, +4)` | `(-18, -26, +5)` | UA `(74, +6, +2)` / LA `(64, +45, 0)` *(drops `0.15 Y` on return arc)* | `(+0.22, +1.02, -2.05)` | Starts sliding back to lead guard | Lead quad pushes body back to center | `CubicV2 / Out` |
| **f24** | Rapid Recoil to Guard | `(-0.02, -0.24, -0.06)` / `(-8, -26, +2)` | `(-11, -2, -1)` | `(-15, +28, -2)` | UA `(42, +22, +12)` / LA `(112, +14, 0)` | `(+0.48, +1.02, -0.84)` | Extending to `-1.18 Z` | Rear heel drops back to `-20°`, rear foot unwinds `-45°` | `CubicV2 / Out` |
| **f28** | Overshoot Settle | `(+0.02, -0.21, +0.07)` / `(-5, -40, +3)` | `(-9, -7, -3)` | `(-13, +45, -4)` | UA `(32, +25, +12)` / LA `(121, +10, 0)` | `(+0.50, +1.05, -0.65)` | Base | 54R / 46L | `CubicV2 / Out` |
| **f32** | Neutral (`= f0`) | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | Base | `(+0.48, +1.04, -0.68)` | Base | 52R / 48L | — |

---

### Move E: Devastating Lead Hook — "3" (36 Frames = 0.60s)
**Biomechanics:** Pure horizontal rotational whip (Canelo / Tyson short-mid power hook). Weight loads aggressively onto the **lead leg** (`70% Lead`, `UpperTorso` coils CCW `+18°` to load left oblique). Then the **lead foot pivots CW (`-50°`)** while weight whips violently BACK onto the **rear leg** (`65% Rear`), snapping the lead hip backward/right **2–3 frames before the chest**. Lead elbow elevates to exact shoulder plane (`Y ≈ +1.22`) at a locked **90°–100° horizontal arc** (elbow stays level with wrist; thumb-up / semi-pronated `-25°` so knuckles align cleanly with radius/ulna). Right hand stays glued to right cheek to block counter-hooks. Follow-through cuts across centerline (`X = +0.58`) then loops down-and-back into guard.

| Frame | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Striking Arm (Left) Joints | Left Fist Target `(X,Y,Z)` | Non-Striking (Right) | Feet / Pivot Specs | Easing |
|---|---|---|---|---|---|---|---|---|---|
| **f0** | Neutral Stance | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | Base guard | `(-0.52, +1.06, -1.28)` | Base cheek guard | 52R / 48L | `CubicV2 / Out` |
| **f6** | Lead-Side Coil Load | `(-0.14, -0.34, -0.18)` / `(-11, -18, +8)` | `(-13, +12, +6)` *(coiled CCW over lead thigh!)* | `(-16, +8, +4)` | UA `(46, -24, -22)` / LA `(96, 0, 0)` *(elbow begins lifting slightly, NO huge backward chicken-wing!)* | `(-0.88, +0.98, -1.32)` | Glued tight to right jaw `(+0.44, +1.02, -0.74)` | **Weight 72% Lead**; Left knee deeply loaded `-48°`, Rear heel high `-24°` | `CubicV2 / Out` |
| **f9** | **Peak Tension / Elbow Plane Set** | `(-0.16, -0.35, -0.20)` / `(-11, -15, +9)` | `(-13, +15, +6)` | `(-16, +2, +4)` | UA `(62, -16, -68)` *(upper arm lifts to horizontal plane!)* / LA `(96, -15, 0)` | `(-1.26, +1.18, -1.25)` | Welded right jaw | Lead ball poised to spin | `CubicV2 / In` |
| **f11** | **Hip Whip (X-Factor +30°)** | `(-0.02, -0.26, -0.05)` / `(-8, -48, -2)` *(hips rip CW -33°!)* | `(-12, +14, +2)` *(shoulders lag at -34° global!)* | `(-15, +34, -2)` | UA `(74, -8, -76)` / LA `(94, -22, 0)` *(locked 90° lever arm!)* | `(-0.92, +1.22, -2.18)` | Tight cheek guard | **Lead foot pivots -50° CW** (heel pops out, `L Foot rx -26°, ry -45°`); Rear foot plants flat catching weight! | `Linear` |
| **f12** | Pre-Impact Smear Arc | `(+0.06, -0.24, +0.04)` / `(-6, -62, -6)` | `(-11, -12, -5)` *(thorax whips CW!)* | `(-14, +72, -5)` | UA `(82, +18, -72)` *(+0.12 arc smear)* / LA `(90, -28, 0)` / H `(-4, -25, 0)` *(thumb-up/semi-pronated)* | `(-0.28, +1.24, -2.48)` | Right elbow tight against ribs | Weight slams into **68% Rear**; Rear foot grounded flat (`R Foot rx +2°`) | `Linear` |
| **f13** | **ACTIVE IMPACT SNAP** | `(+0.10, -0.24, +0.08)` / `(-6, -68, -8)` | `(-10, -22, -7)` *(total -90° CW blast!)* | `(-14, +86, -6)` *(eyes still laser-locked `-Z`!)* | UA `(84, +34, -66)` / LA `(88, -30, 0)` / H `(-4, -28, 0)` *(elbow dead level with fist!)* | **`(+0.14, +1.25, -2.40)`** | Welded right cheek `(+0.46, +1.05, -0.60)` | Lead heel spun outward (`-55°`), rear leg braced strong | `Linear` |
| **f16** | **Moving Apex Hold (+3f)** | `(+0.12, -0.25, +0.10)` / `(-6, -72, -9)` | `(-10, -26, -8)` | `(-14, +92, -6)` | UA `(82, +44, -60)` / LA `(88, -32, 0)` | `(+0.42, +1.24, -2.12)` | Glued cheek | Rear glute absorbs rotational torque | `CubicV2 / Out` |
| **f20** | Follow-Through Arc | `(+0.13, -0.26, +0.12)` / `(-7, -74, -8)` | `(-11, -24, -7)` | `(-15, +92, -5)` | UA `(72, +52, -46)` / LA `(96, -20, 0)` *(fist sweeps across right chest)* | `(+0.58, +1.14, -1.68)` | Cheek guard | Weight 70% Rear | `CubicV2 / Out` |
| **f26** | Teardrop Loop Return | `(+0.05, -0.24, +0.08)` / `(-6, -54, -2)` | `(-10, -12, -4)` | `(-14, +64, -4)` | UA `(46, -6, -20)` / LA `(108, -12, 0)` *(loops DOWN under line of sight, then up to guard!)* | `(-0.28, +0.88, -1.24)` | Base | Lead heel settles back; weight shifting to 52/48 | `CubicV2 / Out` |
| **f32** | Guard Overshoot | `(-0.02, -0.21, +0.03)` / `(-5, -36, +4)` | `(-9, -5, -2)` | `(-13, +40, -4)` | UA `(56, -20, -14)` / LA `(90, -15, 0)` | `(-0.54, +1.08, -1.30)` | Base | Re-centered | `CubicV2 / Out` |
| **f36** | Neutral (`= f0`) | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | Base | `(-0.52, +1.06, -1.28)` | Base | 52R / 48L | — |

---

### Move F: Explosive Rear Uppercut — "6" (38 Frames = 0.63s)
**Biomechanics:** Gervonta Davis / Mike Tyson multi-planar vertical-rotational launch. Deep athletic level drop (`LowerTorso Y = -0.58`) combined with right-side tilt (`UpperTorso rz = -14°`) so the **right hand drops naturally by body dip** (NOT lazily dropping the arm from standing height!). Then BOTH knees violently extend UPWARD while rear foot pivots CCW (`+48°`), rocketing `LowerTorso` upward `+0.46` studs (`-0.58 -> -0.12`)! Right arm stays locked in a rigid **`90°–100°` supinated (`ry = -82°`, palm facing self/up)** J-hook lever, slicing vertically up through centerline under an opponent's guard from `Y = +0.10` to `Y = +1.45`!

| Frame | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Striking Arm (Right) Joints | Right Fist Target `(X,Y,Z)` | Non-Striking (Left) | Feet / Leg Drive | Easing |
|---|---|---|---|---|---|---|---|---|---|
| **f0** | Neutral Stance | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | Base guard | `(+0.48, +1.04, -0.68)` | Base guard | 52R / 48L | `CubicV2 / Out` |
| **f7** | Deep Level Dip (Right Load) | `(+0.14, -0.54, +0.08)` / `(-14, -50, -8)` | `(-16, -14, -14)` *(right shoulder dips low!)* | `(-8, +60, +10)` *(eyes stay locked straight ahead!)* | UA `(-10, +18, +20)` / LA `(104, -55, 0)` / H `(0, -60, 0)` *(elbow tucked by right hip, palm turning up)* | `(+0.86, +0.16, -0.66)` | Locks high over left temple `(-0.42, +0.90, -1.04)` | **Deep knee crouch:** L knee `-68°`, R knee `-72°`; Weight 68% Rear | `CubicV2 / Out` |
| **f10** | **Compressed Coiled Bottom** | `(+0.16, -0.58, +0.06)` / `(-15, -52, -10)` | `(-17, -16, -16)` | `(-6, +64, +12)` | UA `(-14, +16, +22)` / LA `(100, -75, 0)` / H `(+4, -75, 0)` *(palm fully up/in!)* | `(+0.84, +0.06, -0.78)` | Tight left temple | Spring bottom; rear ankle coiled `-32°` | `CubicV2 / In` |
| **f12** | **Explosive Upward Leg/Hip Drive** | `(+0.02, -0.32, -0.14)` / `(-6, -12, +4)` *(hips jump UP +0.26 & twist +40° CCW!)* | `(-10, -24, -8)` *(X-factor lag!)* | `(-12, +36, +4)` | UA `(+28, +18, +14)` / LA `(96, -82, 0)` *(scooping J-curve bottom!)* | `(+0.38, +0.48, -1.68)` | Pulls tight to left cheek | Both knees fire straight (`L -32°`, `R -26°`), rear foot pivots `+45°`, heel skyrockets `-44°` | `Linear` |
| **f13** | Pre-Impact Vertical Whip | `(-0.06, -0.16, -0.26)` / `(+2, +14, +10)` *(upward thoracic arch!)* | `(+2, +14, +8)` | `(-16, -24, -2)` | UA `(+74, +24, -4)` *(+0.12 upward smear)* / LA `(92, -85, 0)` | `(+0.04, +1.08, -2.18)` | Welded left cheek, left shoulder pulled back/down | Legs nearly full extension (`L -16°`, `R -12°`) | `Linear` |
| **f14** | **ACTIVE IMPACT APEX** | `(-0.08, -0.12, -0.28)` / `(+4, +20, +12)` *(tall explosive rise!)* | `(+6, +22, +10)` *(total +42° CCW + upward extension)* | `(-18, -36, -4)` | UA `(+98, +28, -10)` / LA `(86, -86, 0)` / H `(+6, -84, 0)` *(supinated palm facing own face!)* | **`(-0.02, +1.36, -2.24)`** | Left glove glued left jaw `(-0.52, +1.18, -0.68)` | Weight 75% Lead (up on front ball!), rear heel max lift | `Linear` |
| **f17** | **Moving Apex Hold (+3f)** | `(-0.09, -0.10, -0.30)` / `(+6, +24, +13)` | `(+8, +25, +11)` | `(-19, -42, -5)` | UA `(+106, +30, -12)` / LA `(82, -88, 0)` *(slices cleanly upward through chin!)* | `(-0.04, +1.50, -2.16)` | Welded left jaw | Max vertical stretch (canvas still planted!) | `CubicV2 / Out` |
| **f21** | Follow-Through Crest | `(-0.06, -0.16, -0.24)` / `(+2, +14, +9)` | `(+2, +14, +7)` | `(-16, -26, -3)` | UA `(+96, +22, -2)` / LA `(96, -55, 0)` *(arches outward-right toward own forehead)* | `(+0.18, +1.48, -1.65)` | Begins extending | Gravity settles knees back into bend | `CubicV2 / Out` |
| **f28** | Guard Drop-Return | `(-0.01, -0.24, -0.04)` / `(-7, -26, +2)` | `(-11, -2, -2)` | `(-15, +28, -3)` | UA `(+44, +24, +14)` / LA `(116, -5, 0)` *(rotates forearm neutral & drops elbow over ribs)* | `(+0.50, +1.08, -0.82)` | Returning to lead guard | Rear foot unwinds; knees re-flex to `-34°` | `CubicV2 / Out` |
| **f34** | Overshoot Settle | `(+0.02, -0.21, +0.06)` / `(-5, -40, +3)` | `(-9, -7, -3)` | `(-13, +44, -4)` | UA `(+32, +24, +12)` / LA `(120, +10, 0)` | `(+0.49, +1.03, -0.66)` | Base | 53R / 47L | `CubicV2 / Out` |
| **f38** | Neutral (`= f0`) | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | Base | `(+0.48, +1.04, -0.68)` | Base | 52R / 48L | — |

---

### Move G: Body Shot / Canelo Lead Liver Hook — "3b" (34 Frames = 0.57s)
**Biomechanics:** Angle step + deep level drop onto the lead leg (`LowerTorso Y = -0.56`, shifting left `X = -0.28` to get outside opponent's centerline!), left shoulder drops low, then explosive upward-rotational hip torque fires a **45° diagonal shovel-hook** (`palm tilted 45° up/in`, `LeftLowerArm ry = +45°`) scooping UP and UNDER the opponent's right elbow into the liver (`X = -0.22, Y = +0.35, Z = -2.28`). Right glove stays **high on the right temple** to guard against counter-hooks while head is lowered!

| Frame | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Striking Arm (Left) Joints | Left Fist Target `(X,Y,Z)` | Non-Striking (Right) | Feet / Angle Step | Easing |
|---|---|---|---|---|---|---|---|---|---|
| **f0** | Neutral Stance | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | Base guard | `(-0.52, +1.06, -1.28)` | Base cheek guard | 52R / 48L | `CubicV2 / Out` |
| **f6** | Angle Step + Deep Left Dip | `(-0.24, -0.52, -0.22)` / `(-16, -20, +12)` | `(-18, +14, +14)` *(drops left shoulder deep!)* | `(-4, +10, -10)` *(eyes UP on ribs/chin!)* | UA `(14, -22, -26)` / LA `(104, +30, 0)` *(elbow drops near left hip, compact!)* | `(-1.08, +0.18, -1.26)` | **HIGH Right Temple Guard** `(+0.38, +0.96, -0.82)` | **Lead foot steps 0.35 studs Left-Forward** `(-0.92, -2.80, -1.05)`, L knee `-70°`, 75% Weight Lead | `CubicV2 / Out` |
| **f8** | Peak Coil Load | `(-0.28, -0.56, -0.25)` / `(-18, -16, +14)` | `(-19, +18, +16)` | `(-2, +2, -12)` | UA `(10, -24, -30)` / LA `(102, +45, 0)` / H `(0, +45, 0)` *(45° shovel angle!)* | `(-1.16, +0.04, -1.32)` | Glued right temple | Loaded front spring | `CubicV2 / In` |
| **f10** | **Hip Torque + Upward Leg Drive** | `(-0.14, -0.40, -0.18)` / `(-12, -46, +2)` *(hips rip CW + rise +0.16!)* | `(-14, +10, +6)` *(X-factor lag!)* | `(-8, +36, -4)` | UA `(38, -8, -32)` / LA `(96, +45, 0)` | `(-0.78, +0.18, -1.96)` | Welded right temple | Lead foot pivots `-42°` CW on ball; legs push diagonally upward | `Linear` |
| **f11** | Pre-Impact Shovel Whip | `(-0.06, -0.32, -0.14)` / `(-8, -60, -4)` | `(-10, -12, -2)` | `(-12, +70, +2)` | UA `(56, +18, -28)` *(+0.12 smear)* / LA `(92, +48, 0)` | `(-0.36, +0.30, -2.28)` | Tight right temple | Weight transfers 62% Rear | `Linear` |
| **f12** | **ACTIVE LIVER IMPACT** | `(-0.02, -0.28, -0.12)` / `(-6, -66, -6)` | `(-8, -20, -5)` *(total -86° CW!)* | `(-14, +82, +4)` | UA `(64, +32, -22)` / LA `(88, +48, 0)` / H `(+6, +45, 0)` *(45° upward dig into ribs!)* | **`(-0.20, +0.36, -2.32)`** | High temple guard `(+0.46, +1.08, -0.74)` | Rear foot firmly planted, absorbing torque | `Linear` |
| **f15** | **Moving Apex Dig (+3f)** | `(+0.02, -0.25, -0.10)` / `(-5, -70, -8)` | `(-7, -24, -7)` | `(-14, +88, +5)` | UA `(70, +40, -18)` / LA `(86, +50, 0)` *(digs UP +0.12 studs into floating ribs!)* | `(-0.04, +0.48, -2.24)` | High temple guard | Solid rear anchor | `CubicV2 / Out` |
| **f19** | Follow-Through Curl | `(+0.04, -0.26, -0.08)` / `(-6, -68, -6)` | `(-9, -20, -5)` | `(-14, +84, +3)` | UA `(68, +44, -14)` / LA `(100, +20, 0)` *(curls up across chest toward guard)* | `(+0.18, +0.66, -1.78)` | Temple guard | Rebalancing | `CubicV2 / Out` |
| **f26** | Rising Return to High Guard | `(-0.02, -0.24, -0.02)` / `(-6, -46, +1)` | `(-10, -10, -3)` | `(-14, +54, -3)` | UA `(54, -14, -14)` / LA `(104, -10, 0)` | `(-0.44, +0.98, -1.26)` | Base | Lead foot slides back to neutral track | `CubicV2 / Out` |
| **f34** | Neutral (`= f0`) | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | Base | `(-0.52, +1.06, -1.28)` | Base | 52R / 48L | — |

---

### Move H1 & H2: Defensive Slip Left & Slip Right (24 Frames = 0.40s each)
**Biomechanics:** Clean head evacuation **≥ 0.65 studs off centerline** WITHOUT dropping the guard! Driven by oblique crunch + waist rotation + simultaneous knee bend (never lazy neck-leaning). Both slips simultaneously **eccentrically load a devastating counter** (Slip Left loads Lead Hook/Liver Shot; Slip Right loads Rear Cross/Uppercut!).

#### H1: Slip Left (Evading Opponent's Rear Cross — Loads Lead Hook!)
| Frame | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Head Center `(X,Y,Z)` | Guard Hands (STAY GLUED!) | Legs / Weight | Easing |
|---|---|---|---|---|---|---|---|---|
| **f0** | Neutral | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | `(0.00, +1.42, -0.18)` | L `(-0.52, +1.06, -1.28)` / R `(+0.48, +1.04, -0.68)` | 52R / 48L | `CubicV2 / In` |
| **f3** | Snap Entry | `(-0.18, -0.34, -0.10)` / `(-11, -24, +10)` | `(-14, +6, +12)` | `(-12, +18, -8)` | `(-0.42, +1.22, -0.36)` | **Right hand hugs jaw; Left hand stays high by brow!** | L knee bends `-54°`, R heel rises `-28°` | `Linear` |
| **f7** | **Peak Slip Left (Evade Apex)** | `(-0.32, -0.44, -0.18)` / `(-15, -14, +15)` | `(-18, +18, +18)` *(left shoulder dips forward-left, right shoulder rises to shield temple)* | `(-10, -2, -16)` *(head level, eyes dead forward `-Z`!)* | **`(-0.74, +1.04, -0.52)`** *(0.74 studs clean off centerline!)* | L `(-0.98, +0.92, -1.42)` / R `(-0.22, +0.98, -0.88)` *(zero guard drop!)* | **Weight 76% Lead** (L knee `-64°`, R knee `-40°`, R heel `-32°`) — **coiled to fire Lead Hook/Liver Hook immediately!** | `Linear` |
| **f14** | Counter-Ready Hold (`7f` i-frame window) | `(-0.34, -0.46, -0.20)` / `(-16, -12, +16)` | `(-19, +20, +19)` | `(-10, -6, -16)` | `(-0.78, +1.01, -0.55)` | Guard rock-solid | Coiled spring | `CubicV2 / Out` |
| **f20** | Snap Recovery | `(-0.04, -0.24, +0.02)` / `(-7, -36, +4)` | `(-11, -5, -1)` | `(-14, +39, -4)` | `(-0.06, +1.38, -0.20)` | Base track | Lead quad springs back to 52/48 | `CubicV2 / Out` |
| **f24** | Neutral (`= f0`) | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | `(0.00, +1.42, -0.18)` | Base | 52R / 48L | — |

#### H2: Slip Right (Evading Opponent's Lead Jab — Loads Rear Cross / Rear Uppercut!)
| Frame | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Head Center `(X,Y,Z)` | Guard Hands (STAY GLUED!) | Legs / Weight | Easing |
|---|---|---|---|---|---|---|---|---|
| **f0** | Neutral | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | `(0.00, +1.42, -0.18)` | Base guard | 52R / 48L | `CubicV2 / In` |
| **f3** | Snap Entry | `(+0.18, -0.34, +0.10)` / `(-10, -48, -8)` | `(-14, -14, -12)` | `(-12, +58, +8)` | `(+0.40, +1.22, -0.12)` | Left shoulder rolls up protecting jaw; gloves welded high | R knee bends `-54°` | `Linear` |
| **f7** | **Peak Slip Right (Evade Apex)** | `(+0.30, -0.44, +0.14)` / `(-13, -56, -14)` | `(-16, -20, -18)` *(coiled deep over rear hip!)* | `(-10, +72, +16)` *(eyes dead forward `-Z`!)* | **`(+0.70, +1.05, -0.06)`** *(0.70 studs clean right of jab!)* | L `(+0.14, +0.96, -1.10)` *(protects centerline)* / R `(+0.98, +0.94, -0.42)` | **Weight 76% Rear** (R knee `-64°`, L knee `-36°`, rear ball loaded `-26°`) — **coiled to fire Rear Cross or Rear Uppercut!** | `Linear` |
| **f14** | Counter-Ready Hold (`7f` i-frame window) | `(+0.32, -0.46, +0.16)` / `(-14, -58, -15)` | `(-17, -22, -19)` | `(-10, +76, +17)` | `(+0.74, +1.02, -0.04)` | Guard rock-solid | Coiled spring | `CubicV2 / Out` |
| **f20** | Snap Recovery | `(+0.04, -0.24, +0.06)` / `(-7, -40, +2)` | `(-11, -7, -4)` | `(-14, +45, -3)` | `(+0.06, +1.39, -0.16)` | Base track | Rear quad springs back to 52/48 | `CubicV2 / Out` |
| **f24** | Neutral (`= f0`) | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | `(0.00, +1.42, -0.18)` | Base | 52R / 48L | — |

---

### Move I: Bob & Weave — U-Shaped Roll Under Hook (28 Frames = 0.47s)
**Biomechanics:** Pure athletic **U-shaped head trajectory** (`Left -> Deep Center Bottom -> Rise Right` to roll under an opponent's Lead Hook; mirror signs to weave Left!). **CRITICAL:** Depth comes from **deep knee & hip squat** (`LowerTorso Y = -0.76`, knees `-86°`), keeping the back straight-athletic (pitch `-22°`, NOT bent 90° looking at the floor!). Eyes stay locked forward on the opponent's chest the entire U-sweep; hands stay high in Peek-a-Boo cheek guard. Ends on `f16` rising into a **loaded Right-hip counter coil** (ready for instant Rear Cross / Uppercut).

| Frame | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Head Center `(X,Y,Z)` (The "U"!) | Legs (`L/R Knee`) & Weight | Easing |
|---|---|---|---|---|---|---|---|
| **f0** | Neutral Stance | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | `(0.00, +1.42, -0.18)` | L `-36°` / R `-28°` (52R/48L) | `CubicV2 / In` |
| **f4** | Entry Drop-Left (Top-Left of U) | `(-0.24, -0.48, -0.10)` / `(-14, -22, +10)` | `(-16, +10, +12)` | `(-6, +12, -10)` | `(-0.54, +1.04, -0.38)` | L `-64°` / R `-52°` (70L/30R) | `Linear` |
| **f9** | **U-BOTTOM APEX (Under Hook!)** | `(+0.02, -0.76, -0.06)` / `(-22, -38, 0)` | `(-20, -4, 0)` *(chest low, eyes UP!)* | `(+16, +40, 0)` *(looks UP over gloves at target!)* | **`(+0.04, +0.58, -0.48)`** *(drops 0.84 studs cleanly under a head-height hook!)* | **Deep Squat:** L UpperLeg `+56°`, L Knee `-88°`; R UpperLeg `+44°`, R Knee `-84°`; Weight `50/50` sliding L->R | `Linear` |
| **f14** | Rise-Right Out of U (Counter Coil!) | `(+0.32, -0.40, +0.10)` / `(-12, -56, -12)` | `(-14, -18, -14)` *(right hip & oblique coiled tight!)* | `(-8, +70, +12)` | **`(+0.66, +1.12, -0.10)`** | Explodes up onto **75% Rear** (R knee `-56°`, L knee `-34°`, rear ball `-28°`) | `CubicV2 / Out` |
| **f18** | Counter-Ready Hold (`+4f` coil) | `(+0.34, -0.36, +0.12)` / `(-10, -58, -13)` | `(-13, -20, -14)` | `(-10, +74, +12)` | `(+0.70, +1.18, -0.06)` | Primed for Rear Cross / Uppercut! | `CubicV2 / Out` |
| **f24** | Re-Center Step | `(+0.06, -0.24, +0.06)` / `(-6, -42, +1)` | `(-10, -8, -4)` | `(-14, +46, -4)` | `(+0.10, +1.38, -0.16)` | Smooth settle back to 52/48 | `CubicV2 / Out` |
| **f28** | Neutral (`= f0`) | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | `(0.00, +1.42, -0.18)` | Base | — |

---

### Move J: High Guard Shell Block & Impact Recoil (Hold + 18-Frame Block-Hit Recoil)
**Biomechanics:** "The Helmet." Stance squares up slightly (`LowerTorso ry = -22°`) for maximum brace width, knees drop low (`LowerTorso Y = -0.34`), shoulders shrug upward, gloves press tightly against forehead/temples (`X = ±0.38`, leaving a narrow 0.20-stud vision slit), elbows clamp tightly over sternum/ribs (with `+10°` outward blocky clearance).  
**Impact Recoil (`18 frames = 0.30s`):** Force hits the gloves -> **whole torso-arm block compresses backward as ONE braced unit** (`f0–f3`: `+0.16 Z` backward slide, `+10°` backward thoracic pitch, knees absorb `-12°` deeper, tiny foot micro-slide!) -> rigid isometric brace hold (`f3–f6`) -> athletic push-back forward (`f6–f14`) -> settle (`f18`). **Never let the head whip freely back during a clean block** — rigid neck tension sells the "brick wall" feel!

| Frame | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Both Guard Arms | Legs / Absorption | Easing |
|---|---|---|---|---|---|---|---|
| **f0** | High Guard Shell (Hold Pose) | `(0, -0.34, +0.04)` / `(-10, -22, 0)` | `(-14, -4, 0)` | `(-18, +24, 0)` *(chin buried deep)* | L: UA `(72, -32, -10)` / LA `(126, 0, 0)` -> `(-0.36, +1.32, -0.92)`<br>R: UA `(72, +32, +10)` / LA `(126, 0, 0)` -> `(+0.36, +1.32, -0.92)` | Wide braced base: L knee `-48°`, R knee `-44°` | `CubicV2 / In` |
| **f2** | **BLOCK IMPACT SHOCK** | `(0, -0.40, +0.20)` / `(-4, -26, -3)` *(entire wall pushed back +0.16 Z!)* | `(-6, -8, -4)` *(braced spine gives +8° back)* | `(-16, +26, -2)` *(neck rigid, minimal whip!)* | Gloves press `0.10` studs tighter to brow: UA `(78, -36/-+36, ±12)` / LA `(132, 0, 0)` | Knees crunch deeper (`L -58°`, `R -56°`) absorbing kinetic shock; rear heel plants flat! | `Linear` |
| **f5** | Impact Compression Hold (`+3f`) | `(0, -0.42, +0.24)` / `(-3, -27, -4)` | `(-5, -9, -4)` | `(-15, +27, -2)` | Gloves clenched tight; elbows locked down over solar plexus | Grounded heavy friction | `CubicV2 / Out` |
| **f11** | Brace Push-Back | `(0, -0.35, +0.08)` / `(-9, -23, -1)` | `(-13, -5, -1)` | `(-18, +25, 0)` | Forearms push slightly forward re-claiming space | Rear leg drives forward | `CubicV2 / Out` |
| **f18** | Settled High Guard (`= f0`) | `(0, -0.34, +0.04)` / `(-10, -22, 0)` | `(-14, -4, 0)` | `(-18, +24, 0)` | Shell restored | Braced base | — |

---

### Move K1 & K2: Signature Multi-Punch Boxing Combos (Zero-Dead-Space Kinetic Flow!)

#### K1: Classic 1–2–3–2 Combo (Jab -> Cross -> Lead Hook -> Finishing Cross) — **72 Frames (1.20s)**
**The Elastic Chain Secret:** Notice how each punch's impact/follow-through **automatically loads** the next punch's hip without ever returning to neutral!
- `1 (Jab)` lands `f7` -> pulls back while rear foot fires immediately (`f9`!)
- `2 (Cross)` lands `f18` -> puts 82% weight on lead leg & rotates torso CCW `+42°` (literally pre-loading the Lead Hook!)
- `3 (Lead Hook)` needs only `3f` of micro-sink (`f21–f24`) before whipping CW to land `f29` -> dumps 70% weight onto the rear leg & rotates torso CW `-88°` (literally pre-loading the Finishing Cross!)
- `2 (Finishing Heavy Cross)` rips off that super-charged rear hip (`f34`) with **extra commitment** (`+5°` deeper torque, `4f` dramatic apex hold `f41–f45`) to land the KO finisher!

| Frame | Time (s) | Strike / Transition | `LowerTorso` Yaw / Weight | `UpperTorso` Yaw (Global) | Active Fist Target `(X,Y,Z)` | Foot Pivot & Key Mechanical Cue | Easing |
|---|---|---|---|---|---|---|---|
| **f0** | 0.00 | Orthodox Stance | `-38°` (52R/48L) | `-44°` | Guard | Base | `CubicV2 / Out` |
| **f3** | 0.05 | **1 (Jab)** Micro-Antic | `-42°` (Rear push) | `-50°` | L `(-0.48, +1.02, -1.16)` | Lead step `-0.18 Z` | `CubicV2 / In` |
| **f7** | 0.12 | **1 (Jab) SNAP** | `-22°` (65L) | `-14°` | **L `(0.00, +1.22, -3.02)`** | Lead plants; chin tucked behind L shoulder | `Linear` |
| **f9** | 0.15 | Jab Hold -> Cross Hip Fire | `-10°` (Hips start CCW!) | `-18°` *(L arm retracting, R arm poised)* | L `(-0.24, +1.08, -2.10)` | **Rear foot begins +50° CCW pivot!** | `Linear` |
| **f15** | 0.25 | **2 (Cross)** X-Factor Whip | `+16°` (75L) | `-2°` *(18° hip lead!)* | R `(+0.22, +1.14, -2.28)` | Rear heel high `-42°`; L hand snaps to jaw | `Linear` |
| **f18** | 0.30 | **2 (Cross) IMPACT** | **`+24°` (82L)** | **`+44°`** | **R `(-0.04, +1.20, -3.16)`** | Full weight stacked on lead thigh -> **HOOK PRE-LOAD!** | `Linear` |
| **f21** | 0.35 | Cross Hold + Lead Sink (Hook Coil) | `+14°` (80L, `Y = -0.34`) | `+28°` | L lifts wide `(-1.18, +1.18, -1.35)` | R hand begins retracting to cheek; L elbow levels to 90° | `CubicV2 / In` |
| **f26** | 0.43 | **3 (Hook)** Lead-Foot Whip | `-48°` (Weight rips to R!) | `-18°` *(30° hip lead!)* | L `(-0.62, +1.24, -2.35)` | **Lead foot pivots -52° CW**; Rear foot slams flat! | `Linear` |
| **f29** | 0.48 | **3 (Hook) IMPACT** | **`-68°` (72R)** | **`-90°`** | **L `(+0.18, +1.25, -2.42)`** | Torso violently wound CW -> **SUPER-CHARGED CROSS PRE-LOAD!** | `Linear` |
| **f33** | 0.55 | Hook Follow-Thru = Heavy Cross Coil | `-72°` (76R, `Y = -0.36`) | `-88°` | L sweeps right; R tightly cocked at cheek | Rear leg coiled like a catapult (`R knee -46°`) | `CubicV2 / In` |
| **f38** | 0.63 | **2 (Finisher Cross)** Hip Explosion | `+10°` (Hips rip +82°!) | `-24°` *(34° massive X-factor!)* | R `(+0.30, +1.12, -1.95)` | Rear foot pivots `+60°` CCW, explosive push forward `-0.42 Z`! | `Linear` |
| **f41** | 0.68 | **2 (FINISHER) IMPACT** | **`+28°` (88L)** | **`+50°`** | **R `(-0.06, +1.22, -3.26)`** | Max extension, chin buried behind R deltoid, L glued to jaw! | `Linear` |
| **f45** | 0.75 | **Dramatic Apex Hold (+4f)** | `+31°` (88L) | `+54°` | R `(-0.08, +1.23, -3.32)` | Moving hold sells KO power | `CubicV2 / Out` |
| **f54** | 0.90 | Heavy Recoil & Re-Balance | `-18°` (60L) | `-10°` | R drops low-arc back to cheek | Lead quad pushes back to center | `CubicV2 / Out` |
| **f66** | 1.10 | Guard Overshoot Settle | `-40°` (54R) | `-46°` | Both hands locked guard | Rear heel settles `-18°` | `CubicV2 / Out` |
| **f72** | 1.20 | Neutral (`= f0`) | `-38°` (52R/48L) | `-44°` | Base | Base | — |

#### K2: Tyson Peek-a-Boo Combo (Slip Right -> Explosive Rear Uppercut -> Devastating Lead Hook) — **62 Frames (1.03s)**
**Biomechanics:** The exact Cus D'Amato / Mike Tyson finisher! Slip Right (`f0–f10`) ducks outside a jab and drops right shoulder directly into the Rear Uppercut's loading pocket (`0` wasted frames!). Rear Uppercut (`f10–f22`) rockets up off the legs and ends high-left (`+22°` yaw, 78% Lead weight) — which drops straight into the Lead Hook's coil (`f22–f28`) to explode CW (`f28–f36`) across the stunned jaw!

| Frame | Time (s) | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | Key Arm / Fist Target | Foot & Weight Transfer | Easing |
|---|---|---|---|---|---|---|---|
| **f0** | 0.00 | Neutral Orthodox | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | Base guard | 52R / 48L | `CubicV2 / In` |
| **f7** | 0.12 | **Slip Right Apex + Uppercut Pocket** | `(+0.30, -0.52, +0.12)` / `(-15, -56, -12)` | `(-18, -18, -18)` | Head at `(+0.72, +0.96, -0.06)` (evades jab!); R fist drops right hip `(+0.86, +0.10, -0.74)` supinated | **78% Rear**, deep R knee `-70°`, coiled spring | `Linear` |
| **f11** | 0.18 | Slip Hold -> Launch Trigger | `(+0.32, -0.56, +0.10)` / `(-16, -58, -13)` | `(-18, -20, -18)` | Eyes locked up `-Z`; L glove glued temple | Rear ankle coils `-34°` | `CubicV2 / In` |
| **f15** | 0.25 | **Rear Uppercut** Vertical Whip | `(-0.04, -0.22, -0.20)` / `(+1, +10, +8)` | `(+2, +10, +6)` | R slices up `(+0.06, +0.96, -2.12)` | Rear foot pivots `+48°`, knees extend violently | `Linear` |
| **f17** | 0.28 | **REAR UPPERCUT IMPACT** | `(-0.08, -0.12, -0.28)` / `(+5, +22, +12)` | `(+7, +24, +10)` | **R `(-0.02, +1.42, -2.24)`** (palm facing self!) | Weight **78% Lead**; tall upward launch | `Linear` |
| **f20** | 0.33 | Uppercut Hold -> Hook Sink | `(-0.14, -0.28, -0.24)` / `(-8, -10, +8)` | `(-12, +16, +6)` | R drops straight to cheek guard; L arm swings out to 90° plane `(-1.22, +1.18, -1.32)` | Drops weight into Lead thigh (`L knee -54°`) | `CubicV2 / In` |
| **f25** | 0.42 | **Lead Hook** Hip Whip | `(+0.02, -0.25, -0.04)` / `(-7, -50, -3)` | `(-11, +6, +1)` *(hip lead 32°!)* | L sweeps `(-0.68, +1.24, -2.36)` | **Lead foot pivots -54° CW**, Rear foot plants flat! | `Linear` |
| **f28** | 0.47 | **LEAD HOOK FINISHER IMPACT** | `(+0.12, -0.24, +0.08)` / `(-6, -72, -9)` | `(-10, -24, -8)` *(total -96° CW!)* | **L `(+0.22, +1.26, -2.38)`** (horizontal 90° elbow!) | Weight slams **74% Rear**, R glove welded cheek | `Linear` |
| **f32** | 0.53 | **Dramatic Apex Hold (+4f)** | `(+0.14, -0.26, +0.12)` / `(-6, -76, -10)` | `(-10, -28, -9)` | L `(+0.52, +1.24, -1.96)` | Full commitment | `CubicV2 / Out` |
| **f42** | 0.70 | Follow-Through Teardrop Return | `(+0.06, -0.25, +0.08)` / `(-6, -54, -2)` | `(-10, -12, -4)` | L loops down-and-back under eye line | Re-centering weight | `CubicV2 / Out` |
| **f56** | 0.93 | Overshoot Settle | `(-0.02, -0.21, +0.03)` / `(-5, -36, +4)` | `(-9, -5, -2)` | Guard crisp | 52R / 48L | `CubicV2 / Out` |
| **f62** | 1.03 | Neutral (`= f0`) | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | Base | Base | — |

---

### Move L1, L2, L3: Heavy Hit-React / Stagger, Dramatic Knockdown & Victory Glove-Tap Taunt

#### L1: Heavy Hit-React / Stagger (e.g., Eating a Clean Hook to the Jaw) — **34 Frames (0.57s)**
**Biomechanics:** Immediate **head-first whiplash (`f0–f3`)** followed **+2 frames later** by thoracic torque (`f2–f6`), followed by momentary knee buckle ("chicken-legs" tone drop `f7–f14`), wide uncoordinated stagger step backward-right to catch fallen COM (`f12–f22`), arms briefly flail open for balance before snapping weakly back up to guard (`f22–f34`).

| Frame | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Arms / Guard Break | Legs / Stagger Step | Easing |
|---|---|---|---|---|---|---|---|
| **f0** | Pre-Hit | Base | Base | Base | Guard | Base | `Constant` / `Linear` |
| **f2** | **HEAD WHIPLASH IMPACT** | `(+0.04, -0.22, +0.08)` / `(-4, -40, 0)` | `(-4, -12, -4)` | **`(+26, -54, -22)`** *(head snaps violently back-right FIRST!)* | Gloves jarred apart `0.25` studs (`L/R rz ±18°`) | Still planted (inertia lag!) | `Linear` |
| **f5** | Torso Torque + Guard Blown Open | `(+0.16, -0.26, +0.34)` / `(+10, -62, -12)` | `(+16, -28, -14)` | `(+32, -62, -26)` *(peak neck extension)* | Arms fling wide/down (`L UA (24, +10, -48)`, `R UA (10, -14, +46)`, elbows open `64°`) | Knees buckle slightly (`L -46°`, `R -48°`), COM drifts behind heels! | `CubicV2 / Out` |
| **f10** | **Vestibular "Glitch" / Leg Buckle** | `(+0.28, -0.44, +0.62)` / `(+14, -70, -16)` | `(+10, -24, -12)` | `(+18, -32, -18)` *(groggy hang)* | Arms flail out to sides for balance | **Right foot scrambles backward-right `+0.65 Z`** wide step to stop fall! | `CubicV2 / In` |
| **f16** | Catching Balance (Heavy Plant) | `(+0.32, -0.50, +0.78)` / `(-8, -56, -8)` *(torso lurches forward over catch-leg)* | `(-14, -12, -6)` | `(-18, +24, -10)` | Hands scrambling back up toward chest | Wide awkward stance; R knee bends deeply `-68°` catching body weight | `CubicV2 / Out` |
| **f25** | Shaking Off Cobwebs / Guard Up | `(+0.10, -0.28, +0.32)` / `(-7, -42, +1)` | `(-12, -8, -3)` | `(-16, +44, -6)` *(subtle head shake)* | Hands pull back to temples | Pulling rear foot back under hips | `CubicV2 / Out` |
| **f34** | Guard Restored (`= f0`) | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | Guard up | Orthodox base | — |

#### L2: Dramatic Knockdown (Corkscrew Collapse + Canvas Impact & Secondary Head Bounce!) — **56 Frames (0.93s)**
**Biomechanics:** Structural kinetic-chain cutoff (Fight Night / Hajime no Ippo drama).
- `f0–f4`: Violent impact snap (head whips back `+34°`, spine arches backward).
- `f4–f12`: **Axial atonia (strings cut!)** — knees collapse simultaneously (`-75°`), hips drop straight down and spin `+55°` corkscrew as character loses upright vector.
- `f12–f24`: Accelerating gravity fall (`CubicV2 / In`!), arms trail upward above chest from inertia drag!
- `f24–f30`: **Staggered Canvas Impact** (NEVER land flat like a wooden plank!):
  - `f24`: **Glutes/LowerTorso hit canvas first** (`LowerTorso Y = -2.45`, pitched `+72°` back).
  - `f28`: **Upper back & shoulders slam canvas** (`LowerTorso rx = +88°`, `Y = -2.55`).
  - `f31`: **Head whips back and BOUNCES off canvas** (`Head rx = +24°` -> rebounds to `-6°` at `f36` -> settles `+8°` at `f44`), while arms flop outward onto canvas (`f32`) with a 4-frame forearm bounce!

| Frame | Time (s) | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Arms (Inertia Drag!) | Legs (Buckle -> Splay) | Easing |
|---|---|---|---|---|---|---|---|---|
| **f0** | 0.00 | Impact Entry | Base | Base | Base | Base | Base | `Linear` |
| **f3** | 0.05 | **KO Shock Whip** | `(+0.06, -0.20, +0.16)` / `(+12, -52, -8)` | `(+18, -20, -10)` | **`(+34, -56, -24)`** | Arms blown wide & high | Legs stiffen momentarily (`-16°` flash rigidity) | `CubicV2 / Out` |
| **f10** | 0.17 | **Strings Cut (Knee Collapse)** | `(+0.18, -0.92, +0.58)` / `(+28, -78, -18)` | `(+14, -18, -12)` | `(+20, -34, -16)` | Arms lag UPWARD (`UA (+104, 0, ±38)`, `LA (+40)`) due to drop inertia! | **Knees buckle deeply** (`L -88°`, `R -96°`), heels pop erratically | `CubicV2 / In` |
| **f18** | 0.30 | Accelerating Corkscrew Fall | `(+0.28, -1.78, +1.12)` / `(+58, -94, -14)` | `(+10, -10, -6)` | `(+10, -18, -10)` | Arms trailing overhead (`UA (+128, 0, ±46)`) | Legs splaying out forward (`UpperLeg +42°`, `LowerLeg -48°`) | `Linear` |
| **f24** | 0.40 | **CANVAS HIT #1 (Hips/Glutes)** | `(+0.32, -2.42, +1.48)` / `(+76, -98, -8)` | `(-6, -4, -4)` *(crunches slightly on butt hit)* | `(-10, -12, -6)` *(chin jerks toward chest on butt hit!)* | Hands flailing at chest height | Heels slam & skid forward (`UpperLeg +18°`, `LowerLeg -24°`) | `Linear` |
| **f28** | 0.47 | **CANVAS HIT #2 (Upper Back Slam)** | `(+0.34, -2.52, +1.56)` / `(+88, -100, -4)` | `(+4, 0, 0)` *(flat on canvas)* | **`(+26, -14, -12)`** *(back of head slams canvas!)* | Arms slap down (`UA (+24, 0, ±62)`, `LA (+28)`) | Legs bounce up slightly `+14°` from torso impact shock | `CubicV2 / Out` |
| **f33** | 0.55 | **Secondary Bounce (Head + Forearms)** | `(+0.34, -2.46, +1.58)` / `(+86, -100, -4)` *(0.06 micro-rebound)* | `(+2, 0, 0)` | **`(-4, -18, -14)`** *(head rebounds up off canvas!)* | Forearms bounce up `18°` (`LA (+46)`) | Legs drop back onto canvas | `CubicV2 / In` |
| **f40** | 0.67 | Dead-Weight Slump | `(+0.34, -2.54, +1.60)` / `(+90, -102, -2)` | `(0, 0, 0)` | `(+12, -26, -18)` *(head rolls sideways limp)* | Arms flop flat & relaxed (`UA (+12, ±15, ±58)`, `LA (+16)`) | One knee slightly bent (`L -22°`), right leg splayed flat (`R -6°`, `rz +16°`) | `CubicV2 / Out` |
| **f56** | 0.93 | Downed Final Hold (KO State) | Identical to `f40` (+tiny chest heave breath if TKO) | `(0, 0, 0)` | `(+12, -28, -20)` | Limp on canvas | Splayed on canvas | — |

#### L3: Victory Glove-Tap Taunt (Double Glove-Clap + Swagger Bounce) — **54 Frames (0.90s)**
**Biomechanics:** Iconic boxer pre-fight / post-KO swagger: opens stance confidently (`LowerTorso ry = -24°`), swings both forearms slightly wide (`f0–f8`) and slams gloves together cleanly in front of the sternum (`f12` — **Tap 1** with 2f impact rebound!), bounces outward (`f16–f20`), slams gloves together harder (`f24` — **Tap 2** with assertive chin nod + knee dip!), then rolls shoulders swaggeringly back into locked fighting stance (`f28–f54`).

| Frame | Time (s) | Phase | `LowerTorso` Pos / Rot | `UpperTorso` Rot | `Head` Rot | Glove Targets (L / R) | Legs & Swagger | Easing |
|---|---|---|---|---|---|---|---|---|
| **f0** | 0.00 | Stance Entry | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | Base guard | 52R / 48L | `CubicV2 / Out` |
| **f7** | 0.12 | Wide Open Windup (Confident Chest) | `(0, -0.16, 0)` / `(+2, -22, 0)` | `(+6, -2, 0)` *(chest proud!)* | `(-2, +22, +4)` *(slight cocky tilt)* | L `(-1.05, +0.86, -1.15)` / R `(+1.05, +0.86, -1.15)` *(elbows down, gloves wide)* | Tall relaxed knees (`-22°`) | `CubicV2 / In` |
| **f12** | 0.20 | **GLOVE TAP #1 (Crisp Impact!)** | `(0, -0.26, -0.04)` / `(-6, -22, 0)` *(beat dip!)* | `(-6, -2, 0)` | `(-12, +22, 0)` *(sharp head nod!)* | **L `(-0.24, +0.88, -1.32)` / R `(+0.24, +0.88, -1.32)`** *(gloves meet squarely at chest centerline; ±0.24 accounts for glove width so meshes touch cleanly without clipping!)* | Knees dip `-36°` on beat | `CubicV2 / Out` |
| **f14** | 0.23 | Impact Micro-Hold (+2f) | `(0, -0.27, -0.04)` / `(-7, -22, 0)` | `(-7, -2, 0)` | `(-13, +22, 0)` | Locked together | Beat compression | `CubicV2 / Out` |
| **f19** | 0.32 | Rebound Open (Wider for Tap #2) | `(0, -0.14, +0.02)` / `(+3, -20, 0)` | `(+8, -2, 0)` | `(+2, +20, -4)` | L `(-1.18, +0.92, -1.10)` / R `(+1.18, +0.92, -1.10)` | Spring rise (`-18°`) | `CubicV2 / In` |
| **f24** | 0.40 | **GLOVE TAP #2 (Heavy Accent!)** | `(0, -0.30, -0.08)` / `(-10, -24, +2)` | `(-10, -4, 0)` | `(-18, +26, 0)` *(hard alpha nod!)* | **L `(-0.24, +0.86, -1.36)` / R `(+0.24, +0.86, -1.36)`** | Heavy beat dip (`-44°`) | `Linear` |
| **f27** | 0.45 | Hold Accent (+3f) | `(0, -0.31, -0.08)` / `(-10, -24, +2)` | `(-11, -4, 0)` | `(-18, +26, 0)` | Gloves pressed together | Grounded | `CubicV2 / Out` |
| **f36** | 0.60 | Swagger Bounce & Shoulder Roll | `(+0.06, -0.18, +0.04)` / `(-4, -36, -3)` | `(-8, -6, -4)` | `(-10, +40, -5)` | Gloves swing up-and-in toward cheeks with loose rhythm | Ali heel pop | `CubicV2 / Out` |
| **f48** | 0.80 | Snap Back to Combat Ready | `(-0.02, -0.24, +0.03)` / `(-7, -40, +3)` | `(-11, -7, -3)` | `(-15, +44, -4)` | Guard snaps tight | 52R / 48L | `CubicV2 / Out` |
| **f54** | 0.90 | Neutral (`= f0`) | `(0, -0.22, +0.05)` / `(-6, -38, +3)` | `(-10, -6, -3)` | `(-14, +42, -4)` | Base | Base | — |

---

## 4. Roblox Luau Implementation & Quality Checklist

1. **KeyframeSequence Builder Settings:**
   - Set `KeyframeSequence.Loop = true` ONLY on **Idle (A)**, **Footwork Loop (B)**, and **High Guard Hold (J-Base)**; set `Loop = false` on all attacks, dodges, combos, staggers, knockdowns, and taunts.
   - Set `AnimationPriority`:
     - Idle: `Enum.AnimationPriority.Idle`
     - Footwork: `Enum.AnimationPriority.Movement`
     - Guard Shell: `Enum.AnimationPriority.Action`
     - Strikes, Slips, Bob & Weave, Combos: `Enum.AnimationPriority.Action2`
     - Hit-React, Knockdown, Taunt: `Enum.AnimationPriority.Action3` / `Action4`
   - **Animation Events (`KeyframeMarker`):** Emit semantic markers on exact frames for seamless VFX, SFX, hitboxes, and cancel windows:
     - `SwingSFX` (at `f_snap - 2`), `HitboxStart` (at `f_impact`), `HitboxEnd` (at `f_hold_end`), `CancelWindow` (at `f_hold_end + 1` for combo chaining!), `IFrameStart` / `IFrameEnd` (on Slips/Weave), `FootPivot` (for canvas squeak SFX), `CanvasImpact` (on Knockdown `f24` & `f28`), `GloveTap` (on Taunt `f12` & `f24`).
2. **Smooth Combo Flow & Blend Times (`AnimationTrack:Play(fadeTime)`):**
   - Idle <-> Footwork: `fadeTime = 0.10s` (6f)
   - Idle -> Punch / Slip: `fadeTime = 0.04s` (2.5f — instantaneous responsiveness!)
   - Punch -> Chained Combo Punch (at `CancelWindow`): `fadeTime = 0.05s` (3f)
   - Hit-React / Knockdown interrupt: `fadeTime = 0.02s` (1f snap!)
3. **Hitstop Integration (Client/Server Combat Juice):**
   - On clean contact at `HitboxStart`, call `track:AdjustSpeed(0.05)` (not dead `0`, keeping micro-tension!) for **3 frames (Jab)**, **5 frames (Cross)**, **6 frames (Hook/Uppercut/Liver)**, **8–10 frames (KO Finisher)**, paired with micro camera punch & sweat/impact burst!
4. **Quaternion / Euler Order Discipline:**
   - Always construct `Pose.CFrame` using **`CFrame.fromOrientation(math.rad(rx), math.rad(ry), math.rad(rz))`** (which applies `YXZ` intrinsic: Yaw first, then Pitch, then Roll!). This guarantees torso Yaw (`-38°` to `+44°`) never tilts the forward Pitch axis sideways, and shoulder Yaw/Pitch/Roll stays completely predictable without gimbal surprises.
