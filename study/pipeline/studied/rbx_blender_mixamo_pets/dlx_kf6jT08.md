STUDIED 2026-12-14
# AI-driven Roblox R15 & R6 animation via Blender + Studio MCP: FK-only, foot-slide checks, and upper-body split
11:06 long, 30 fps. Production breakdown of automating Roblox R15 & R6 combat/idle animations with Claude Code + Blender + Studio MCP (`dlx_kf6jT08`).

## What the frames show
- **0:00–1:35 (5-pose punch & rest-pose trap):** breaks every punch into 5 poses (`1 Idle`, `2 Anticipation`, `3 Contact`, `4 Follow-through`, `5 Recovery`). Shows the Blender gotcha at `2:24`: setting a pose via Python without keying it into the Action gets silently overwritten by Blender's rest pose at render time (`Fix: key the pose INTO that Action`), which is why **rendered frame inspection is mandatory**.
- **2:46–3:31 (FK vs IK + plain grey + 0.5s timing):**
  - Left (`IK` target drag) vs Right (`FK` one rotation per joint): IK flips/twists the upper arm `160°` in one frame (looks like blocky limbs swapping faces); **FK cannot flip**, and Roblox animations store joint rotations anyway — **use FK only**.
  - Checks silhouettes on a **plain grey dummy** (`3:09`, textures hide bad poses).
  - Timing comparison (`3:31`): `1.5s` feels floaty in Roblox; combat swings belong at **`0.3s–0.7s` (`0.5s` punch)**.
- **3:54–5:01 (`calibrate_rig.py` + foot-slide number check):**
  - Community R15 Blender rigs ship with `PROPERTIES.ARM_IK_FK.* = 1.0` / `LEG_IK_FK.* = 1.0`, leaving all 12 FK bones dead until switched to **`0.0`** (`3:54`).
  - Measures planted-foot drift in studs per frame (`Kick` pass 1: `0.72` studs slide; pass 2 after rotating torso/hips over the support foot: **`max 0.09` studs**, `4:40`–`5:01`).
- **6:09–6:54 (Studio parity & Upper-body idle fix):** verifies every Roblox joint matches Blender render within **`0.00002` studs / `0.001` deg** (`9:09`), and fixes a legs-frozen idle by **animating ONLY arms + torso** (`GuardIdleUpper`, `6:54`) so Roblox's default walk plays the legs cleanly underneath.
- **7:21–9:31 (R6 custom rigs):** builds R6 rig specs directly from Studio's 6 Motor6D joint coordinates via MCP (notes R6 hip pivots sit on the outer corners of the torso, causing stiff swing arcs; applies to custom monsters like `Carry Me Home` as well).

## Technique (my words)
1. **FK-only for Roblox character animations:** avoids sudden 160° IK pole-flips on blocky limbs and maps 1:1 to Roblox `Pose` rotations.
2. **Quantify foot-slide in studs:** log support-foot world displacement every frame and pivot hips/root over the planted foot until slide <= `0.09` studs.
3. **Never touch leg tracks in upper-body idles/attacks** that play at higher priority than `Movement` walks.
4. **0.3s–0.7s combat timing + plain grey review:** judge silhouettes untextured and keep strikes snappy.

## What I take / fix
- **Checking foot-slide numerically in studs (`<= 0.09`) + rendering every pass in plain grey** is the exact verification gate for our Blender pet/character animations too.
- Remember the community R15 rig's **`IK_FK = 0.0` calibration step** (`3:54`) before keying FK bones.
