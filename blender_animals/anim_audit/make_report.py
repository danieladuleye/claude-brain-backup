# make_report.py - turn audit.json into REPORT.md (ranked).  py -I make_report.py
import json, os
D = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(os.path.join(D, "audit.json")))
FLY = ("BT_", "GF_", "WH_", "Axolotl")            # hover / swim: floating allowed
HOP = ("BN_Traced_Hop", "FR_Traced_Hop", "KG_Traced_Walk", "GP_Traced", "Penguin")  # air time allowed, but min must touch 0

# what the strips show (filled in by eye from strips/*.png)
SEEN = {
 "GR_Traced": "chest-beat: forearms crumple into a wedge at the elbow (f78-108, stretch 10x); whole gorilla hovers 3.54 above the floor",
 "GR_Traced_Walk": "hovers 3.54 above the floor all cycle; hind hocks tear/kink when folded, paws tilt",
 "BR_Traced_Walk": "hind shin+paw smear into a long flat plank trailing behind the leg (f6-26, hock stretch 4.8x); paws slide",
 "MM_Traced_Walk": "hovers 3.65 up; hind leg zig-zags at the hock (lower leg kinks back), front shin bends mid-block",
 "SX_Traced_Walk": "hovers 2.7 up; hind legs crumple into a squashed Z at the hock every step",
 "LN_Traced_Walk": "hovers 3.1 up; front knee band stretches 4x, paws scissor and tilt",
 "UN_Traced_Walk": "hovers 2.95 up; hind hock band stretches 3.9x, hoof flicks out backwards",
 "WF_Traced_Walk": "hovers 1.98 up; hind lower leg folds into a kink, flat paws slide/tilt; hind legs weighted to BOTH bleg_L and bleg_L.001 (duplicate groups)",
 "TR_Traced_Walk": "hovers 4.3 up; hind thigh blocks pull out of the hip (gap 0.17 at f4/f22), front knee tears 3.7x",
 "KT_Traced_Walk": "hovers 2.7 up; hind hock stretch 3.5x; a tail block separates from the body by 0.07 (f8)",
 "BT_Traced_Fly": "wings' inner edge pulls off the shoulders (gap 0.24 at f0); wing elbow band stretches 2.5x; body pitched ~25 deg",
 "BT_Traced": "hover: same wing-hinge gap (0.17); LOOP POP 0.58 - visible snap every loop",
 "Axolotl_Swim": "swims (float OK) but the little toe pieces drop off the legs (gap 0.27, all four feet)",
 "Axolotl": "idle floats 0.44-0.61 (OK only if it is meant to swim); toe pieces drift 0.08 off the legs",
 "Hedgehog": "sniff/curl at f100: face block slides forward off the head, nose pokes out, feet+belly sink 0.115 into the floor; face plate offset already at f38",
 "OS_Traced": "peck at f18: neck root swings out of the chest leaving a hole, head 0.13 off the neck; hovers 2.29 up",
 "UN_Traced": "rear/paw strike at f88: front knee tears 2.7x, hoof hangs off the leg; hovers 2.95 up",
 "Camel_Walk": "clean: feet planted on 0, knees fold only in the air, no tearing",
 "HR_Traced_Walk": "clean: planted, no tearing, loops",
 "ZB_Traced_Walk": "clean: planted, no tearing, loops",
}
STRIPS = {}
for f in sorted(os.listdir(os.path.join(D, "strips"))):
    k = f.rsplit("_", 1)[0]
    STRIPS.setdefault(k, []).append("strips/" + f)


def assess(r):
    if r.get("action") is None:
        return 99, "no animation", "anim broken", r.get("problem", "")
    o = r["obj"]; probs = []; sc = 0; model = anim = False
    fly = o.startswith(FLY); hop = o.startswith(HOP)
    if r["edges_over_1_5"]:
        sc += 2 + min(r["stretch_max"], 8) + 5 * (r["stretch_p99"] - 1); probs.append("tears %.1fx, p99 %.2f (%d edges)" % (r["stretch_max"], r["stretch_p99"], r["edges_over_1_5"]))
        model = anim = True
    if r["separations"]:
        g = max(s["gap"] for s in r["sep_list"]); sc += 3 + 20 * g
        probs.append("%d part(s) separate, max gap %.2f" % (r["separations"], g)); model = True
    lo, hi = r["low_world_min"], r["low_world_max"]
    if not fly and lo > 0.05:
        sc += 3 + min(lo, 5); probs.append("floats %.2f above floor the whole cycle" % lo); anim = True
    elif not fly and not hop and hi > 0.05:
        sc += 1 + hi; probs.append("lifts %.2f off floor" % hi); anim = True
    if lo < -0.03:
        sc += 2 + 10 * -lo; probs.append("sinks %.2f into floor" % -lo); anim = True
    if r["loop_pop"] and r["loop_pop"] > 0.05:
        sc += 1 + 5 * r["loop_pop"]; probs.append("loop pop %.2f" % r["loop_pop"]); anim = True
    if fly and lo > 0.05:
        probs.append("(floats %.2f - flier/swimmer, allowed)" % lo)
    verdict = "OK" if not (model or anim) else ("both" if model and anim else ("model broken" if model else "anim broken"))
    return sc, "; ".join(probs) or "-", verdict, SEEN.get(o, "")


