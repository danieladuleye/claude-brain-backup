# tiger walk + idle. exec'd by install_tiger.py (needs W, rig = TG_Rig, rw = TG_Rig_Walk). sets WALK_ERR, IDLE_ERR.
# idles convention (world axes of the animal): +pitch = nose / bone tip UP-and-back for up-pointing bones (ears back),
# forward-swing for down-pointing legs; +yaw = turn LEFT; +roll = lean RIGHT.
import sys, types, math
wns = {}; exec(open(W + r"\walks.py").read(), wns)
_m = types.ModuleType("walks_mod"); _m.__dict__.update(wns); sys.modules["walks_mod"] = _m
ins = {}; exec(open(W + r"\idles.py").read(), ins)
gl = wns["gl"]; S = math.sin; PI2 = 2 * math.pi


# ---------------------------------------------------------------- walk: low heavy prowl
def tiger_walk(g, f, t):
    g.rotate("neck", f, -7, "pitch")                               # head carried low...
    g.rotate("head", f, 5, "pitch")                                # ...but eyes level, locked on prey
    g.rotate("head", f, 3 * S(PI2 * t), "yaw")
    g.rotate("tail_3", f, 12 + 6 * S(PI2 * (t - 0.45)), "pitch")   # tip curls up and flicks late (overlap)
    g.rotate("jaw", f, -3 * max(0.0, S(2 * PI2 * t)) ** 3, "pitch")


WALK_ERR = round(gl.walk(rw, "TG_Walk", 32, wns["LS"], amp=16, fold=(55, 45), roll=3.5, sway=2.5, pitch=1,
                         neck=(2, 0.08), head=(1, 0.1), tail=(14, 5, 0.25), ears=4, extra=tiger_walk)[1], 4)


def level_feet(rig_, mesh, a, N_, skip=(), iters=3):
    """per frame: tilt the body (about its own pivot, world pitch) until the lowest FRONT paw and the lowest HIND paw sit
    level, so both planted pairs touch the ground (fk legs at different swing angles leave one pair hovering otherwise).
    then the caller re-runs ground_lock. skip = airborne frames."""
    from mathutils import Quaternion, Euler
    scn = bpy.context.scene; rig_.animation_data.action = a
    gi = {g.index: g.name for g in mesh.vertex_groups}; paws = {}
    for v in mesh.data.vertices:
        for g in v.groups:
            if g.weight > 0.9 and gi[g.group].startswith("paw_"): paws.setdefault(gi[g.group][4:], []).append(v.index)
    rest = rig_.data.bones["body"].matrix_local.to_3x3().to_quaternion(); rinv = rest.inverted()
    fcs = sorted([fc for fc in gl.fcurves_of(a) if fc.data_path == 'pose.bones["body"].rotation_euler'], key=lambda fc: fc.array_index)
    worst = 0.0
    for it in range(iters):
        ang = {}
        for f in range(N_ + 1):
            if f in skip: continue
            scn.frame_set(f); ev = mesh.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = ev.to_mesh(); mw = mesh.matrix_world
            low = {}
            for k, ids in paws.items():
                pts = [mw @ me.vertices[i].co for i in ids]; low[k] = (min(q.z for q in pts), sum(q.y for q in pts) / len(pts))
            ev.to_mesh_clear()
            fr = min((v for k, v in low.items() if k.startswith("fleg")), key=lambda t: t[0])
            hd = min((v for k, v in low.items() if k.startswith("bleg")), key=lambda t: t[0])
            ang[f] = (hd[0] - fr[0]) / (fr[1] - hd[1])
            if it == iters - 1: worst = max(worst, abs(hd[0] - fr[0]))
        if it == iters - 1: break
        sm = {f: sum(ang.get(g, ang[f]) for g in (f - 1, f, f + 1)) / 3 for f in ang}
        for f, x in sm.items():
            ks = [next((kp for kp in fc.keyframe_points if abs(kp.co.x - f) < 0.01), None) for fc in fcs]
            if None in ks: continue
            e0 = Euler([kp.co.y for kp in ks], "XYZ")
            q2 = (rinv @ Quaternion((1, 0, 0), x) @ rest) @ e0.to_quaternion()
            for kp, v in zip(ks, q2.to_euler("XYZ", e0)): kp.co.y = v
        for fc in fcs: fc.update()
    return round(worst, 3)


WALK_LEVEL = level_feet(rw, mw, bpy.data.actions["TG_Walk"], 32)
WALK_ERR = round(gl.ground_lock(rw, bpy.data.actions["TG_Walk"], 32), 4); gl.install(rw, bpy.data.actions["TG_Walk"])

