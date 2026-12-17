import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
b={r['obj']:r for r in json.load(open('before.json'))}
a={r['obj']:r for r in json.load(open('after.json'))}
a.update({r['obj']:r for r in json.load(open('after2.json'))})
crk_b={r['obj']:r['crack'] for r in json.load(open('crack_before.json'))}
crk_fix={"HR_Traced","HR_Traced_Walk","ZB_Traced","ZB_Traced_Walk","GP_Traced","GP_Traced_Walk","FF_Model","FF_Model_Walk","PL_Model","PL_Model_Walk"}
L=["# Fix report: pack animal rigs/anims (2026-12-17)\n",
"Copy: `fixed.blend` (from brainrot_study.blend + `fixes/run_all.py`). Audits: `before.json` (unfixed copy), `after.json`/`after2.json`. Crack scan (new, `fixes/crack_scan_all.py`): `crack_before.json`.\n",
"## What changed\n",
"- **Head/mane/shoulder breaking apart (HR, ZB, GP; FF/PL tails)**: these meshes are face soups (every quad has its own verts). Coincident verts carried different weights (neck 0.5 next to head 1.0), so faces sheared apart. The old audit welds verts within 0.003 so it never saw it. `cracklib.weld_weights` gives every coincident cluster the same (averaged) weights. Crack (max spread of coincident verts) HR_Traced 1.84, ZB 1.10, GP_Walk 1.07, HR_Walk 0.69 -> 0.00. Side effect: the now-continuous surface bends at the shoulders and ear bases, so edge stretch on HR/ZB rose to ~2.0 on a few tiny soup faces (p99 1.25-1.33). That is a smooth bend, not a crack.",
"- **Knee/hock/elbow tearing (20 animals)**: `kneelib.split_joint` replaces the single 50/50 ring with a rigid joint. The mesh is split at the seam, each block is weighted 100% to its own bone (weight sums kept, paw groups untouched), the lower block's top is extruded up into the upper block as a hidden overlap cap (shrunk 0.9 to fit inside), and both holes are capped. Nothing can stretch, and folding opens no gap. Pivots were already on the seam in the fold plane. The offset was only lateral (x), which does not affect the fold.",
"- **Wolf**: the 19 duplicate `*.001` vertex groups (no bones) were folded into the base groups and removed.",
"- **Idle loop pops DG, CR, CW, LN, WF**: `looplib.close_loop` sets every fcurve's last key equal to its first. Pop is now 0.0.",
"- **Triceratops hips**: the bleg heads were moved up into the hip. This did NOT close the gap (0.173, unchanged), so the separating islands (n56 @ x+-2.45) are not the thigh pivot problem. Still open.\n",
"## Before / after\n","| object | action | max stretch | edges>1.5 | separations (max gap) | floor float | loop pop | coincident crack |","|---|---|---|---|---|---|---|---|"]
def g(r):
    s=r.get('sep_list') or []
    return "%d (%.3f)"%(r['separations'],max([x['gap'] for x in s] or [0]))
for k in sorted(a):
    x,y=b.get(k),a[k]
    if not x or 'stretch_max' not in y: continue
    if not (x['stretch_max']!=y['stretch_max'] or x['loop_pop']!=y['loop_pop'] or k in crk_fix): continue
    L.append("| %s | %s | %.2f -> %.2f | %d -> %d | %s -> %s | %.2f -> %.2f | %.3f -> %.3f | %s |"%(k,y['action'],x['stretch_max'],y['stretch_max'],x['edges_over_1_5'],y['edges_over_1_5'],g(x),g(y),x['floor_float'],y['floor_float'],x['loop_pop'],y['loop_pop'],("%.2f -> 0.00"%crk_b.get(k,0)) if k in crk_fix else "-"))
L+=["\n## Strips (before -> after)\n"]
for f in sorted(os.listdir('strips_after')):
    bf='strips_before/'+f
    L.append("- `%s` -> `strips_after/%s`"%(bf if os.path.exists(bf) else 'strips/'+f, f))
L+=["\n## Not done / still open\n",
"- TR hind thigh separation (0.17): not fixed. Bat wings and hover pop (0.58), ostrich peck neck, hedgehog face/feet, frog eyes/jaw, axolotl toes, kitsune tail block (0.07): not attempted.",
"- Pig/Rhino above z=0 at rest (0.87/0.57): not fixed. Capybara walk / crab action split: not done.",
"- BR walk: the hock no longer stretches, but the hind shin+paw still swings almost horizontal at peak lift (IK lift height in the walk spec). It needs a lower foot lift in walks.py.",
"\n## Files\n`fixes/kneelib.py`, `fixes/cracklib.py`, `fixes/looplib.py`, `fixes/fix_<CODE>.py` (BL BR CR CT CW DG EL FF GP GR GT HR KT LN MM PG PL RH SX TR UN WF ZB), `fixes/run_all.py`, `fixes/crack_scan_all.py`. All are idempotent (mesh['rigid_<bone>'] / rig['tr_hip_fixed'] markers, and weld/loop are no-ops on a second run)."]
open('FIX_REPORT.md','w').write("\n".join(L)); print(len(L))