R = [(assess(r), r) for r in rows]
R.sort(key=lambda x: -x[0][0])
L = []
L.append("# Animal animation audit (study_copy.blend, 2026-12-17)\n")
L.append("Measured with `audit.py` on the copy (live file untouched). %d deformed meshes, R6 refs / *_old / AG_old skipped.\n" % len(rows))
L.append("Re-run after fixes: `blender -b <file> --python audit.py -- audit.json` then `py -I make_report.py`. "
         "Strips: `blender -b <file> --python strip.py -- <abs outdir> 256 side OBJ@f,f,...` (floor drawn at z=0).\n")
L.append("## The big findings\n")
L.append("1. **16 animals (32 objects) hover above the floor in BOTH idle and walk**, 15 of them by exactly their rig origin height (gorilla 3.54, triceratops 4.31, elephant 3.52, mammoth 3.65, lion 3.10 ...). "
         "Cause: `gaitlib.ground_lock` uses `rig.get('ground', rig.matrix_world.translation.z)`; these rigs have no `ground` property and their origin sits at mid-body, "
         "so the lowest vertex was locked to the rig origin instead of z=0. Fix = set `rig['ground']=0` and re-run the lock (anim only, cheap). "
         "Affected: BL, CR, CW, EL, GR, KG, KT, LN, MM, OS, OW, SX, TR, UN, WF + crab (0.68) ; Pig (0.87) and Rhino (0.57) sit above z=0 even in rest pose - check their row floor.\n")
L.append("2. **Knee/hock tearing in almost every traced quadruped walk**: worst edges are always the single 50/50 `leg`/`shin` blend ring (see worst_edges.txt). "
         "The fold angle stretches that one-ring band 2-5x (gorilla elbow 10x in the chest-beat). Needs a proper joint (pivot at the ring centre, 2-3 ring band or a rigid split with an overlap cap) AND smaller folds.\n")
L.append("3. **Parts coming loose**: hedgehog face/nose and feet (idle), ostrich neck out of the chest (idle peck), triceratops hind thighs out of the hip, bat wings off the shoulders, axolotl toes, whale flippers, frog eyes/feet, owl/hamster/penguin small parts.\n")
L.append("4. **Nothing plays at all**: `CB_Traced_Walk` (capybara) and `RP_Model_Walk` (red panda) have an NLA strip with NO action (capybara's CB_Idle/CB_Walk names were taken by the crab, which reuses the CB code; RP_Walk action does not exist). "
         "Everything else plays from NLA strips 0..~480 (no active action), so it only moves during timeline playback inside 0-479.\n")
L.append("5. Loop pops (pose at last frame != first frame): BT_Hover 0.58, DG_Idle 0.29, CR_Idle 0.10, CW_Idle 0.09, LN_Idle 0.08, SH_Idle 0.06, WF_Idle 0.05.\n")
L.append("## Ranked table (worst first)\n")
L.append("| # | object | action | frames | bones | max stretch | p99 | edges>1.5 | separations (max gap @frame) | sink | float | low world [min,max] | loop pop | measured problems | visible problem (strips) | verdict |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for i, ((sc, probs, verdict, seen), r) in enumerate(R, 1):
    if r.get("action") is None:
        L.append("| %d | %s | (none) | - | - | - | - | - | - | - | - | - | - | %s | nothing animates | anim broken |" % (i, r["obj"], probs))
        continue
    sep = "-"
    if r["sep_list"]:
        s = max(r["sep_list"], key=lambda s: s["gap"]); sep = "%d (%.2f @%d)" % (r["separations"], s["gap"], s["frame"])
    L.append("| %d | %s | %s | %d-%d | %d | %.2f | %.2f | %d | %s | %.3f | %.3f | [%.2f, %.2f] | %s | %s | %s | %s |" % (
        i, r["obj"], r["action"], r["frames"][0], r["frames"][1], r["bones"], r["stretch_max"], r["stretch_p99"], r["edges_over_1_5"], sep,
        r["sink"], r["float_"], r["low_world_min"], r["low_world_max"], r["loop_pop"], probs, seen or "", verdict))
L.append("\nsink/float = vs the mesh's own rest-pose lowest Z (spec); `low world` = lowest vertex vs the world floor z=0, which is what shows the hovering bug.\n")
L.append("## Strips\n")
for k in sorted(STRIPS):
    L.append("- **%s**: %s%s" % (k, ", ".join("`%s`" % p for p in STRIPS[k]), (" - " + SEEN[k]) if k in SEEN else ""))
L.append("\nClean references: Camel_Walk, HR_Traced_Walk, ZB_Traced_Walk (planted feet on z=0, knee fold only in swing, no tear).\n")
L.append("## Files\n- `audit.py` measurement (re-runnable), `audit.json` raw results, `make_report.py` this report, `strip.py` renderer, `worst_edges.py`->`worst_edges.txt` (worst edges with their bone weights), `inventory.py`.\n")
open(os.path.join(D, "REPORT.md"), "w", encoding="utf-8").write("\n".join(L))
for i, ((sc, probs, verdict, seen), r) in enumerate(R[:40], 1):
    print(i, r["obj"], round(sc, 1), verdict, "|", probs)
