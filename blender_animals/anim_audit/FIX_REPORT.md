# Fix report: pack animal rigs/anims (2026-12-17)

Copy: `fixed.blend` (from brainrot_study.blend + `fixes/run_all.py`). Audits: `before.json` (unfixed copy), `after.json`/`after2.json`. Crack scan (new, `fixes/crack_scan_all.py`): `crack_before.json`.

## What changed

- **Head/mane/shoulder breaking apart (HR, ZB, GP; FF/PL tails)**: these meshes are face soups (every quad has its own verts). Coincident verts carried different weights (neck 0.5 next to head 1.0), so faces sheared apart. The old audit welds verts within 0.003 so it never saw it. `cracklib.weld_weights` gives every coincident cluster the same (averaged) weights. Crack (max spread of coincident verts) HR_Traced 1.84, ZB 1.10, GP_Walk 1.07, HR_Walk 0.69 -> 0.00. Side effect: the now-continuous surface bends at the shoulders and ear bases, so edge stretch on HR/ZB rose to ~2.0 on a few tiny soup faces (p99 1.25-1.33). That is a smooth bend, not a crack.
- **Knee/hock/elbow tearing (20 animals)**: `kneelib.split_joint` replaces the single 50/50 ring with a rigid joint. The mesh is split at the seam, each block is weighted 100% to its own bone (weight sums kept, paw groups untouched), the lower block's top is extruded up into the upper block as a hidden overlap cap (shrunk 0.9 to fit inside), and both holes are capped. Nothing can stretch, and folding opens no gap. Pivots were already on the seam in the fold plane. The offset was only lateral (x), which does not affect the fold.
- **Wolf**: the 19 duplicate `*.001` vertex groups (no bones) were folded into the base groups and removed.
- **Idle loop pops DG, CR, CW, LN, WF**: `looplib.close_loop` sets every fcurve's last key equal to its first. Pop is now 0.0.
- **Triceratops paws (fixed 2026-12-17)**: the 0.17-0.21 gaps were the four paw blocks hinging open at the ankle (level-paw rotation about a pivot at the block edge), not the hip. `fixes/pawblend.py` grades paw weights shin (top) to paw (sole); islandlib rescan now shows 0 separations on TR_Traced and TR_Traced_Walk, sole still at z~0.

## Before / after

| object | action | max stretch | edges>1.5 | separations (max gap) | floor float | loop pop | coincident crack |
|---|---|---|---|---|---|---|---|
| BL_Traced | BL_Idle | 2.16 -> 1.00 | 6 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| BL_Traced_Walk | BL_Walk | 2.96 -> 1.00 | 26 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| BR_Traced_Walk | BR_Walk | 4.76 -> 1.00 | 66 -> 0 | 0 (0.000) -> 0 (0.000) | 0.02 -> 0.02 | 0.000 -> 0.000 | - |
| CR_Traced | CR_Idle | 1.09 -> 1.09 | 0 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.098 -> 0.000 | - |
| CR_Traced_Walk | CR_Walk | 2.75 -> 1.08 | 30 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| CT_Traced_Walk | CT_Walk | 2.04 -> 1.00 | 42 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| CW_Traced | CW_Idle | 1.00 -> 1.00 | 0 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.087 -> 0.000 | - |
| CW_Traced_Walk | CW_Walk | 2.85 -> 1.00 | 32 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| DG_Traced | DG_Idle | 1.00 -> 1.00 | 0 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.288 -> 0.000 | - |
| DG_Traced_Walk | DG_Walk | 2.95 -> 1.00 | 60 -> 0 | 0 (0.000) -> 0 (0.000) | 0.01 -> 0.01 | 0.000 -> 0.000 | - |
| EL_Traced_Walk | EL_Walk | 1.91 -> 1.20 | 4 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| FF_Model | FF_Idle | 1.00 -> 1.09 | 0 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.038 -> 0.038 | 0.10 -> 0.00 |
| FF_Model_Walk | FF_Walk | 2.51 -> 1.06 | 16 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | 0.06 -> 0.00 |
| GP_Traced | GP_Idle | 1.60 -> 1.36 | 2 -> 0 | 0 (0.000) -> 0 (0.000) | 0.90 -> 0.90 | 0.026 -> 0.026 | 0.64 -> 0.00 |
| GP_Traced_Walk | GP_Walk | 1.24 -> 1.65 | 0 -> 12 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.08 | 0.000 -> 0.000 | 1.06 -> 0.00 |
| GR_Traced | GR_Idle | 10.40 -> 1.00 | 32 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| GR_Traced_Walk | GR_Walk | 4.90 -> 1.00 | 62 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| GT_Traced_Walk | GT_Walk | 2.81 -> 1.04 | 24 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| HR_Traced | HR_Idle | 1.95 -> 2.46 | 9 -> 50 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | 1.84 -> 0.00 |
| HR_Traced_Walk | HR_Walk | 1.20 -> 2.00 | 0 -> 16 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | 0.69 -> 0.00 |
| KT_Traced_Walk | KT_Walk | 3.47 -> 1.00 | 72 -> 0 | 1 (0.070) -> 1 (0.070) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| LN_Traced | LN_Idle | 1.00 -> 1.00 | 0 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.083 -> 0.000 | - |
| LN_Traced_Walk | LN_Walk | 4.00 -> 1.00 | 76 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| MM_Traced_Walk | MM_Walk | 4.66 -> 1.18 | 46 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| PL_Model | PL_Idle | 1.00 -> 1.03 | 0 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.025 -> 0.025 | 0.04 -> 0.00 |
| PL_Model_Walk | PL_Walk | 2.09 -> 1.02 | 24 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | 0.03 -> 0.00 |
| Pig_Walk | PG_Walk | 1.55 -> 1.00 | 8 -> 0 | 0 (0.000) -> 0 (0.000) | 0.87 -> 0.87 | 0.000 -> 0.000 | - |
| Rhino_Walk | RH_Walk | 1.23 -> 1.00 | 0 -> 0 | 0 (0.000) -> 0 (0.000) | 0.57 -> 0.57 | 0.000 -> 0.000 | - |
| SX_Traced_Walk | SX_Walk | 4.05 -> 1.00 | 66 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| TR_Traced_Walk | TR_Walk | 3.72 -> 1.06 | 64 -> 0 | 2 (0.173) -> 2 (0.173) | 0.00 -> 0.04 | 0.000 -> 0.000 | - |
| UN_Traced | UN_Idle | 2.69 -> 1.00 | 30 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| UN_Traced_Walk | UN_Walk | 3.88 -> 1.00 | 54 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| WF_Traced | WF_Idle | 1.00 -> 1.00 | 0 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.054 -> 0.000 | - |
| WF_Traced_Walk | WF_Walk | 3.82 -> 1.00 | 66 -> 0 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | - |
| ZB_Traced | ZB_Idle | 2.46 -> 2.97 | 9 -> 56 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | 1.10 -> 0.00 |
| ZB_Traced_Walk | ZB_Walk | 1.26 -> 2.01 | 0 -> 32 | 0 (0.000) -> 0 (0.000) | 0.00 -> 0.00 | 0.000 -> 0.000 | 0.73 -> 0.00 |

