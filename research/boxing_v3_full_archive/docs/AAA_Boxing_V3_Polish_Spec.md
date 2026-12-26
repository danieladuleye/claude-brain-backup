# AAA Boxing Animation Polish (V3) — Complete Compiler & Runtime Specification

**Target Pipeline:** `BoxingSuiteV2` -> **V3 Compiler** (`compile_boxing_v3.py` / `BoxingClipBuilderV3.luau` / `BoxingControllerV3.client.luau`)  
**Target Rig:** Roblox R15 Blocky (`FPS = 60`, `KeyframeSequence` + native `Animator`)  
**Coordinate Convention (Verified against `compile_boxing_v2.py`):**  
- `+X` = Fighter Right, `+Y` = Up, `-Z` = Forward (toward opponent), `+Z` = Backward.  
- `Rx(+deg)` = Pitch backward / Chin up / Arm raise forward / Hip flex forward; `Rx(-deg)` = Pitch forward / Chin tuck / Gut crunch / Knee bend back.  
- `Ry(+deg)` = Yaw LEFT (`-X`); `Ry(-deg)` = Yaw RIGHT (`+X`).  
- `Rz(+deg)` = Roll/Lean LEFT (`-X`), swings hanging `LeftArm` INWARD across ribs & `RightArm` OUTWARD; `Rz(-deg)` = Roll/Lean RIGHT (`+X`), swings hanging `RightArm` INWARD across ribs & `LeftArm` OUTWARD.

---

## PILLAR 1: Readable, Weighty Combat Timing (Fixing "Too Fast to See / Lackluster")

### 1.1 Exact Root-Cause Audit of Why V2 Looked "Too Fast / Lackluster"
Direct numerical inspection of our `OSU ACCAD Male2` (30 Hz) source BVHs and `compile_boxing_v2.py` revealed **four specific bugs** that destroyed punch readability:
1. **Missed Source Peak Frames:**
   - `Cross` (`Male2_E4_CrossRight.bvh`): True peak forward reach occurs at `f20` (`+32.3 cm`) and max extension at `f21` (`53.5 cm`). V2 put `HitStart` at `f22` (`21 cm`, already retracting) and `HitEnd` at `f25` (`10 cm`, back at chest!).
   - `OverhandRight` (`Male2_E5_HookLeft.bvh`): True peak forward reach is `f28` (`+34.2 cm`) / max extension `f29` (`43.6 cm`). V2 put `HitStart` at `f30` (`-4 cm`, already swung past target!) and `HitEnd` at `f35` (`-18 cm`).
   - `RearUppercut` (`Male2_E7_UppercutLeft.bvh`): True vertical peak is `f28` (`+66.7 cm`), whereas V2 put `HitStart` at `f27` and immediately began descending. Moreover, **`Male2_E8_UppercutRight.bvh`** (native Orthodox, zero mirroring needed!) dips deeper (`+1.2 cm` at `f15`) and drives **+11.6 cm higher** (`+78.3 cm` at `f20–f21`)!
   - `Cross` upgrade option: **`Male2_E3_CrossLeft.bvh`** (mirrored to Orthodox) reaches **`+37.4 cm` at `f23–f24`** (+5.1 cm more forward reach than `E4_CrossRight`!).
2. **1-Frame Spike Collapse:** Raw human mocap at 30 Hz spends only **1–2 frames** above 90% reach (`LiverHook` `Male2_E10_BodyHookRight.bvh` has literally **ONE** frame `f22` >= 90% reach; `LeadHook` `Male2_E6_HookRight.bvh` has only `[33, 34]`). Passing straight through at 60 Hz gave the human eye `< 33 ms` (~2 frames) to register the strike—visually unreadable in third-person Roblox!
3. **Weak Anticipation / Silhouette Separation:** V2 had minimal hip-vs-shoulder X-factor lag and no intentional coiled telegraph pause before heavy hooks/uppercuts/overhands.
4. **Linear-Feeling Recoil:** V2's `seam_end_s` blended back to `STANCE_ROTS` symmetrically right after `HitEnd`, pulling the punch straight back before the shoulder/hips finished their kinetic follow-through.

### 1.2 AAA Boxing Reference Benchmarks (Real Boxing + Top Combat Games)
| Reference | Core Readability Principle to Steal for V3 |
| :--- | :--- |
| **Mike Tyson (Peek-a-Boo)** | Deep pre-load knee/hip dip (`-0.25` to `-0.40` studs) before rising into Hook/Uppercut/Liver shot; hips fire **2–3 frames BEFORE shoulders** (X-factor core stretch). |
| **Muhammad Ali / Floyd Mayweather** | Whip-like loose arm acceleration snapping into **100% locked corkscrew pronation** (`+85°` palm-down) on the final 2 frames of Jab/Cross; rear shoulder tucks chin on Cross; rapid non-telegraphed snap recoil along a slightly tighter guard line. |
| **Canelo Alvarez / Gervonta Davis** | Compact, coiled weight transfer (`rear heel pivot -> lead knee brace`) with unmistakable **micro-hang at full extension** on power hooks/uppercuts before snapping back to high guard. |
| **Hajime no Ippo** | Exaggerated **4-stage silhouette clarity**: readable coiled crouch -> blurred speed-line burst -> **held peak impact silhouette** (eyes immediately see full extended fist + torqued back) -> weighty follow-through recoil. |
| **Tekken 8 (Steve Fox)** | Iconic punch timing hierarchy at 60 fps: `1` Jab (`i10` = 10f startup), `b+1` Quick Hook (`i13` = 13f), `df+2` Uppercut (`i16` = 16f). Heavy punches trade slower coiled startup (`14–20f`) for massive payoff + 3–5f hitstop. |
| **Fight Night Champion / Undisputed / Sifu** | **Rotational anticipation** (hips/heel coil *during* forward weight shift so controls never feel laggy) + **2–5f impact freeze/hitstop** + **over-rotation follow-through** (fist drifts `+3–5%` past impact before retracting). |
| **Untitled Boxing Game (UBG) / Boxing Beta** | Third-person Roblox readability requires **longer visual apex holds (3–6 frames)** and **clearer shoulder/arm silhouettes** on blocky R15 rigs so BOTH the attacker feels punch weight AND the defender can read & slip/block heavy M2s (`14–19f` startup). |

### 1.3 V3 Four-Phase Velocity Architecture (Mathematical PCHIP Plateau Rule)
Every single punch in V3 MUST obey this **4-phase velocity curve** at 60 FPS (`1f = 16.67 ms`):
1. **Phase 1 — Coiled Anticipation (Telegraph & X-Factor Load):**
   - Ease-in velocity (`u^2.2`): rear heel lifts/pivots, hips coil `1–2f` ahead of shoulders, punching elbow drops slightly/cocks tight (never sloppy wide arm pullback on straights; clear hip-drop/shoulder-dip on hooks/uppercuts/overhands).
2. **Phase 2 — Explosive Extension Burst (3–5 Blistering Frames):**
   - Steepest PCHIP slope (`~65%` of total fist travel in **3–5 frames**!).
   - Peak angular velocity occurs `1–2f` BEFORE `HitStart`, snapping into full corkscrew pronation (`+85°` Jab/Cross, `0°` Hook/Liver, `-80°` Uppercut) + feathered clavicular shoulder protraction (`0.12–0.16` studs forward `-Z`, `+0.04` studs up `+Y` to protect chin!).