# ---------------------------------------------------------------- idle: stalk -> butt wiggle -> POUNCE -> roar -> paw lick
N = 260
STALK = {"neck": {"pitch": -16}, "head": {"pitch": 10}, "body": {"pitch": -3}, "ear_L": {"pitch": -10}, "ear_R": {"pitch": -10},
         "tail_1": {"pitch": -6}, "tail_2": {"pitch": -4}}
LOAD = dict(STALK, body={"pitch": -6}, fleg_L={"pitch": -8}, fleg_R={"pitch": -8}, bleg_L={"pitch": 10}, bleg_R={"pitch": 10})
AIR = {"body": {"pitch": 6}, "neck": {"pitch": -4}, "head": {"pitch": 4}, "fleg_L": {"pitch": 32}, "fleg_R": {"pitch": 32},
       "fshin_L": {"pitch": -20}, "fshin_R": {"pitch": -20}, "bleg_L": {"pitch": -30}, "bleg_R": {"pitch": -30},
       "tail_1": {"pitch": 10}, "tail_2": {"pitch": 8}, "ear_L": {"pitch": 25}, "ear_R": {"pitch": 25}, "jaw": {"pitch": -14}}
LAND = {"body": {"pitch": -5}, "neck": {"pitch": -8}, "head": {"pitch": 4}, "fleg_L": {"pitch": 6}, "fleg_R": {"pitch": 6},
        "bleg_L": {"pitch": -6}, "bleg_R": {"pitch": -6}}
WIND = {"neck": {"pitch": -6}, "head": {"pitch": -8}, "body": {"pitch": -2}}
ROAR = {"body": {"pitch": 5}, "neck": {"pitch": 14}, "head": {"pitch": 18}, "jaw": {"pitch": -32},
        "ear_L": {"pitch": 35}, "ear_R": {"pitch": 35}, "tail_1": {"pitch": 8}, "tail_2": {"yaw": 10}, "tail_3": {"yaw": 14}}
LICK_UP = {"fleg_R": {"pitch": 84}, "fshin_R": {"pitch": -104}, "neck": {"pitch": -24}, "head": {"pitch": -10, "yaw": -16},
           "body": {"pitch": -2}, "jaw": {"pitch": -6}}
KEYS = [
    (0, {}), (24, STALK), (66, STALK), (80, LOAD), (88, LOAD), (96, AIR), (104, AIR), (110, LAND), (118, {}),
    (130, WIND), (142, ROAR), (166, ROAR), (178, {}),
    (196, LICK_UP), (232, LICK_UP), (248, {}), (N, {})]


def extra(g, f, t):
    if 28 <= f <= 86:                                              # butt wiggle before the pounce, speeding up
        k = (f - 28) / 58.0; amp = 4 * math.sin(math.pi * min(1.0, k * 1.2)) if k < 0.95 else 0
        g.rotate("body", f, amp * S(PI2 * (f - 28) / (10 - 4 * k)), "yaw")
        g.rotate("tail_3", f, 10 * S(PI2 * (f - 28) / 7), "yaw")
    if 146 <= f <= 164:                                            # roar rumble: head shakes a little, jaw trembles
        g.rotate("head", f, 2.5 * S(PI2 * (f - 146) / 5), "roll")
        g.rotate("jaw", f, -3 * S(PI2 * (f - 146) / 4), "pitch")
    if 200 <= f <= 230:                                            # three licks: head bobs to the paw, jaw opens on each
        u = (f - 200) / 10.0; s = max(0.0, S(math.pi * (u % 1)))
        g.rotate("head", f, -6 * s, "pitch"); g.rotate("jaw", f, -8 * s, "pitch")
    g.rotate("tail_2", f, 6 * S(PI2 * f / 90), "yaw"); g.rotate("tail_3", f, 9 * S(PI2 * (f / 90 - 0.15)), "yaw")


def lift(t):
    a, b = 92 / N, 110 / N
    return 1.4 * math.sin(math.pi * (t - a) / (b - a)) if a < t < b else 0.0


IDLE_ERR = round(ins["idle"](rig, "TG_Idle", N, KEYS, breathe=1.3, period=65, lift=lift, extra=extra), 4)
_ai = bpy.data.actions["TG_Idle"]
IDLE_LEVEL = level_feet(rig, ob, _ai, N, skip=set(range(89, 114)))
IDLE_ERR = round(gl.ground_lock(rig, _ai, N), 4)
wns["add_root_height"](rig, _ai, N, lift); gl.install(rig, _ai)