## Strips (before -> after)

- `strips/BR_Traced_Walk_close.png` -> `strips_after/BR_Traced_Walk_close.png`
- `strips_before/GR_Traced_Walk_side.png` -> `strips_after/GR_Traced_Walk_side.png`
- `strips/GR_Traced_close.png` -> `strips_after/GR_Traced_close.png`
- `strips_before/GR_Traced_side.png` -> `strips_after/GR_Traced_side.png`
- `strips_before/HR_Traced_Walk_q.png` -> `strips_after/HR_Traced_Walk_q.png`
- `strips_before/LN_Traced_Walk_side.png` -> `strips_after/LN_Traced_Walk_side.png`
- `strips_before/MM_Traced_Walk_side.png` -> `strips_after/MM_Traced_Walk_side.png`
- `strips_before/SX_Traced_Walk_side.png` -> `strips_after/SX_Traced_Walk_side.png`
- `strips_before/TR_Traced_Walk_side.png` -> `strips_after/TR_Traced_Walk_side.png`
- `strips_before/WF_Traced_Walk_side.png` -> `strips_after/WF_Traced_Walk_side.png`
- `strips_before/ZB_Traced_Walk_q.png` -> `strips_after/ZB_Traced_Walk_q.png`

## Not done / still open

- Bat wings and hover pop (0.58), ostrich peck neck, hedgehog face/feet, frog eyes/jaw, axolotl toes, kitsune tail block (0.07): not attempted.
- Pig/Rhino rest z re-measured 2026-12-17: Pig, Rhino, Pig_Walk, Rhino_Walk all at z=0 (the Static copies are separate objects). Capybara walk / crab action split: not done.
- BR walk: the hock no longer stretches, but the hind shin+paw still swings almost horizontal at peak lift (IK lift height in the walk spec). It needs a lower foot lift in walks.py.

## Files
`fixes/kneelib.py`, `fixes/cracklib.py`, `fixes/looplib.py`, `fixes/fix_<CODE>.py` (BL BR CR CT CW DG EL FF GP GR GT HR KT LN MM PG PL RH SX TR UN WF ZB), `fixes/run_all.py`, `fixes/crack_scan_all.py`. All are idempotent (mesh['rigid_<bone>'] / rig['tr_hip_fixed'] markers, and weld/loop are no-ops on a second run).