3. **Phase 3 — Readable Apex Impact Hold (3–6 Frames at 92–100% Extension + Subtle Micro-Follow-Through):**
   - **HOW TO COMPILE THIS IN `compile_boxing_v3.py`:** Use a **dual-knot PCHIP time-warp plateau** spanning `[src_peak - 0.35, src_peak + 0.45]` across **`t_hitStart -> t_hitEnd` (3 to 6 frames)**!
   - Because `PchipInterpolator` is strictly monotonic with `df/dt` near-zero across a tiny source delta (`0.8` src frames stretched over `4–6` output frames at 60 Hz), the fist hits **96% extension at `HitStart`**, continues drifting gently to **100% + 4% over-rotation follow-through across `HitApex -> HitEnd`**, and **stays rock-solid in the player's visual cortex for 50–100 ms** without looking frozen/robotic!
   - **Blocky-R15 Silhouette Polish at Apex:** During `HitStart..HitEnd`, apply subtle additive pose clarity (strictly clamped to anatomy):
     - Straights (`Jab`, `Cross`): extend `LowerArm` by `-8°` to `-12°` toward straight lock (`~168°` elbow, never hyperextended `180°`), boost `UpperTorso` yaw `1.28x–1.35x`, protract punching shoulder `0.15` studs forward.
     - Hooks/Overhand (`LeadHook`, `LiverHook`, `OverhandRight`): keep `90°–105°` bent-elbow hook shelf, boost torso yaw `1.30x–1.38x`, and keep non-punching hand glued high to opposite cheek!
     - `RearUppercut`: boost vertical torso uncoil (`Rx(+8°)` thoracic lift) + rear-heel drive (`+0.12` stud upward impulse on apex).
4. **Phase 4 — Weighty Athletic Recoil (Asymmetric Kinetic Return):**
   - **NOT a reversed copy of extension!**
   - First `3–4f` after `HitEnd`: punching fist begins snapping back along a slightly lower/tighter return arc **while hips/shoulders finish decelerating their forward torque** (overlapping follow-through!).
   - Middle recoil (`5–9f`): hips un-torque back to Orthodox blade while elbow tucks tightly into ribs.
   - Final settle (`3–4f`): subtle damped overshoot (`~5%` guard settle bounce into `STANCE_ROTS`) so the recovery feels alive and elastic, with `CancelOpen` placed cleanly `1–2f` after `HitEnd` for snappy combo chaining!

### 1.4 Master 60 FPS Timing & Source-Landmark Budget (All Punches & Combos)

