# Animal animation audit (study_copy.blend, 2026-12-17)

Measured with `audit.py` on the copy (live file untouched). 93 deformed meshes, R6 refs / *_old / AG_old skipped.

Re-run after fixes: `blender -b <file> --python audit.py -- audit.json` then `py -I make_report.py`. Strips: `blender -b <file> --python strip.py -- <abs outdir> 256 side OBJ@f,f,...` (floor drawn at z=0).

## The big findings

1. **16 animals (32 objects) hover above the floor in BOTH idle and walk**, 15 of them by exactly their rig origin height (gorilla 3.54, triceratops 4.31, elephant 3.52, mammoth 3.65, lion 3.10 ...). Cause: `gaitlib.ground_lock` uses `rig.get('ground', rig.matrix_world.translation.z)`; these rigs have no `ground` property and their origin sits at mid-body, so the lowest vertex was locked to the rig origin instead of z=0. Fix = set `rig['ground']=0` and re-run the lock (anim only, cheap). Affected: BL, CR, CW, EL, GR, KG, KT, LN, MM, OS, OW, SX, TR, UN, WF + crab (0.68) ; Pig (0.87) and Rhino (0.57) sit above z=0 even in rest pose - check their row floor.

2. **Knee/hock tearing in almost every traced quadruped walk**: worst edges are always the single 50/50 `leg`/`shin` blend ring (see worst_edges.txt). The fold angle stretches that one-ring band 2-5x (gorilla elbow 10x in the chest-beat). Needs a proper joint (pivot at the ring centre, 2-3 ring band or a rigid split with an overlap cap) AND smaller folds.

3. **Parts coming loose**: hedgehog face/nose and feet (idle), ostrich neck out of the chest (idle peck), triceratops hind thighs out of the hip, bat wings off the shoulders, axolotl toes, whale flippers, frog eyes/feet, owl/hamster/penguin small parts.

4. **Nothing plays at all**: `CB_Traced_Walk` (capybara) and `RP_Model_Walk` (red panda) have an NLA strip with NO action (capybara's CB_Idle/CB_Walk names were taken by the crab, which reuses the CB code; RP_Walk action does not exist). Everything else plays from NLA strips 0..~480 (no active action), so it only moves during timeline playback inside 0-479.

5. Loop pops (pose at last frame != first frame): BT_Hover 0.58, DG_Idle 0.29, CR_Idle 0.10, CW_Idle 0.09, LN_Idle 0.08, SH_Idle 0.06, WF_Idle 0.05.

## Ranked table (worst first)

| # | object | action | frames | bones | max stretch | p99 | edges>1.5 | separations (max gap @frame) | sink | float | low world [min,max] | loop pop | measured problems | visible problem (strips) | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CB_Traced_Walk | (none) | - | - | - | - | - | - | - | - | - | - | no animation | nothing animates | anim broken |
| 2 | RP_Model_Walk | (none) | - | - | - | - | - | - | - | - | - | - | no animation | nothing animates | anim broken |
| 3 | GR_Traced | GR_Idle | 0-180 | 22 | 10.40 | 3.24 | 32 | - | 0.000 | 3.540 | [3.54, 3.54] | 0.0 | tears 10.4x, p99 3.24 (32 edges); floats 3.54 above floor the whole cycle | chest-beat: forearms crumple into a wedge at the elbow (f78-108, stretch 10x); whole gorilla hovers 3.54 above the floor | both |
| 4 | TR_Traced_Walk | TR_Walk | 0-36 | 26 | 3.72 | 1.45 | 64 | 2 (0.17 @22) | 0.000 | 4.309 | [4.31, 4.31] | 0.0 | tears 3.7x, p99 1.45 (64 edges); 2 part(s) separate, max gap 0.17; floats 4.31 above floor the whole cycle | hovers 4.3 up; hind thigh blocks pull out of the hip (gap 0.17 at f4/f22), front knee tears 3.7x | both |
| 5 | GR_Traced_Walk | GR_Walk | 0-30 | 22 | 4.90 | 2.14 | 62 | - | 0.000 | 3.540 | [3.54, 3.54] | 0.0 | tears 4.9x, p99 2.14 (62 edges); floats 3.54 above floor the whole cycle | hovers 3.54 above the floor all cycle; hind hocks tear/kink when folded, paws tilt | both |
| 6 | LN_Traced_Walk | LN_Walk | 0-32 | 27 | 4.00 | 1.88 | 76 | - | 0.000 | 3.097 | [3.10, 3.10] | 0.0 | tears 4.0x, p99 1.88 (76 edges); floats 3.10 above floor the whole cycle | hovers 3.1 up; front knee band stretches 4x, paws scissor and tilt | both |
| 7 | KT_Traced_Walk | KT_Walk | 0-20 | 31 | 3.47 | 1.05 | 72 | 1 (0.07 @8) | 0.000 | 2.685 | [2.68, 2.68] | 0.0 | tears 3.5x, p99 1.05 (72 edges); 1 part(s) separate, max gap 0.07; floats 2.68 above floor the whole cycle | hovers 2.7 up; hind hock stretch 3.5x; a tail block separates from the body by 0.07 (f8) | both |
| 8 | BT_Traced | BT_Hover | 0-40 | 7 | 2.29 | 1.04 | 10 | 4 (0.17 @0) | 0.000 | 1.666 | [1.60, 1.67] | 0.5821 | tears 2.3x, p99 1.04 (10 edges); 4 part(s) separate, max gap 0.17; loop pop 0.58; (floats 1.60 - flier/swimmer, allowed) | hover: same wing-hinge gap (0.17); LOOP POP 0.58 - visible snap every loop | both |
| 9 | WF_Traced_Walk | WF_Walk | 0-20 | 27 | 3.82 | 1.81 | 66 | - | 0.000 | 1.980 | [1.98, 1.98] | 0.0 | tears 3.8x, p99 1.81 (66 edges); floats 1.98 above floor the whole cycle | hovers 1.98 up; hind lower leg folds into a kink, flat paws slide/tilt; hind legs weighted to BOTH bleg_L and bleg_L.001 (duplicate groups) | both |
| 10 | MM_Traced_Walk | MM_Walk | 0-40 | 30 | 4.66 | 1.04 | 46 | - | 0.000 | 3.647 | [3.65, 3.65] | 0.0 | tears 4.7x, p99 1.04 (46 edges); floats 3.65 above floor the whole cycle | hovers 3.65 up; hind leg zig-zags at the hock (lower leg kinks back), front shin bends mid-block | both |
| 11 | BR_Traced_Walk | BR_Walk | 0-32 | 26 | 4.76 | 2.21 | 66 | - | 0.004 | 0.025 | [-0.00, 0.02] | 0.0 | tears 4.8x, p99 2.21 (66 edges) | hind shin+paw smear into a long flat plank trailing behind the leg (f6-26, hock stretch 4.8x); paws slide | both |
| 12 | BT_Traced_Fly | BT_Fly | 0-16 | 7 | 2.52 | 1.05 | 10 | 4 (0.24 @0) | 0.000 | 1.624 | [1.47, 1.62] | 0.0 | tears 2.5x, p99 1.05 (10 edges); 4 part(s) separate, max gap 0.24; (floats 1.47 - flier/swimmer, allowed) | wings' inner edge pulls off the shoulders (gap 0.24 at f0); wing elbow band stretches 2.5x; body pitched ~25 deg | both |
| 13 | SX_Traced_Walk | SX_Walk | 0-30 | 25 | 4.05 | 1.02 | 66 | - | 0.000 | 2.725 | [2.73, 2.73] | 0.0 | tears 4.0x, p99 1.02 (66 edges); floats 2.73 above floor the whole cycle | hovers 2.7 up; hind legs crumple into a squashed Z at the hock every step | both |
| 14 | CW_Traced_Walk | CW_Walk | 0-36 | 27 | 2.85 | 1.28 | 32 | - | 0.000 | 2.589 | [2.59, 2.59] | 0.0 | tears 2.8x, p99 1.28 (32 edges); floats 2.59 above floor the whole cycle |  | both |
| 15 | UN_Traced_Walk | UN_Walk | 0-26 | 27 | 3.88 | 1.00 | 54 | - | 0.000 | 2.951 | [2.95, 2.95] | 0.0 | tears 3.9x, p99 1.00 (54 edges); floats 2.95 above floor the whole cycle | hovers 2.95 up; hind hock band stretches 3.9x, hoof flicks out backwards | both |
| 16 | TR_Traced | TR_Idle | 0-180 | 26 | 1.15 | 1.00 | 0 | 2 (0.07 @110) | 0.000 | 4.309 | [4.31, 4.31] | 0.0 | 2 part(s) separate, max gap 0.07; floats 4.31 above floor the whole cycle |  | both |
| 17 | BL_Traced_Walk | BL_Walk | 0-32 | 27 | 2.96 | 1.12 | 26 | - | 0.000 | 2.873 | [2.87, 2.87] | 0.0 | tears 3.0x, p99 1.12 (26 edges); floats 2.87 above floor the whole cycle |  | both |
| 18 | OS_Traced | OS_Idle | 0-180 | 11 | 1.00 | 1.00 | 0 | 1 (0.13 @18) | 0.000 | 2.285 | [2.28, 2.28] | 0.0 | 1 part(s) separate, max gap 0.13; floats 2.28 above floor the whole cycle | peck at f18: neck root swings out of the chest leaving a hole, head 0.13 off the neck; hovers 2.29 up | both |
| 19 | EL_Traced_Walk | EL_Walk | 0-40 | 30 | 1.91 | 1.05 | 4 | - | 0.000 | 3.524 | [3.52, 3.52] | 0.0 | tears 1.9x, p99 1.05 (4 edges); floats 3.52 above floor the whole cycle |  | both |
| 20 | UN_Traced | UN_Idle | 0-180 | 27 | 2.69 | 1.00 | 30 | - | 0.000 | 2.951 | [2.95, 2.95] | 0.0 | tears 2.7x, p99 1.00 (30 edges); floats 2.95 above floor the whole cycle | rear/paw strike at f88: front knee tears 2.7x, hoof hangs off the leg; hovers 2.95 up | both |
| 21 | MM_Traced | MM_Idle | 0-240 | 30 | 1.64 | 1.00 | 2 | - | 0.000 | 3.647 | [3.65, 3.65] | 0.0 | tears 1.6x, p99 1.00 (2 edges); floats 3.65 above floor the whole cycle |  | both |
| 22 | EL_Traced | EL_Idle | 0-240 | 30 | 1.64 | 1.00 | 2 | - | 0.000 | 3.524 | [3.52, 3.52] | 0.0 | tears 1.6x, p99 1.00 (2 edges); floats 3.52 above floor the whole cycle |  | both |
| 23 | BL_Traced | BL_Idle | 0-180 | 27 | 2.16 | 1.00 | 6 | - | 0.000 | 2.873 | [2.87, 2.87] | 0.0 | tears 2.2x, p99 1.00 (6 edges); floats 2.87 above floor the whole cycle |  | both |
| 24 | CR_Traced_Walk | CR_Walk | 0-30 | 28 | 2.75 | 1.04 | 30 | - | 0.000 | 1.641 | [1.64, 1.64] | 0.0 | tears 2.7x, p99 1.04 (30 edges); floats 1.64 above floor the whole cycle |  | both |
| 25 | Hedgehog | HH_Idle | 0-192 | 11 | 1.00 | 1.00 | 0 | 6 (0.17 @100) | 0.115 | 0.049 | [-0.12, 0.05] | 0.0 | 6 part(s) separate, max gap 0.17; sinks 0.12 into floor | sniff/curl at f100: face block slides forward off the head, nose pokes out, feet+belly sink 0.115 into the floor; face plate offset already at f38 | both |
| 26 | OW_Traced | OW_Idle | 0-180 | 10 | 1.00 | 1.00 | 0 | 2 (0.10 @92) | 0.000 | 1.384 | [1.38, 1.38] | 0.0 | 2 part(s) separate, max gap 0.10; floats 1.38 above floor the whole cycle |  | both |
| 27 | DG_Traced_Walk | DG_Walk | 0-24 | 26 | 2.95 | 1.77 | 60 | - | 0.027 | 0.008 | [-0.03, 0.01] | 0.0 | tears 2.9x, p99 1.77 (60 edges) |  | both |
| 28 | FR_Traced | FR_Idle | 0-120 | 9 | 2.18 | 1.00 | 4 | 4 (0.08 @112) | 0.000 | 0.000 | [0.00, 0.00] | 0.0 | tears 2.2x, p99 1.00 (4 edges); 4 part(s) separate, max gap 0.08 |  | both |
| 29 | Axolotl_Swim | AX_Swim | 0-24 | 11 | 1.30 | 1.08 | 0 | 12 (0.27 @12) | 0.000 | 0.590 | [0.51, 0.59] | 0.0 | 12 part(s) separate, max gap 0.27; (floats 0.51 - flier/swimmer, allowed) | swims (float OK) but the little toe pieces drop off the legs (gap 0.27, all four feet) | model broken |
| 30 | Pig_Walk | PG_Walk | 0-20 | 15 | 1.55 | 1.08 | 8 | - | 0.000 | 0.000 | [0.87, 0.87] | 0.0 | tears 1.6x, p99 1.08 (8 edges); floats 0.87 above floor the whole cycle |  | both |
| 31 | LN_Traced | LN_Idle | 0-210 | 27 | 1.00 | 1.00 | 0 | - | 0.000 | 3.097 | [3.10, 3.10] | 0.0828 | floats 3.10 above floor the whole cycle; loop pop 0.08 |  | anim broken |
| 32 | CW_Traced | CW_Idle | 0-180 | 27 | 1.00 | 1.00 | 0 | - | 0.000 | 2.589 | [2.59, 2.59] | 0.0873 | floats 2.59 above floor the whole cycle; loop pop 0.09 |  | anim broken |
| 33 | Penguin | PN_Idle | 0-150 | 7 | 1.00 | 1.00 | 0 | 1 (0.06 @122) | 0.040 | 0.400 | [-0.04, 0.40] | 0.0 | 1 part(s) separate, max gap 0.06; sinks 0.04 into floor |  | both |
| 34 | WF_Traced | WF_Idle | 0-210 | 27 | 1.00 | 1.00 | 0 | - | 0.000 | 1.980 | [1.98, 1.98] | 0.0543 | floats 1.98 above floor the whole cycle; loop pop 0.05 |  | anim broken |
| 35 | CR_Traced | CR_Idle | 0-210 | 28 | 1.09 | 1.00 | 0 | - | 0.000 | 1.641 | [1.64, 1.64] | 0.0976 | floats 1.64 above floor the whole cycle; loop pop 0.10 |  | anim broken |
| 36 | KG_Traced | KG_Idle | 0-180 | 10 | 1.09 | 1.00 | 0 | - | 0.000 | 2.868 | [2.87, 2.87] | 0.0 | floats 2.87 above floor the whole cycle |  | anim broken |
| 37 | KG_Traced_Walk | KG_Walk | 0-24 | 10 | 1.14 | 1.00 | 0 | - | 0.000 | 4.462 | [2.87, 4.46] | 0.0 | floats 2.87 above floor the whole cycle |  | anim broken |
| 38 | CT_Traced_Walk | CT_Walk | 0-24 | 26 | 2.04 | 1.36 | 42 | - | 0.007 | 0.005 | [-0.01, 0.00] | 0.0 | tears 2.0x, p99 1.36 (42 edges) |  | both |
| 39 | SX_Traced | SX_Idle | 0-180 | 25 | 1.00 | 1.00 | 0 | - | 0.000 | 2.725 | [2.73, 2.73] | 0.0 | floats 2.73 above floor the whole cycle |  | anim broken |
| 40 | KT_Traced | KT_Idle | 0-180 | 31 | 1.00 | 1.00 | 0 | - | 0.000 | 2.685 | [2.68, 2.68] | 0.0 | floats 2.68 above floor the whole cycle |  | anim broken |
| 41 | OS_Traced_Walk | OS_Walk | 0-24 | 11 | 1.00 | 1.00 | 0 | - | 0.000 | 2.285 | [2.28, 2.28] | 0.0 | floats 2.28 above floor the whole cycle |  | anim broken |
| 42 | WH_Traced_Walk | WH_Walk | 0-48 | 7 | 1.00 | 1.00 | 0 | 2 (0.10 @8) | 0.000 | 4.406 | [3.91, 4.41] | 0.0 | 2 part(s) separate, max gap 0.10; (floats 3.91 - flier/swimmer, allowed) |  | model broken |
| 43 | GT_Traced_Walk | GT_Walk | 0-24 | 25 | 2.81 | 1.01 | 24 | - | 0.003 | 0.002 | [-0.00, 0.00] | 0.0 | tears 2.8x, p99 1.01 (24 edges) |  | both |
| 44 | WH_Traced | WH_Idle | 0-240 | 7 | 1.00 | 1.00 | 0 | 2 (0.09 @140) | 0.000 | 4.356 | [3.96, 4.36] | 0.0 | 2 part(s) separate, max gap 0.09; (floats 3.96 - flier/swimmer, allowed) |  | model broken |
| 45 | ZB_Traced | ZB_Idle | 0-180 | 15 | 2.46 | 1.06 | 9 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | tears 2.5x, p99 1.06 (9 edges) |  | both |
| 46 | FR_Traced_Hop | FR_Hop | 0-36 | 9 | 1.05 | 1.00 | 0 | 2 (0.09 @10) | 0.000 | 0.736 | [-0.00, 0.74] | 0.0 | 2 part(s) separate, max gap 0.09 |  | model broken |
| 47 | Axolotl | AX_Idle | 0-96 | 11 | 1.14 | 1.04 | 0 | 8 (0.08 @24) | 0.000 | 0.610 | [0.44, 0.61] | 0.0 | 8 part(s) separate, max gap 0.08; (floats 0.44 - flier/swimmer, allowed) | idle floats 0.44-0.61 (OK only if it is meant to swim); toe pieces drift 0.08 off the legs | model broken |
| 48 | FF_Model_Walk | FF_Walk | 0-16 | 29 | 2.51 | 1.00 | 16 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | tears 2.5x, p99 1.00 (16 edges) |  | both |
| 49 | OW_Traced_Walk | OW_Walk | 0-20 | 10 | 1.00 | 1.00 | 0 | - | 0.000 | 1.384 | [1.38, 1.38] | 0.0 | floats 1.38 above floor the whole cycle |  | anim broken |
| 50 | HM_Traced | HM_Idle | 0-120 | 9 | 1.00 | 1.00 | 0 | 2 (0.06 @56) | 0.000 | 0.000 | [-0.00, -0.00] | 0.0 | 2 part(s) separate, max gap 0.06 |  | model broken |
| 51 | HR_Traced | HR_Idle | 0-180 | 15 | 1.95 | 1.06 | 9 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | tears 1.9x, p99 1.06 (9 edges) |  | both |
| 52 | PL_Model_Walk | PL_Walk | 0-20 | 26 | 2.09 | 1.03 | 24 | - | 0.140 | 0.000 | [-0.00, 0.00] | 0.0 | tears 2.1x, p99 1.03 (24 edges) |  | both |
| 53 | SH_Model_Walk | SH_Walk | 0-20 | 28 | 2.12 | 1.00 | 24 | - | 0.000 | 0.000 | [0.00, 0.00] | 0.0 | tears 2.1x, p99 1.00 (24 edges) |  | both |
| 54 | BN_Traced_Hop | BN_Hop | 0-20 | 10 | 1.00 | 1.00 | 0 | - | 0.209 | 0.883 | [-0.21, 0.88] | 0.0 | sinks 0.21 into floor |  | anim broken |
| 55 | CB_Traced | CB_Idle | 0-150 | 12 | 1.00 | 1.00 | 0 | - | 0.000 | 0.678 | [0.68, 0.68] | 0.0 | floats 0.68 above floor the whole cycle |  | anim broken |
| 56 | CB_Traced_Walk.001 | CB_Walk | 0-16 | 12 | 1.00 | 1.00 | 0 | - | 0.000 | 0.678 | [0.68, 0.68] | 0.0 | floats 0.68 above floor the whole cycle |  | anim broken |
| 57 | GP_Traced | GP_Idle | 0-150 | 9 | 1.60 | 1.00 | 2 | - | 0.001 | 0.897 | [-0.00, 0.90] | 0.0257 | tears 1.6x, p99 1.00 (2 edges) |  | both |
| 58 | Rhino_Walk | RH_Walk | 0-40 | 16 | 1.23 | 1.00 | 0 | - | 0.000 | 0.000 | [0.57, 0.57] | 0.0 | floats 0.57 above floor the whole cycle |  | anim broken |
| 59 | Rhino | RH_Idle | 0-160 | 16 | 1.00 | 1.00 | 0 | - | 0.020 | 0.020 | [0.55, 0.59] | 0.0 | floats 0.55 above floor the whole cycle |  | anim broken |
| 60 | Pig | PG_Idle | 0-144 | 15 | 1.00 | 1.00 | 0 | - | 0.406 | 0.037 | [0.46, 0.91] | 0.0 | floats 0.46 above floor the whole cycle |  | anim broken |
| 61 | DG_Traced | DG_Idle | 0-144 | 26 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [0.00, 0.00] | 0.2885 | loop pop 0.29 |  | anim broken |
| 62 | SH_Model | SH_Idle | 0-220 | 28 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0643 | loop pop 0.06 |  | anim broken |
| 63 | BN_Traced | BN_Idle | 0-120 | 10 | 1.00 | 1.00 | 0 | - | 0.014 | 0.000 | [-0.01, 0.00] | 0.0 | - |  | OK |
| 64 | BR_Traced | BR_Idle | 0-192 | 26 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [0.00, 0.00] | 0.0 | - |  | OK |
| 65 | Camel | CM_Idle | 0-144 | 14 | 1.00 | 1.00 | 0 | - | 0.015 | 0.015 | [-0.01, 0.01] | 0.0 | - |  | OK |
| 66 | Camel_Walk | CM_Walk | 0-32 | 14 | 1.19 | 1.07 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | - | clean: feet planted on 0, knees fold only in the air, no tearing | OK |
| 67 | CK_Traced | CK_Idle | 0-96 | 12 | 1.00 | 1.00 | 0 | - | 0.016 | 0.015 | [-0.02, 0.01] | 0.0 | - |  | OK |
| 68 | CK_Traced_Walk | CK_Walk | 0-16 | 12 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | - |  | OK |
| 69 | CT_Traced | CT_Idle | 0-144 | 26 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, -0.00] | 0.0 | - |  | OK |
| 70 | FF_Model | FF_Idle | 0-200 | 29 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0377 | - |  | OK |
| 71 | GF_Traced | GF_Idle | 0-60 | 6 | 1.00 | 1.00 | 0 | - | 0.000 | 0.715 | [0.52, 0.72] | 0.0 | (floats 0.52 - flier/swimmer, allowed) |  | OK |
| 72 | GF_Traced_Swim | GF_Swim | 0-30 | 6 | 1.00 | 1.00 | 0 | - | 0.000 | 0.710 | [0.65, 0.71] | 0.0 | (floats 0.65 - flier/swimmer, allowed) |  | OK |
| 73 | GI_Traced | GI_Idle | 0-144 | 11 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [0.00, 0.00] | 0.0 | - |  | OK |
| 74 | GI_Traced_Walk | GI_Walk | 0-32 | 11 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | - |  | OK |
| 75 | GP_Traced_Walk | GP_Walk | 0-12 | 9 | 1.24 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | - |  | OK |
| 76 | GT_Traced | GT_Idle | 0-144 | 25 | 1.19 | 1.02 | 0 | - | 0.000 | 0.000 | [-0.00, -0.00] | 0.0 | - |  | OK |
| 77 | HB_TungSahur | HB_Idle | 1-25 | 10 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [0.00, 0.00] | 0.0 | - |  | OK |
| 78 | Hedgehog_Walk | HH_Walk | 0-16 | 11 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [0.00, 0.00] | 0.0 | - |  | OK |
| 79 | HM_Traced_Move | HM_Move | 0-16 | 9 | 1.00 | 1.00 | 0 | - | 0.018 | 0.011 | [-0.02, 0.01] | 0.0 | - |  | OK |
| 80 | HR_Traced_Walk | HR_Walk | 0-30 | 15 | 1.20 | 1.02 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | - | clean: planted, no tearing, loops | OK |
| 81 | KO_Traced | KO_Idle | 0-180 | 10 | 1.12 | 1.00 | 0 | - | 0.000 | 0.000 | [0.00, 0.00] | 0.0 | - |  | OK |
| 82 | KO_Traced_Walk | KO_Walk | 0-32 | 10 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | - |  | OK |
| 83 | Penguin_Walk | PN_Walk | 0-24 | 7 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, -0.00] | 0.0 | - |  | OK |
| 84 | PL_Model | PL_Idle | 0-150 | 26 | 1.00 | 1.00 | 0 | - | 0.140 | 0.000 | [-0.00, 0.00] | 0.0246 | - |  | OK |
| 85 | PR_Traced | PR_Idle | 0-160 | 8 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [0.00, 0.00] | 0.0 | - |  | OK |
| 86 | PR_Traced_Walk | PR_Walk | 0-24 | 8 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | - |  | OK |
| 87 | SL_Traced | SL_Idle | 0-160 | 7 | 1.25 | 1.02 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | - |  | OK |
| 88 | SL_Traced_Move | SL_Move | 0-32 | 7 | 1.09 | 1.04 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | - |  | OK |
| 89 | SN_Traced | SN_Idle | 0-120 | 6 | 1.08 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, -0.00] | 0.0 | - |  | OK |
| 90 | SN_Traced_Crawl | SN_Crawl | 0-40 | 6 | 1.08 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, -0.00] | 0.0 | - |  | OK |
| 91 | TU_Traced | TU_Idle | 0-192 | 11 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, -0.00] | 0.0 | - |  | OK |
| 92 | TU_Traced_Walk | TU_Walk | 0-36 | 11 | 1.00 | 1.00 | 0 | - | 0.000 | 0.000 | [-0.00, -0.00] | 0.0 | - |  | OK |
| 93 | ZB_Traced_Walk | ZB_Walk | 0-28 | 15 | 1.26 | 1.02 | 0 | - | 0.000 | 0.000 | [-0.00, 0.00] | 0.0 | - | clean: planted, no tearing, loops | OK |