| Clip Name | Total Dur (s / f) | Ph 1: Coil / Anticipation | Ph 2: Burst | Ph 3: **Apex Impact Hold** | Ph 4: Athletic Recoil | Catch-Up Hitstop | Verified ACCAD Source (30Hz) & Exact V3 Landmarks `(src_f, dst_s)` | Markers (`t` in sec) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`Jab`** *(Light M1)* | **0.45s** (`27f`) | `5f` (`0.000–0.083s`) | `3f` (`0.083–0.133s`) | **`4f`** (`0.133–0.200s`, 95→100%) | `15f` (`0.200–0.450s`) | `2f` (`0.033s`) | `Male2_E2_JabRight.bvh` (mirror=True, align=12): `[(15,0.000), (20.5,0.083), (23.6,0.133), (24.5,0.167), (25.4,0.200), (31,0.317), (39,0.450)]` *(Peak `f24–25` = 36.7cm)* | `LungeStart:0.067`, `SwingSFX:0.083`, `HitStart:0.133`, `HitApex:0.167`, `HitEnd:0.200`, `CancelOpen:0.217` |
| **`Cross`** *(Power Straight)* | **0.55s** (`33f`) | `7f` (`0.000–0.117s`) | `4f` (`0.117–0.183s`) | **`5f`** (`0.183–0.267s`, 95→100%) | `17f` (`0.267–0.550s`) | `4f` (`0.067s`) | **UPGRADED:** `Male2_E3_CrossLeft.bvh` (mirror=True, align=12): `[(14,0.000), (20.5,0.117), (23.0,0.183), (23.8,0.225), (24.5,0.267), (31,0.400), (40,0.550)]` *(Peak `f23–24` = **37.4cm**! Alt: `E4_CrossRight` mirror=False peak `f20.0–21.0`)* | `LungeStart:0.100`, `SwingSFX:0.117`, `HitStart:0.183`, `HitApex:0.225`, `HitEnd:0.267`, `CancelOpen:0.283` |
| **`LeadHook`** *(Tight Power Hook)* | **0.60s** (`36f`) | `9f` (`0.000–0.150s`) | `4f` (`0.150–0.217s`) | **`5f`** (`0.217–0.300s`, 94→100%) | `18f` (`0.300–0.600s`) | `4f` (`0.067s`) | `Male2_E6_HookRight.bvh` (mirror=True, align=16): `[(19,0.000), (28.5,0.150), (33.0,0.217), (33.8,0.258), (34.5,0.300), (42,0.450), (52,0.600)]` *(True peak `f33–34` = 35.0cm)* | `LungeStart:0.133`, `SwingSFX:0.150`, `HitStart:0.217`, `HitApex:0.258`, `HitEnd:0.300`, `CancelOpen:0.333` |
| **`RearUppercut`** *(Chin-Launcher)* | **0.65s** (`39f`) | `10f` (`0.000–0.167s`) | `4f` (`0.167–0.233s`) | **`6f`** (`0.233–0.333s`, 94→100%) | `19f` (`0.333–0.650s`) | `5f` (`0.083s`) | **UPGRADED:** `Male2_E8_UppercutRight.bvh` (mirror=False, align=8 — native Orthodox!): `[(8,0.000), (14.5,0.167), (19.5,0.233), (20.8,0.283), (22.0,0.333), (30,0.483), (38,0.650)]` *(Deep dip `f14.5` +1.2cm -> skyward apex `f20–22` **+78.3cm**!)* | `LungeStart:0.150`, `SwingSFX:0.167`, `HitStart:0.233`, `HitApex:0.283`, `HitEnd:0.333`, `CancelOpen:0.367` |
| **`LiverHook`** *(Body Rip / RMB)* | **0.58s** (`35f`) | `8f` (`0.000–0.133s`) | `4f` (`0.133–0.200s`) | **`5f`** (`0.200–0.283s`, 94→100%) | `18f` (`0.283–0.583s`) | `5f` (`0.083s`) | `Male2_E10_BodyHookRight.bvh` (mirror=True, align=10): `[(11,0.000), (18.5,0.133), (21.6,0.200), (22.1,0.242), (22.7,0.283), (30,0.433), (40,0.583)]` *(Stretches 1-frame spike `f22` into a visceral 5f rib-dig!)* | `LungeStart:0.117`, `SwingSFX:0.133`, `HitStart:0.200`, `HitApex:0.242`, `HitEnd:0.283`, `CancelOpen:0.317` |
| **`OverhandRight`** *(Heavy M2 Bomb)* | **0.72s** (`43f`) | `13f` (`0.000–0.217s`) | `5f` (`0.217–0.300s`) | **`6f`** (`0.300–0.400s`, 93→100%) | `19f` (`0.400–0.717s`) | `6f` (`0.100s`) | `Male2_E5_HookLeft.bvh` (mirror=True, align=15): `[(17,0.000), (24.5,0.217), (27.6,0.300), (28.3,0.350), (29.0,0.400), (39,0.567), (52,0.717)]` *(Fixes V2's missed peak! Locks `f27.6–29.0` = +34.2cm)* | `LungeStart:0.183`, `SwingSFX:0.217`, `HitStart:0.300`, `HitApex:0.350`, `HitEnd:0.400`, `CancelOpen:0.450` |
| **`Combo_1232`** *(3-Hit 1-2-Finisher)* | **1.35s** (`81f`) | Hit1: `6f` coil + `3f` burst + **`3f` hold** | Hit2: `10f` link + `3f` burst + **`4f` hold** | Hit3: `11f` coil + `4f` burst + **`6f` hold** | `31f` (`0.833–1.350s`) | `2f / 3f / 5f` | `Male2_Extended_1.bvh` (mirror=True, align=132): `[(134,0.00), (140,0.12), (143.3,0.18), (144.3,0.23), (150,0.40), (153.5,0.47), (154.5,0.53), (160,0.68), (162.3,0.75), (163.5,0.85), (169,1.08), (175,1.35)]` *(Hits verified peaks `f144` R-lead->L-Jab, `f154` L->R-Cross, `f162–164` L-Finisher!)* | `HitStart` at `0.18, 0.47, 0.75`; `HitEnd` at `0.23, 0.53, 0.85`; `CancelOpen:0.95` |
| **`Combo_PeekABoo`** *(4-Hit Tyson Barrage)* | **1.72s** (`103f`) | Hit1–3: rapid `3f` apex holds (`0.18–0.23`, `0.50–0.55`, `0.80–0.85`) | — | Hit4 Finisher: `5f` burst + **`6f` apex hold** (`1.18–1.28s`) | `26f` (`1.28–1.72s`) | `2f / 2f / 3f / 6f` | `Male2_Extended_1.bvh` (mirror=True, align=276): `[(278,0.00), (283.5,0.18), (284.8,0.23), (298,0.42), (300.2,0.50), (301.2,0.55), (309.5,0.80), (310.8,0.85), (320,1.08), (321.8,1.18), (323.0,1.28), (334,1.50), (344,1.72)]` *(Locks verified peaks `f284`, `f300`, `f310`, `f322`!)* | `HitStart` at `0.18, 0.50, 0.80, 1.18`; `HitEnd:1.28`; `CancelOpen:1.36` |

*(Note: `Jab` startup `8f` = 133 ms feels instant for the player yet clearly readable at 60 fps; `OverhandRight` startup `18f` = 300 ms gives opponents a fair UBG/Fight-Night slip/parry window!)*

---

## PILLAR 2: True Movement Compatibility (Full Boxing Locomotion + Punching While Walking)

### 2.1 Zero Fallback to Default Roblox Animations — Complete Boxing Locomotion Suite
In V2, `BoxingController` stopped `BoxingIdle` when `airborne` (causing Roblox's default jump/fall arms-flailing to bleed through!) and only used lower-masked footwork without a proper full-body walk/run/jump/fall/land state machine.  
In V3, **permanently disable/stop ALL default Roblox `Animate` tracks (`Core`, `Idle`, `Movement` — including Roblox's built-in `jump`, `fall`, `walk`, `run`) on character spawn**, and drive 100% of locomotion with **9 commercial-safe OSU ACCAD `Male2` clips**:

| Clip Name | Priority | Loop | Mask | Dur (s / f) | Verified ACCAD Source (30Hz) & Landmarks | Biomechanical & Speed Rules |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`BoxingWalkFwd`** | `Movement` | `true` | **FULL** (All 15!) | `0.56s` (`34f`) | `Male2_E4_QuickAdvance.bvh` (mirror=True, align=24): `[(25,0.00), (34,0.28), (43,0.56)]` *(Verified zero foot-crossing: `L-R sep = +18.7..+87.3 cm`, `3.7–8.8 st/s`! Note: `Male2_E3_Advance.bvh` is a slower stalk `2.1–5.0 st/s`, zero crossing `+24.2..+81.8 cm`, great if you also want a slow stalking walk or low-speed blend!)* | Lead foot steps forward first, rear pushes off ball of foot. Guard stays alive with subtle shoulder bob. Scale speed via `AdjustSpeed(clamp(vel / 12.0, 0.70, 1.35))` (`10–14 st/s`). |
| **`BoxingWalkBack`** | `Movement` | `true` | **FULL** | `0.56s` (`34f`) | `Male2_E6_QuickRetreat.bvh` (mirror=True, align=68): `[(70,0.00), (80,0.28), (90,0.56)]` *(Zero crossing: `L-R sep = +29.3..+80.6 cm`!)* | Rear foot initiates backward step, lead foot glides back preserving bladed stance & high guard. |
| **`BoxingWalkLeft`** | `Movement` | `true` | **FULL** | `0.50s` (`30f`) | `Male2_E10_SideStepRight.bvh` (mirror=True, align=12): `[(13,0.00), (22,0.25), (31,0.50)]` *(Zero crossing: `L-R sep = +47.7..+84.9 cm`!)* | Classic boxing lateral circle-left: lead left foot pushes laterally first, rear foot slides to restore base width. |
| **`BoxingWalkRight`** | `Movement` | `true` | **FULL** | `0.50s` (`30f`) | `Male2_E9_SideStepLeft.bvh` (mirror=True, align=14): `[(15,0.00), (24,0.25), (33,0.50)]` *(Zero crossing: `L-R sep = +40.9..+83.1 cm`!)* | Lateral circle-right: rear right foot steps out first, lead foot follows—feet NEVER cross! |
| **`BoxingRun`** *(Combat Sprint/Stalk)* | `Movement` | `true` | **FULL** | `0.52s` (`31f`) | **Hybrid Fuse:** Lower body + `LowerTorso` + `UpperTorso` forward athletic lean (`15°`) from `Male2_C3_Run.bvh` (`[(20,0.00), (28,0.26), (36,0.52)]`, real `13.3–15.9 st/s` stride, zero foot-crossing!) **+ Upper-body tucked boxing guard** (blended 80% `STANCE_ROTS` arms with subtle `±6°` sprint cadence pump so fists stay tight at cheekbones—NEVER flailing open arms!). *(Alt pure boxing rush: `Male2_E7_SuperFastAdvance.bvh` `[(20,0.00), (31,0.26), (42,0.52)]`)* | Triggered when `horizVel > 14.5 st/s` (sprint/dash-in). `AdjustSpeed(clamp(vel / 18.0, 0.85, 1.35))`. |
| **`BoxingJump`** | `Movement` *(or `Action`)* | `false` | **FULL** | `0.34s` (`20f`) | `Male2_C19_RunToJumpToWalk.bvh` (mirror=False, align=10): `[(10,0.00), (14,0.10), (18,0.22), (22,0.34)]` *(Verified takeoff `f14` -> peak apex `f22`, `hipY=144.4cm`!)* **+ High boxing guard override (`0.85` blend on arms)** so hands stay clenched near chin on leap! | Played immediately on `HumanoidStateType.Jumping` (`fadeIn = 0.05s`). Strip raw BVH vertical jump translation `pos_lt[:, 1]` beyond `±0.25` studs because Roblox's `Humanoid` physics engine ALREADY launches `HumanoidRootPart` upward! |
| **`BoxingFall`** | `Movement` | `true` | **FULL** | `0.50s` (`30f`) | `Male2_C19_RunToJumpToWalk.bvh` (`f22..f30` mirrored symmetric ping-pong `[(22,0.00), (26,0.25), (22,0.50)]`) OR `Male2_B18_WalkToLeapToWalk.bvh` (`[(78,0.00), (83,0.25), (78,0.50)]`) **+ tucked chin/guard override**. | Played on `HumanoidStateType.Freefall` (`fadeIn = 0.10s`). Athletic braced knees (`~35°` flexion), staggered lead/rear boots ready for impact, guard tight at face. |
| **`BoxingLand`** | `Action` | `false` | **FULL** | `0.30s` (`18f`) | `Male2_C19_RunToJumpToWalk.bvh` (`[(32,0.00), (36,0.10), (41,0.20), (46,0.30)]` — verified shock-absorption dip `hipY=73.5cm` at `f36` -> athletic rise `94.2cm` at `f46`!) + seam-locked end to `STANCE_ROTS` + guard tucked. | Played on `HumanoidStateType.Landed` (`fadeIn = 0.04s`). Immediately cancelable (`cancelOpen = true` from frame 0!) so player can throw a jump-in Jab/Hook with zero sluggish lock! |

**Why `BoxingWalk*` MUST Be FULL-BODY (`mask = nil`) Instead of `LOWER`-Only:**
- When the fighter walks **without punching**, a full-body `BoxingWalk*` (`Priority = Movement`) drives the legs, pelvis glide, subtle counter-rotating torso, and bobbing guard cleanly (overriding `Idle` priority `BoxingIdle`).
- When the fighter **punches while walking**, the `Action`-priority `_Upper` strike overrides ONLY the upper body (`UpperTorso..Hands`), cleanly leaving `BoxingWalk*` in 100% control of `LowerTorso` + legs!
- **360° Smooth 4-Way Directional Mixing (in `BoxingController`):**
  ```luau
  local localVel = hrp.CFrame:VectorToObjectSpace(Vector3.new(hrp.AssemblyLinearVelocity.X, 0, hrp.AssemblyLinearVelocity.Z))
  local fwdAmt = math.max(0, -localVel.Z) -- Roblox -Z is forward
  local backAmt = math.max(0, localVel.Z)
  local rightAmt = math.max(0, localVel.X)
  local leftAmt = math.max(0, -localVel.X)
  local total = math.max(fwdAmt + backAmt + rightAmt + leftAmt, 1e-4)
  -- AdjustWeight on all 4 Movement tracks proportionally (with 0.08s fade) & match phase/speed!
  ```
  *(Note: Keep all 4 walk tracks phase-synchronized or use a small deadzone `0.05` so diagonal W+A smoothly blends `BoxingWalkFwd (0.5)` + `BoxingWalkLeft (0.5)` with zero foot fighting!)*

### 2.2 Full-Body Stationary Strikes vs. Upper-Body-Only Moving Strikes (`Pose.Weight = 0` Math)
**Question Checked:** *Does keeping `LowerTorso` at `Pose.Weight = 0` + legs at `Pose.Weight = 0` (with `UpperTorso` + `Head` + `Arms` at `Pose.Weight = 1`, `Priority = Action` over `Movement` `BoxingWalk*`) let `BoxingWalk*` drive hips & legs cleanly while `UpperTorso` delivers dramatic boxing torque?*

**VERIFIED ANSWER: YES — WITH TWO MANDATORY KINEMATIC RULES!**
1. **Roblox `KeyframeSequence` Tree Rule:** Because `UpperTorso` is a child of `LowerTorso` in Roblox's `Pose` hierarchy (`HumanoidRootPart -> LowerTorso -> UpperTorso`), `LowerTorso` **MUST remain present as a parent `Pose` node with `Pose.Weight = 0` and `Pose.CFrame = CFrame.identity`** (and all 6 leg bones set to `Pose.Weight = 0` or omitted). Under Roblox's permanent `AnimationWeightedBlendFix` (Phase 3), `Weight = 0` on `LowerTorso` + legs hands **100% control** of `Root.Transform` and all leg joints to the `Movement`-priority `BoxingWalk*` track, while `Weight = 1` on `UpperTorso`..`Hands` gives the `Action`-priority strike **100% control** of `Waist.Transform`, `Neck.Transform`, and both arms.
2. **The Parent-Inheritance & Hip-Torque Compensation Rule (CRITICAL!):**
   In R15, `UpperTorso.CFrame = LowerTorso.CFrame * Waist.C0 * Waist.Transform * Waist.C1^-1`.
   - **Rule A (Stabilize Walk Pelvis):** In `BoxingWalkFwd/Back/Left/Right`, clamp `LowerTorso` yaw oscillation tightly around the Orthodox bladed stance (`±6°–8°` max sway around `STANCE_ROTS["LowerTorso"]`). Because real boxers glide without crossing feet or swinging their pelvis wildly, `UpperTorso` inherits a rock-steady combat base with zero "broken spine" wobble!
   - **Rule B (Fold Lost Hip Torque Into `UpperTorso` When Compiling `_Upper` Clips!):**
     In a stationary full-body mocap punch, total shoulder rotation (`~45°–58°`) is split roughly 45% in `LowerTorso` (`~20°–25°`) and 55% in `UpperTorso` (`~25°–33°`). Simply zeroing `LowerTorso` would delete 45% of the punch's visual power—making walking punches look stiff and "arm-punchy"!
     **V3 Compiler Formula for every `*_Upper` clip (`Jab_Upper`, `Cross_Upper`, `LeadHook_Upper`, `RearUppercut_Upper`, `LiverHook_Upper`, `OverhandRight_Upper`):**
     ```python
     # Extract the hip rotation delta contributed by LowerTorso relative to canonical Orthodox stance
     R_hip_delta = STANCE_ROTS["LowerTorso"].T @ out_rots["LowerTorso"][f]
     rv_hip = Rotation.from_matrix(R_hip_delta).as_rotvec()  # [pitch_x, yaw_y, roll_z]
     # Transfer 65% of hip yaw, 45% of hip pitch, 35% of hip roll into UpperTorso (Waist)!
     rv_transfer = np.array([
         np.clip(rv_hip[0] * 0.45, math.radians(-16), math.radians(16)),
         np.clip(rv_hip[1] * 0.65, math.radians(-30), math.radians(30)),
         np.clip(rv_hip[2] * 0.35, math.radians(-12), math.radians(12)),
     ])
     # Pre-multiply into UpperTorso so rotation happens around Waist axis, then clamp total Waist yaw <= +/-52 deg
     out_rots_upper["UpperTorso"][f] = Rotation.from_rotvec(rv_transfer).as_matrix() @ out_rots["UpperTorso"][f]
     # VOR Head Counter-Stabilization: counter-rotate 75% of transferred yaw so eyes stay locked on target!
     out_rots_upper["Head"][f] = out_rots["Head"][f] @ rot_axis("Y", -math.degrees(rv_transfer[1]) * 0.75)
     ```
     This gives walking punches **massive, crisp, dramatic boxing torso torque** while the boxer's feet continue stepping fluidly across the ring!

### 2.3 Seamless Mid-Punch Movement Start/Stop Blending (Zero-Pop Hot-Swap Protocol)
What if the player throws a stationary `Cross` (full-body) and starts holding `W/A/S/D` at `t = 0.16s`—or starts `Cross_Upper` while walking and releases movement mid-punch?
- **Compiler Guarantee:** Every single punch (`Jab`, `Cross`, `LeadHook`, `RearUppercut`, `LiverHook`, `OverhandRight`) is compiled as a **matched pair**: `Punch` (`mask = nil`, full-body) + `Punch_Upper` (`mask = "UPPER"`, `LowerTorso`+legs `Weight = 0`), with **IDENTICAL `duration`, `nFrames`, and `markers` timestamps**.
- **Runtime Controller Hysteresis Hot-Swap (Zero Frame Skip, Zero Double-Hit!):**
  - Track `activeSwingId: number` (incremented once per attack input) and `hitFiredForSwing: boolean` so swapping tracks NEVER double-fires `HitStart` or `CancelOpen`.
  - Use **hysteresis thresholds** (`START_WALK_VEL = 2.0 st/s`, `STOP_WALK_VEL = 0.8 st/s`) so tiny physics jitter never oscillates tracks:
    - If `activeIsFullBody == true` and `horizVel > 2.0`:
      ```luau
      local curTime = activeTrack:GetTimePosition()
      local upperTrack = tracks[activeBaseName .. "_Upper"]
      upperTrack:Play(0.08, 1, currentSpeed)
      upperTrack:SetTimePosition(curTime)
      activeTrack:Stop(0.08) -- smoothly hands LowerTorso + legs back to BoxingWalk* over 80ms!
      activeTrack = upperTrack
      activeIsFullBody = false
      ```
    - If `activeIsFullBody == false` and `horizVel < 0.8` (player planted feet mid-punch):
      Swap `upperTrack -> fullTrack` with the exact same `SetTimePosition(curTime)` + `0.09s` crossfade!
  - *(Why Matched-Pair Hot-Swap beats splitting every clip into `Upper + Lower` additive tracks: you get full compensated thoracic torque when moving AND authentic mocap pelvis-driven foot pivot when planted, at virtually zero extra memory since `_Upper` only stores 8 joints in Shoemake Cubic S³ ~0.6 KB each!)*

---

## PILLAR 3: Full Suite of Receiving-Side (Victim) Animations (7 Clips)

### 3.1 Commercial-Safe MoCap Dataset Audit (What We Have on Disk)
| Dataset on Disk | License | Commercial Safe? | Usable Hit-React / Stagger / KO Content |
| :--- | :--- | :--- | :--- |
| **OSU ACCAD `Male2`** (`mocap/accad/`) | **CC BY 3.0** *(credit: Open Motion Project by ACCAD/OSU)* | **YES (100% Safe)** | **Blocks:** `Male2_E17_BlockMiddleHigh.bvh` (ideal shell base for `Recv_GuardBlock`), `E18_BlockMiddleLow`, `E11/E13/E15/E16`. **Crouch drop:** `Male2_D14_ReadyToCrouch.bvh` & `Male2_A7_Crouch.bvh` (knee-drop biomechanics for `Recv_LiverShot`). **No** punch-whiplash stagger clips. |
| **CMU MoCap** (`mocap/cmu/`) | **Permissive Academic/Commercial** *(credit CMU Graphics Lab; cannot resell raw mocap)* | **YES (100% Safe)** | `90_16_knockdown.bvh` (dynamic impact fall — note: ends **prone/face-down**, `chestFrontY = -0.97`!), `76_04_guard.bvh`, `77_09_duck.bvh`, `13_17_boxing.bvh`, `143_23_punching.bvh`. CMU overall lacks dedicated standing hit-react trials. |
| **`mocap/inhac/inhac_hit_*.bvh`** | **GPL-3.0 Copyleft** *(Shen et al., IEEE TVCG 2020)* | **NO — DO NOT SHIP IN CLOSED-SOURCE GAME!** | **Avoid compiling directly** into commercial Roblox assets due to GPL-3.0 copyleft contamination risk. |

**V3 Strategy for Receiving Animations:** Build `Recv_GuardBlock` directly over ACCAD `Male2_E17_BlockMiddleHigh.bvh` + damped RK4 compression; build the other 6 `Recv_*` clips using **multi-wave staggered biomechanical PCHIP envelopes** layered onto our ACCAD canonical `STANCE_POS` / `STANCE_ROTS` (fixing V2 `HitReact`'s awkward raised-arms look by implementing authentic **head-first whiplash propagation, defensive arm flinch/clutch, knee buckle, and grounded stagger steps**!).

### 3.2 Exact 60 FPS Biomechanical & Key-Pose Specifications (All 7 Victim Clips)
*All Euler deltas `[Rx, Ry, Rz]` are in degrees applied relative to `STANCE_ROTS` (or `HighGuard` for `Recv_GuardBlock`), verified with `compile_boxing_v2.py` signs (`+Rx`=chin up/arch back, `-Rx`=fold forward, `+Ry`=turn LEFT, `-Ry`=turn RIGHT, `+Rz`=lean LEFT, `-Rz`=lean RIGHT). All clips use `Priority = Action3` (interrupts attacks/guards, interrupted by `KnockdownKO` `Action4`) and exact foot-sole grounding (`REST_FLOOR_Y`) except `Recv_Uppercut`'s intentional 4-frame heel lift!*

#### 1. `Recv_JabHead` — Quick Head Snap-Back & Nose/Chin Whip (`0.38s` / `23f`)
- **Staggered Kinetic Wave (PCHIP Peak Frames):**
  - `Head` snaps FIRST: peaks at **`f3` (`0.050s`)**, holds `2f` (`f3–f5`), elastic snap-back with `-12%` chin-tuck rebound at `f15`, settled `f23`.
  - `UpperTorso` / `Arms` flinch `2f` later: peak at **`f5` (`0.083s`)**, settle `f22`.
  - `LowerTorso` / `Legs` weight-shift rock: peak at **`f7` (`0.117s`)**, settle `f23`.
- **Peak Joint Deltas (at peak envelope `= 1.0`):**
  - `LowerTorso` pos: `[+0.02, -0.05, +0.16]` (crisp 0.16-stud rock onto rear heel) | rot: `[+5°, -4°, 0°]`
  - `UpperTorso`: `[+11°, -7°, -3°]` (subtle upper-back pop)
  - `Head`: **`[+30°, -12°, -8°]`** (sharp nose-up chin snap + slight glance right from opponent's left jab!)
  - `LeftUpperArm` / `RightUpperArm`: `[+6°, +4°, +10°]` / `[+8°, -4°, -10°]` (instinctive **tight defensive flinch** toward face—NOT arms flying wide!)
  - `RightUpperLeg`/`LowerLeg`: `[-6°, 0°, 0°]` / `[-12°, 0°, 0°]` (rear knee absorbs micro-rock)
- **Markers:** `ImpactPeak:0.050`, `CancelOpen:0.250`.

#### 2. `Recv_CrossHeavy` — Violent Head Whip, Arched Back & Staggered Back-Step (`0.60s` / `36f`)
- **Staggered Kinetic Wave:**
  - `Head` whiplash: blistering `3f` snap peaking **`f4` (`0.067s`)**, held through `f8` (`0.133s`), heavy pendulum recoil (`-16%` chin drop at `f24`), recovers `f36`.
  - `UpperTorso` arch & twist: peaks **`f7` (`0.117s`)**, holds `f7–f11`, recovers `f36`.
  - `LowerTorso` & **Rear Stagger Step**: hips thrust back `+0.48` studs (`+Z`), right foot lifts `0.18` studs (`f8–f13`) and plants wide behind (`f14`) to catch balance!
- **Peak Joint Deltas:**
  - `LowerTorso` pos: `[+0.08, -0.22, +0.48]` | rot: `[+14°, +16°, +5°]` *(struck on left side/center of jaw by opponent's Right Cross -> turns torso slightly LEFT `+Ry`)*
  - `UpperTorso`: **`[+24°, +20°, +8°]`** (dramatic arched spine & exposed sternum)
  - `Head`: **`[+42°, +26°, +14°]`** (violent back-and-left whip!)
  - `LeftUpperArm` / `RightUpperArm`: `[-8°, -12°, -24°]` / `[-10°, +14°, +26°]` (arms knocked slightly outward/down off guard line—clean silhouette, NOT cheering upward!) | `LowerArms`: `[-18°, 0, 0]` / `[-22°, 0, 0]` (elbows drop open slightly)
  - `RightUpperLeg`/`LowerLeg`: swings back `[-24°, 0, 0]` / `[-30°, 0, 0]` (`f8–f14` stagger catch-step), `LeftUpperLeg`/`LowerLeg`: `[+18°, 0, 0]` / `[-24°, 0, 0]`
- **Markers:** `ImpactPeak:0.067`, `Step:0.233`, `CancelOpen:0.467`.

#### 3. `Recv_HookLeft` — Rotational Jaw Spin Left, Torso Counter-Whip & Lateral Stumble (`0.58s` / `35f`)
*(Opponent's Lead Left Hook strikes victim's RIGHT jaw -> drives victim's head & shoulders violently to victim's LEFT (`-X`, `+Ry`)!)*
- **Staggered Kinetic Wave:**
  - `Head` rotational whip: explodes in `3f` to peak **`f4` (`0.067s`)**, holds `f4–f7`, snaps back `f22–f35`.
  - `UpperTorso` follow-through torque: peaks **`f7` (`0.117s`)** chasing the jaw spin!
  - `LowerTorso` lateral stumble (`-0.42` studs left `-X`, `+0.18` studs back `+Z`): left foot catches lateral stagger step at **`f12` (`0.200s`)**.
- **Peak Joint Deltas:**
  - `LowerTorso` pos: `[-0.42, -0.20, +0.18]` | rot: `[+6°, +24°, +12°]`
  - `UpperTorso`: **`[+10°, +36°, +16°]`** (massive sideways rotational whip!)
  - `Head`: **`[+16°, +52°, +24°]`** (signature boxing hook jaw-spin—head twists >50° left with cheek roll!)
  - `LeftUpperArm` / `RightUpperArm`: `[+12°, -20°, -22°]` / `[+4°, +24°, +18°]` (right arm whipped across/open, left arm braces outward for balance)
  - `LeftUpperLeg`/`LowerLeg`: abducts left `[+14°, +10°, -18°]` / `[-28°, 0, 0]` catching lateral stumble; `RightUpperLeg`: `[+8°, 0, +10°]`
- **Markers:** `ImpactPeak:0.067`, `Step:0.200`, `CancelOpen:0.450`.

#### 4. `Recv_Uppercut` — Chin Launched Skyward, Chest Thrust Back & Heel Lift (`0.68s` / `41f`)
- **Staggered Kinetic Wave (Vertical Launch Physics!):**
  - `Head` skyrockets vertically: peaks **`f4` (`0.067s`)**, extreme hyperextension hold **`f4–f9` (`0.067–0.150s`)**!
  - `UpperTorso` & `Shoulders` lift & hyperextend: peaks **`f7` (`0.117s`)**; shoulders shrug UP briefly (`+0.08` stud clavicular pop via `pos_overrides`!).
  - **Airborne Heel-Lift Window (`f6–f10`, `0.100–0.167s`):** Bypass foot-sole clamp during `f6–f10` and inject a smooth parabolic `+0.15` stud vertical launch (`LowerTorso` Y `+0.15` studs, ankles plantar-flexed `Rx(-22°)` so heels visibly pop off the canvas!), followed by **dead-weight knee buckle landing at `f15` (`0.250s`, `LowerTorso` drops `-0.34` studs)** and groggy rise to `f41`!
- **Peak Joint Deltas:**
  - `LowerTorso` pos: `f7`: `[0, +0.15, +0.22]` -> `f15`: `[0, -0.34, +0.44]` | rot: `[+18°, -6°, 0°]`
  - `UpperTorso`: **`[+32°, -8°, 0°]`** (dramatic vertical back-arch!)
  - `Head`: **`[+54°, -10°, -6°]`** (chin staring straight at arena ceiling!)
  - `LeftUpperArm` / `RightUpperArm`: `[-16°, -14°, -32°]` / `[-18°, +14°, +34°]` (arms flung back-and-out as chest pops open, then collapse heavily on `f15` knee buckle!)
  - `Left/Right UpperLeg`: straightens `[-10°]` at `f7` launch, then buckles sharply `[+26°]` with `LowerLeg` `[-48°]` at `f15` landing!
- **Markers:** `ImpactPeak:0.067`, `HeelLift:0.100`, `Step:0.250`, `CancelOpen:0.533`.

#### 5. `Recv_LiverShot` — Iconic 2-Stage Delayed Vagus-Nerve Gut-Crunch (`1.10s` / `66f`)
*(The signature Hajime no Ippo / Canelo / Ryan Garcia body-shot reaction — MUST have the famous delayed pain fold!)*
- **3-Stage Biomechanical Timeline:**
  - **Stage 1 — Kinetic Rib Shock (`f0–f9`, `0.000–0.150s`):** Brief stiff oblique contraction! `UpperTorso` twitches forward only `-14°` and right-crunches `Rz(-10°)`; fighter tries to hold guard up for ~5 frames (`f4–f9`)—the classic *"uh-oh, delay"* freeze!
  - **Stage 2 — Parasympathetic Vagus-Nerve Double-Over (`f10–f36`, `0.150–0.600s`):** Muscle tone collapses!
    - `LowerTorso` drops straight down **`-0.72` studs** (`hipY` collapses deep like `Male2_D14_ReadyToCrouch`!), `LowerTorso` pitches forward `Rx(-18°)`.
    - `UpperTorso` folds **`-55°` forward (`Rx(-55°)`) + `-14°` right-side liver crunch (`Rz(-14°)`) + `-16°` inward twist (`Ry(-16°)`)** — folding the ribcage tightly over the right floating ribs!
    - `Head` drops heavy (`Rx(-24°)` chin to chest, gasping), peaks at `f26` (`0.433s`), **agonizing hold `f24–f38` (`0.400–0.633s`)** with subtle 4 Hz trembling (`±2°` micro-shudder)!
    - **Arms wrap right ribs (liver clutch!):** `RightUpperArm` pins elbow hard into right flank (`Rx(+24°), Rz(-14°)`), `RightLowerArm` folds tightly across right liver (`Rx(+108°)`). `LeftUpperArm` crosses belly toward right floating ribs (`Rx(+32°), Ry(-28°), Rz(+22°)`), `LeftLowerArm` folds `Rx(+96°)`.
    - **Legs / Knees:** Deep valgus knee-buckle (`Left/Right UpperLeg` `Rx(+48°)` / `Rx(+44°)`, `LowerLeg` `Rx(-82°)` / `Rx(-78°)`, heels lift slightly as knees nearly touch mat!).
  - **Stage 3 — Strained Recovery (`f39–f66`, `0.650–1.100s`):** Heavy, slow eccentric push-up from thighs (`smootherstep`), right arm lingers over ribs `4f` longer than left arm before painfully restoring Orthodox guard at `f66`!
- **Markers:** `ImpactPeak:0.067`, `LiverCollapse:0.250`, `AgonyHold:0.433`, `CancelOpen:0.883`.

#### 6. `Recv_GuardBlock` — Tight High-Guard Shell Impact Compression (`0.26s` / `16f`)
- **Base:** ACCAD `Male2_E17_BlockMiddleHigh.bvh` (mirrored) canonical `HighGuard` pose (`UPPER` or `FULL`—recommend **FULL** with light rear-heel brace so stationary block shows grounded weight, OR `UPPER` variant if blocking while walking!).
- **Envelope:** 2nd-order underdamped impulse (`f_hz = 7.2`, `zeta = 0.52`): hits peak compression in **`2f` (`0.033s`)**, holds tight braced resistance `f2–f5` (`0.033–0.083s`), single tiny elastic rebound, clean settle at `f16` (`0.267s`).
- **Peak Joint Deltas (relative to `HighGuard`):**
  - `LowerTorso` pos: `[0, -0.14, +0.18]` (sinks into legs + slight back-rock—solid steel wall!)
  - `UpperTorso`: `[+9°, +5°, -3°]` (compressed rock-back)
  - `Head`: `[-10°, 0, 0]` (chin tucks EVEN DEEPER behind gloves!)
  - `Left/Right UpperArm`: `[+6°, +8°, +6°]` / `[+6°, -8°, -6°]` (gloves clamp **TIGHTER** inward against temples—zero separation!)
- **Markers:** `ImpactPeak:0.033`, `CancelOpen:0.150`.

#### 7. `Recv_GuardBreak` — Shell Shattered Wide Open + Dizzy Stumble (`0.88s` / `53f`)
*(Sifu / UBG posture-break devastation — unmistakable 100% open-chest vulnerable silhouette!)*
- **Staggered Kinetic Wave:**
  - **Shockwave Blow-Open (`f0–f8`, `0.000–0.133s`):** Starts from `HighGuard` shell (`f0`) and violently explodes BOTH arms wide apart (`f6–f16` hold!).
  - **Exposed Stumble & Dizzy Sway (`f10–f38`, `0.167–0.633s`):** Two heavy backward stagger steps (`RightFoot` `f14`, `LeftFoot` `f26`), `LowerTorso` displaced `+0.62` studs back, torso arched & swaying side-to-side (`Rz` sinusoidal dizzy sway `±14°` at `1.8 Hz`), head lolling loosely!
  - **Frantic Guard Re-Raise (`f39–f53`, `0.650–0.883s`):** Rapid desperate snap of both arms back into Orthodox guard.
- **Peak Joint Deltas (at `f8–f18` blow-open):**
  - `LowerTorso` pos: `[+0.06, -0.26, +0.62]` | rot: `[+14°, -10°, -8°]`
  - `UpperTorso`: **`[+24°, -14°, -10°]`** (chest completely flung open & helpless!)
  - `Head`: **`[+34°, +18°, +16°]`** -> sways to `[+18°, -22°, -14°]` at `f26` (dazed head roll!)
  - **Arms Blown Wide Open:** `LeftUpperArm`: **`[-12°, -26°, -58°]`**, `LeftLowerArm`: `[-52°, 0, 0]`; `RightUpperArm`: **`[-14°, +28°, +62°]`**, `RightLowerArm`: `[-56°, 0, 0]` (both elbows thrown wide past shoulder line—instantly readable from across the ring!).
- **Markers:** `ImpactPeak:0.083`, `GuardShatter:0.100`, `Step:0.233`, `Step:0.433`, `CancelOpen:0.767`.

---

## PILLAR 4: EXACT Mathematical Proof & Fix for Floating `KnockdownKO` on Roblox R15

### 4.1 Exact Root Causes of Why `KnockdownKO` Floated in V2
We audited `boxing_v2_clips.json` directly with forward kinematics and found **FIVE compounding causes**:
1. **`min_body_y` Clamped Dangling Limbs, Not the Torso Back:** At `f45` (`0.75s`), `RightHand` hung `1.5 studs` beneath the chest, so `min_body_y` pinned `RightHand` to `-3.192`, leaving `UpperTorso` floating **`+0.94` to `+1.44` studs in mid-air**! Even on the final frame `f67`, a diagonally rolled `LeftUpperLeg` corner stopped `LowerTorso` at `t_y = -1.311` (instead of `-1.6924` / `-1.8500`), leaving `UpperTorso`, `LowerTorso`, `Head`, and `Feet` hovering **`+0.15` to `+0.53` studs** above the mat!
2. **CMU `90_16_knockdown.bvh` Ends PRONE (Face-Down), Not Supine:** Direct BVH normal audit proved `90_16_knockdown.bvh` (`f240–f345`), `Male2_A8_CrouchToLie.bvh`, and `Male2_A9_Lie.bvh` ALL end **PRONE (`chestFrontY = -0.97` to `-1.00`)** with elbows/knees tucked underneath!
3. **Rig Geometry Mismatch (`Root.C0.Y = -0.65` vs `-1.0000`):** Classic Blocky R15 (`HipHeight = 2.0`, `Root.C0.Y = -0.65`) and Place1 `CreateHumanoidModelFromDescription` (`HipHeight = 2.1924`, `Root.C0.Y = -1.0000`) differ by **`0.35` studs on `Root.C0.Y`** and **`0.1924` studs on `HipHeight`**!
4. **Roblox `Animator` `HipHeight / 2.0` Translation Scaling:** Roblox scales `KeyframeSequence` `Pose.CFrame.Position` translations relative to standard `HipHeight = 2.0` (`scale = Humanoid.HipHeight / 2.0`), shifting `t_y` vertically on any rig whose `HipHeight != 2.0`!
5. **`Head` Depth (`1.16–1.20`) > `Torso` Depth (`1.00`) + Post-Clip Idle Snap:** A flat-lying head sits `0.08–0.10` studs deeper than the torso (causing either floor-sink or `+0.10` torso float), and when non-looped `KnockdownKO` finishes, `BoxingController` snapped back to standing `BoxingIdle`!

### 4.2 Exact Mathematical Proof (Motor6D Supine Floor-Flush Formula)
In Roblox, the `Humanoid` maintains the standing `HumanoidRootPart` center at:
$$y_{\text{HRP}} = y_{\text{floor}} + H_{\text{hip}} + \frac{H_{\text{HRP}}}{2}$$
Defining floor height in `HumanoidRootPart` local space (`y_HRP = 0`):
$$y_{\text{floor,rel}} = -\left(H_{\text{hip}} + \frac{H_{\text{HRP}}}{2}\right)$$

The `Root` `Motor6D` (`Part0 = HumanoidRootPart`, `Part1 = LowerTorso`) satisfies:
$$\text{LowerTorso.CFrame} = \text{HRP.CFrame} \cdot C_0 \cdot \text{Transform} \cdot C_1^{-1}$$
where $C_0 = (0, c_{0y}, 0)$, $C_1 = (0, c_{1y}, 0)$, and $\text{Transform} = (\mathbf{t}_{\text{eff}}, R_{\text{LT}})$ with $\mathbf{t}_{\text{eff}} = (t_x, t_{y,\text{eff}}, t_z)$.  
Expanding the position vector gives:
$$\mathbf{p}_{\text{LT}} = \mathbf{c}_0 + \mathbf{t}_{\text{eff}} - R_{\text{LT}} \mathbf{c}_1$$

Now rotate `LowerTorso` backward around `+X` by supine pitch angle $\theta$ (`R_LT = Rx(+θ)`):
$$R_x(\theta) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix}$$
Verify orientation at $\theta = +90^\circ$ (lying flat supine on the back):
- Local `+Y` (pelvis $\to$ head): $R_x(+90^\circ)[0, 1, 0]^T = [0, 0, +1]^T$ (head points backward along `+Z` on the canvas).
- Local `+Z` (back surface of torso): $R_x(+90^\circ)[0, 0, +1]^T = [0, -1, 0]^T$ (back faces straight DOWN `-Y` onto the floor!).
- Local `-Z` (chest/face front): $R_x(+90^\circ)[0, 0, -1]^T = [0, +1, 0]^T$ (face stares straight UP at arena lights!).
- `C1` offset contribution: $R_x(\theta)[0, c_{1y}, 0]^T = [0, c_{1y}\cos\theta, c_{1y}\sin\theta]^T$.

Therefore, the exact vertical center of `LowerTorso` at any backward pitch $\theta$ is:
$$y_{\text{LT,center}}(\theta) = c_{0y} + t_{y,\text{eff}} - c_{1y}\cos\theta$$

**Check #1 — Standing Rest ($\theta = 0^\circ,\; t_{y,\text{eff}} = 0$):**
- **Standard Classic Blocky R15** ($H_{\text{hip}} = 2.00,\; H_{\text{HRP}} = 2.00,\; c_{0y} = -0.65,\; c_{1y} = -0.20$):
  - $y_{\text{HRP}} = y_{\text{floor}} + 2.00 + 1.00 = y_{\text{floor}} + 3.00$ ($y_{\text{floor,rel}} = -3.00$).
  - $y_{\text{LT,rest}} = -0.65 - (-0.20) = -0.45 \implies y_{\text{floor}} + 3.00 - 0.45 = \mathbf{y_{\text{floor}} + 2.55}$! *(Matches prompt exact value!)*
- **Place1 `CreateHumanoidModelFromDescription` Blocky R15** ($H_{\text{hip}} = 2.1924,\; H_{\text{HRP}} = 2.00,\; c_{0y} = -1.0000,\; c_{1y} = -0.2002$):
  - $y_{\text{floor,rel}} = -3.1924$; $y_{\text{LT,rest}} = -1.0000 - (-0.2002) = -0.7998 \implies \mathbf{y_{\text{floor}} + 2.3926}$.

**Check #2 — Supine On-Back ($\theta = +90^\circ \implies \cos 90^\circ = 0$):**
Notice the **critical `-c1_y` pivot disappearance**: at $\theta = 90^\circ$, the `+0.20` stud standing lift from `-c1_y` rotates completely horizontal (`-0.20` along `Z`), leaving:
$$y_{\text{LT,center}}(90^\circ) = c_{0y} + t_{y,\text{eff}}$$
Because local `+Z` now points straight down (`-Y`), the back surface of `LowerTorso` and `UpperTorso` (depth $D_{\text{torso}} = \text{Size.Z} = 1.00$, half-depth $= 0.50$) lies at:
$$y_{\text{back}} = c_{0y} + t_{y,\text{eff}} - \frac{D_{\text{torso}}}{2}$$
Setting $y_{\text{back}} = y_{\text{floor,rel}} = -(H_{\text{hip}} + H_{\text{HRP}}/2)$ solves **EXACTLY** for the required `Root` (`LowerTorso`) effective Y-offset:
$$\boxed{t_{y,\text{eff}} = -\left(H_{\text{hip}} + \frac{H_{\text{HRP}}}{2} + c_{0y} - \frac{D_{\text{torso}}}{2}\right)}$$

#### Exact Evaluated Values (FK-Verified to `0.0000` Studs):
1. **Standard Classic Blocky R15** ($H_{\text{hip}} = 2.00,\; H_{\text{HRP}} = 2.00,\; c_{0y} = -0.65,\; c_{1y} = -0.20,\; D_{\text{torso}} = 1.00$):
   $$t_{y,\text{eff}} = -(2.00 + 1.00 + (-0.65) - 0.50) = \mathbf{-1.8500\text{ studs}}$$
   *(Total pelvis center drop = `2.55 - 0.50 = 2.05` studs: `0.20` from `C1` rotating horizontal + `1.85` from `Root.Transform.Position.Y`!)*
2. **Place1 `CreateHumanoidModelFromDescription` Blocky R15** ($H_{\text{hip}} = 2.1924,\; H_{\text{HRP}} = 2.00,\; c_{0y} = -1.0000,\; c_{1y} = -0.2002,\; D_{\text{torso}} = 1.00$):
   $$t_{y,\text{eff}} = -(2.1924 + 1.0000 + (-1.0000) - 0.5000) = \mathbf{-1.6924\text{ studs}}$$
   *(Note: If played through native Roblox `Animator` which scales translations by `HipHeight / 2.0 = 1.0962`, authored raw keyframe Y = `-1.6924 / 1.0962 = -1.5439` studs; OR author cleanly for `HH = 2.0` (`-1.8500`) and apply the 6-line universal runtime calibration below!)*

### 4.3 Simultaneous Zero-Gap / Zero-Sink Contact on ALL 4 Surfaces (Torso, LowerTorso, Head, Heels)
Using our FK solver (`verify_final_numbers.py`), these exact supine end-pose angles put **EVERY SINGLE CONTACT SURFACE FLUSH AT `floorY ± 0.001` studs**:
- **`LowerTorso`**: `Rx(+90.0°)`, `t_y = t_y_eff` $\implies$ back surface at **`floorY + 0.0000`**!
- **`UpperTorso` (`Waist`)**: **`Rx(-3.6°)`** on Classic (`Head.Z = 1.20`, `L_UT = 1.60`) or **`Rx(-2.7°)`** on Place1 (`Head.Z = 1.16`, `L_UT = 1.698`) — subtle anatomically realistic lumbar arch lifts the `Neck` pivot by exactly `L_UT * sin(|Waist|) = +0.100` (or `+0.080`) studs, compensating the exact thickness delta `(D_head - D_torso)/2` while keeping `UpperTorso`'s lower-back edge at **`floorY + 0.0005`**!
- **`Head` (`Neck`)**: **`Rx(+3.6°)`** (or `+2.7°`) counter-levels the back of the skull parallel to the canvas (optional limp yaw `Ry(±18°)` on Roblox's rounded cylindrical Head mesh!) $\implies$ occiput rests at **`floorY + 0.0000`**!
- **`LeftUpperArm` / `RightUpperArm` (Sprawled Flat — ZERO Floor Clip!):** `Left: Rz(-58°) @ Rx(-waist)`, `LeftLowerArm: Rz(-16°)` | `Right: Rz(+64°) @ Rx(-waist)`, `RightLowerArm: Rz(+14°)` — arms splay naturally outward on the canvas (`floorGap = +0.06` studs, NEVER dangling down below the back!).
- **`LeftLeg` (Straight Splay) & `RightLeg` (Natural Knee Tent, Heel Flush):**
  - `LeftUpperLeg`: `Rz(-8°)`, `LeftLowerLeg`: `0°`, `LeftFoot`: `0°` $\implies$ left heel at **`floorY + 0.0000`**!
  - `RightUpperLeg`: `Rz(+10°) @ Rx(+14°)`, `RightLowerLeg`: `Rx(-28°)`, `RightFoot`: `Rx(+14°)` $\implies$ right knee arches slightly upward while right heel rests at **`floorY + 0.000`–`0.012`**!

### 4.4 V3 Knockdown Architecture (`KnockdownKO` + `KnockdownDowned` + Universal 6-Line Runtime Anchor)
1. **`KnockdownKO` (`1.24s` / `74f`, `Priority = Action4`, `Looped = false`):**
   - `f0–f10` (`0.00–0.17s`): Concussive stun launch (head snaps `Rx(+48°)`, arms drop limp, knees unlock).
   - `f11–f30` (`0.17–0.50s`): Timber/buckle collapse backward (`LowerTorso` pitches `0° -> +78°` with gravity acceleration `t^2`, hips drop cleanly toward mat while heels slide forward—ZERO floating hand clamp!).
   - `f31–f38` (`0.50–0.63s`): **Canvas Impact Slam (`CanvasImpact` marker at `0.55s`)** — back slams `Rx(+90°)` at exact `t_y_eff`, tiny damped `0.06`-stud mat bounce (`f35–f41`), arms splay outward onto mat, head bounces `+8°` and settles limp at `f48`!
   - `f49–f74` (`0.82–1.24s`): Exhausted supine sprawl settle (exact seam-match to `KnockdownDowned` frame 0!).
2. **`KnockdownDowned` (`1.60s` / `96f`, `Priority = Action4`, `Looped = true`):**
   - Seamless supine loop anchored at exact `t_y_eff`! Subtle heavy ribcage breathing (`UpperTorso` `±1.8°`), limp glove micro-twitch, slow dazed head roll `Ry(±14°)`. Played automatically on `KnockdownKO` completion (or `TimePosition >= Length - 0.05`) so the KO'd fighter **NEVER pops back up to standing `BoxingIdle`**!
3. **Universal 6-Line Luau Runtime Floor Calibration (0.000-Stud Flush on ANY Avatar Bundle/Scale):**
   To defeat ALL avatar variations (`Classic HH=2.0/C0=-0.65`, `Place1 HH=2.1924/C0=-1.00`, Rthro, Woman, scaled packages) AND Roblox's `HipHeight / 2.0` translation scaling simultaneously, add this in `BoxingController` when playing `KnockdownKO` / `KnockdownDowned`:
   ```luau
   -- Call once on character spawn to cache original Root.C0, then blend during KO fall (t = 0.25s -> 0.55s):
   local function getSupineRootCompensationY(hum: Humanoid, hrp: BasePart, rootMotor: Motor6D, upperTorso: BasePart, authoredTy: number): number
       local targetEffectiveTy = -(hum.HipHeight + hrp.Size.Y * 0.5 + rootMotor.C0.Y - upperTorso.Size.Z * 0.5)
       local animatorScale = hum.HipHeight / 2.0 -- Roblox native Animator scales KeyframeSequence root translation by HipHeight/2
       return targetEffectiveTy - (authoredTy * animatorScale)
   end
   -- Apply smoothly as Root.C0 = origRootC0 * CFrame.new(0, compY * fallAlpha, 0) during KO,
   -- and restore Root.C0 = origRootC0 cleanly on recovery/respawn!
   ```
   *(If running in FallbackMixer mode where `animatorScale = 1.0`, set `animatorScale = if track.Mode == "Native" then hum.HipHeight / 2.0 else 1.0`!)*

---

## SUMMARY V3 CLIP ROSTER (37 Total Clips — 100% Commercial-Safe ACCAD + Math-Verified Procedural)
1. **Stance & Guard (2):** `BoxingIdle` (Looped, `Idle`), `HighGuard` (Looped `UPPER`, `Action`)
2. **Full Locomotion Suite — ZERO Default Roblox Fallback (8):** `BoxingWalkFwd`, `BoxingWalkBack`, `BoxingWalkLeft`, `BoxingWalkRight`, `BoxingRun`, `BoxingJump`, `BoxingFall`, `BoxingLand`
3. **Stationary Full-Body Strikes & Combos (8):** `Jab`, `Cross`, `LeadHook`, `RearUppercut`, `LiverHook`, `OverhandRight`, `Combo_1232`, `Combo_PeekABoo`
4. **Moving Upper-Body Strikes — `LowerTorso`+Legs `Weight=0` + 65% Compensated Thoracic Torque (6):** `Jab_Upper`, `Cross_Upper`, `LeadHook_Upper`, `RearUppercut_Upper`, `LiverHook_Upper`, `OverhandRight_Upper`
5. **Defense & Taunt (4):** `SlipLeft`, `SlipRight`, `BobAndWeave`, `GloveTapTaunt`
6. **Receiving-Side / Victim Suite (7):** `Recv_JabHead`, `Recv_CrossHeavy`, `Recv_HookLeft`, `Recv_Uppercut`, `Recv_LiverShot`, `Recv_GuardBlock`, `Recv_GuardBreak`
7. **Floor-Flush Supine KO Suite (2):** `KnockdownKO`, `KnockdownDowned` *(Looped supine canvas sprawl)*
*(Total = 37 clips; or 35 if `GuardFlinch` is replaced by `Recv_GuardBlock` and `HitReact` is replaced by the 7 `Recv_*` suite — exact ~42–48 KB packed Cubic S³ Base64!)*