sink/float = vs the mesh's own rest-pose lowest Z (spec); `low world` = lowest vertex vs the world floor z=0, which is what shows the hovering bug.

## Strips

- **Axolotl_Swim**: `strips/Axolotl_Swim_front.png`, `strips/Axolotl_Swim_side.png` - swims (float OK) but the little toe pieces drop off the legs (gap 0.27, all four feet)
- **BR_Traced_Walk**: `strips/BR_Traced_Walk_close.png`, `strips/BR_Traced_Walk_side.png` - hind shin+paw smear into a long flat plank trailing behind the leg (f6-26, hock stretch 4.8x); paws slide
- **BT_Traced**: `strips/BT_Traced_q.png` - hover: same wing-hinge gap (0.17); LOOP POP 0.58 - visible snap every loop
- **BT_Traced_Fly**: `strips/BT_Traced_Fly_front.png`, `strips/BT_Traced_Fly_side.png` - wings' inner edge pulls off the shoulders (gap 0.24 at f0); wing elbow band stretches 2.5x; body pitched ~25 deg
- **CT_Traced_Walk**: `strips/CT_Traced_Walk_side.png`
- **Camel_Walk**: `strips/Camel_Walk_side.png` - clean: feet planted on 0, knees fold only in the air, no tearing
- **GR_Traced**: `strips/GR_Traced_side.png` - chest-beat: forearms crumple into a wedge at the elbow (f78-108, stretch 10x); whole gorilla hovers 3.54 above the floor
- **GR_Traced_Walk**: `strips/GR_Traced_Walk_close.png`, `strips/GR_Traced_Walk_side.png` - hovers 3.54 above the floor all cycle; hind hocks tear/kink when folded, paws tilt
- **HR_Traced_Walk**: `strips/HR_Traced_Walk_side.png` - clean: planted, no tearing, loops
- **Hedgehog**: `strips/Hedgehog_q.png`, `strips/Hedgehog_side.png` - sniff/curl at f100: face block slides forward off the head, nose pokes out, feet+belly sink 0.115 into the floor; face plate offset already at f38
- **KT_Traced_Walk**: `strips/KT_Traced_Walk_q.png`, `strips/KT_Traced_Walk_side.png` - hovers 2.7 up; hind hock stretch 3.5x; a tail block separates from the body by 0.07 (f8)
- **LN_Traced_Walk**: `strips/LN_Traced_Walk_close.png`, `strips/LN_Traced_Walk_side.png` - hovers 3.1 up; front knee band stretches 4x, paws scissor and tilt
- **MM_Traced_Walk**: `strips/MM_Traced_Walk_side.png` - hovers 3.65 up; hind leg zig-zags at the hock (lower leg kinks back), front shin bends mid-block
- **OS_Traced**: `strips/OS_Traced_q.png`, `strips/OS_Traced_side.png` - peck at f18: neck root swings out of the chest leaving a hole, head 0.13 off the neck; hovers 2.29 up
- **SX_Traced_Walk**: `strips/SX_Traced_Walk_side.png` - hovers 2.7 up; hind legs crumple into a squashed Z at the hock every step
- **TR_Traced_Walk**: `strips/TR_Traced_Walk_front.png`, `strips/TR_Traced_Walk_q.png`, `strips/TR_Traced_Walk_side.png` - hovers 4.3 up; hind thigh blocks pull out of the hip (gap 0.17 at f4/f22), front knee tears 3.7x
- **UN_Traced**: `strips/UN_Traced_side.png` - rear/paw strike at f88: front knee tears 2.7x, hoof hangs off the leg; hovers 2.95 up
- **UN_Traced_Walk**: `strips/UN_Traced_Walk_side.png` - hovers 2.95 up; hind hock band stretches 3.9x, hoof flicks out backwards
- **WF_Traced_Walk**: `strips/WF_Traced_Walk_side.png` - hovers 1.98 up; hind lower leg folds into a kink, flat paws slide/tilt; hind legs weighted to BOTH bleg_L and bleg_L.001 (duplicate groups)
- **WH_Traced_Walk**: `strips/WH_Traced_Walk_front.png`, `strips/WH_Traced_Walk_q.png`
- **ZB_Traced_Walk**: `strips/ZB_Traced_Walk_side.png` - clean: planted, no tearing, loops

Clean references: Camel_Walk, HR_Traced_Walk, ZB_Traced_Walk (planted feet on z=0, knee fold only in swing, no tear).

## Files
- `audit.py` measurement (re-runnable), `audit.json` raw results, `make_report.py` this report, `strip.py` renderer, `worst_edges.py`->`worst_edges.txt` (worst edges with their bone weights), `inventory.py`.
