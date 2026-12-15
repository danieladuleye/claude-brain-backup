# One walk per species, each with its own gait and signature. Run in the live brainrot_study.blend:
#   exec(open(r"...\walk_fix\walks.py").read()); run(["ZB", "HR", ...])
import bpy, math, importlib.util, sys

W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
_s = importlib.util.spec_from_file_location("gaitlib", W + r"\gaitlib.py")
gl = importlib.util.module_from_spec(_s); _s.loader.exec_module(gl); sys.modules["gaitlib"] = gl
S = math.sin; PI2 = 2 * math.pi

LS = {"bleg_L": 0.0, "fleg_L": 0.25, "bleg_R": 0.5, "fleg_R": 0.75}       # lateral-sequence walk (horses, cows, elephants, cats)
TROT = {"fleg_L": 0.0, "bleg_R": 0.0, "fleg_R": 0.5, "bleg_L": 0.5}       # diagonal pairs (dogs, foxes, crocodiles, small critters)
PACE = {"fleg_L": 0.0, "bleg_L": 0.0, "fleg_R": 0.5, "bleg_R": 0.5}       # same-side pairs (camels)
BIPED = {"leg_L": 0.0, "leg_R": 0.5}


def ears_swivel(amp, lag=0.35):
    def f_(g, f, t):
        g.rotate("ear_L", f, amp * S(PI2 * t), "yaw")
        g.rotate("ear_R", f, -amp * S(PI2 * (t - lag)), "yaw")
    return f_


def both(*fns):
    def f_(g, f, t):
        for x in fns:
            x(g, f, t)
    return f_


# ---- signatures
def trunk_swing(g, f, t):              # elephant / mammoth: trunk swings like a pendulum with a curl at the tip, ears flap
    gl.chain(g, f, t, ["trunk_1", "trunk_2", "trunk_3"], yaw=6, pitch=5, lag=0.1, grow=1.4)
    g.rotate("ear_L", f, 10 * S(PI2 * t), "yaw"); g.rotate("ear_R", f, -10 * S(PI2 * (t - 0.5)), "yaw")


def croc(g, f, t):                     # sprawled crocodile: whole spine snakes side to side, jaw breathes open now and then
    g.rotate("body", f, 7 * S(PI2 * t), "yaw")
    g.rotate("neck", f, -6 * S(PI2 * (t - 0.1)), "yaw")
    g.rotate("head", f, -3 * S(PI2 * (t - 0.18)), "yaw")
    gl.chain(g, f, t, ["tail_1", "tail_2", "tail_3"], yaw=10, lag=0.12, grow=1.3)
    g.rotate("jaw", f, -8 * max(0.0, S(PI2 * t)) ** 4, "pitch")


def kitsune(g, f, t):                  # five tails fan out and flow, each on its own beat
    for i, b in enumerate(["tail_UL", "tail_LL", "tail_C", "tail_LR", "tail_UR"]):
        g.rotate(b, f, 12 * S(PI2 * (t - 0.12 * i)), "yaw")
        g.rotate(b, f, 6 * S(2 * PI2 * (t - 0.1 * i)), "pitch")
    ears_swivel(10)(g, f, t)


def fennec(g, f, t):                   # big satellite ears twitch, light springy trot, bushy tail floats
    g.rotate("ear_L", f, 8 * S(2 * PI2 * t) + (14 if 0.6 < t < 0.7 else 0), "yaw")
    g.rotate("ear_R", f, -8 * S(2 * PI2 * (t - 0.2)), "yaw")
    g.rotate("jaw", f, -4 * max(0.0, S(2 * PI2 * t)), "pitch")


def lion(g, f, t):                     # prowl: head stays low and level while the shoulders roll, tail tip flicks
    g.rotate("head", f, 3 * S(PI2 * t), "yaw")
    g.rotate("tail", f, -6 * S(2 * PI2 * (t - 0.3)), "pitch")


def cow(g, f, t):                      # heavy, chewing jaw (head side-to-side), tail swish to one side
    g.rotate("head", f, 4 * S(2 * PI2 * t), "roll")
    g.rotate("tail", f, 10 * S(PI2 * t) + 6, "yaw")


def bull(g, f, t):                     # head carried low and swinging, a snort toss every cycle
    g.rotate("neck", f, -6, "pitch")
    g.rotate("head", f, -5 * max(0.0, S(PI2 * (t - 0.4))) ** 6, "pitch")
    g.rotate("head", f, 4 * S(PI2 * t), "yaw")


def unicorn(g, f, t):                  # proud prance: high head, extra knee lift handled by fold, mane-toss roll
    g.rotate("neck", f, 4, "pitch")
    g.rotate("head", f, 3 * S(PI2 * t), "roll")


def tri(g, f, t):                      # triceratops: frill head swings heavy side to side, thick tail counters
    g.rotate("head", f, 5 * S(PI2 * (t - 0.1)), "yaw")
    gl.chain(g, f, t, ["tail_1", "tail_2"], yaw=-6, lag=0.15)


def platypus(g, f, t):                 # sprawled waddle: body snakes, flat tail flaps up and down, bill dabbles
    g.rotate("body", f, 6 * S(PI2 * t), "yaw")
    g.rotate("head", f, -6 * S(PI2 * (t - 0.12)), "yaw")
    gl.chain(g, f, t, ["tail_1", "tail_2"], pitch=7, lag=0.15)
    g.rotate("jaw", f, -6 * max(0.0, S(2 * PI2 * t)) ** 3, "pitch")


def guinea(g, f, t):                   # scurry: whole body bounces and rolls, head bobs, ears flutter
    g.rotate("body", f, 3 * S(2 * PI2 * t), "pitch")
    g.rotate("head", f, -5 * S(2 * PI2 * (t - 0.1)), "pitch")
    g.rotate("ear_L", f, 15 * S(2 * PI2 * (t - 0.2)), "pitch"); g.rotate("ear_R", f, 15 * S(2 * PI2 * (t - 0.3)), "pitch")


def gorilla(g, f, t):                  # knuckle-walk: heavy shoulder roll and swagger, body tipped forward over the arms
    g.rotate("body", f, -4, "pitch")
    g.rotate("body", f, 5 * S(PI2 * t), "roll")


def sphinx(g, f, t):                   # cat: smooth, tail held high in an S that sways
    g.rotate("tail", f, -8, "pitch")
    g.rotate("head", f, 2 * S(PI2 * t), "yaw")


def ostrich(g, f, t):                  # big stride, neck pumps forward-back with each step, wings flutter for balance
    g.rotate("neck", f, 9 * S(2 * PI2 * (t - 0.05)), "pitch")
    g.rotate("head", f, -9 * S(2 * PI2 * (t - 0.05)), "pitch")            # head stays level while the neck pumps
    g.rotate("wing_L", f, 8 + 6 * S(2 * PI2 * t), "roll"); g.rotate("wing_R", f, -8 - 6 * S(2 * PI2 * t), "roll")
    g.rotate("tail", f, 8 * S(PI2 * t), "yaw")


def owl(g, f, t):                      # waddle: big side-to-side roll over each foot, head stays fixed in space
    g.rotate("body", f, 9 * S(PI2 * t), "roll")
    g.rotate("head", f, -8 * S(PI2 * (t - 0.04)), "roll")
    g.rotate("wing_L", f, 5 + 5 * max(0.0, S(PI2 * t)), "roll"); g.rotate("wing_R", f, -5 - 5 * max(0.0, -S(PI2 * t)), "roll")
    g.rotate("tuft_L", f, 6 * S(2 * PI2 * (t - 0.2)), "roll"); g.rotate("tuft_R", f, -6 * S(2 * PI2 * (t - 0.25)), "roll")


SPEC = {
    # code: (gait, N, kwargs, signature)
    "ZB": (LS, 28, dict(amp=17, fold=(55, 45), neck=(5, 0.06), head=(4, 0.12), tail=(14, 5, 0.2)), ears_swivel(14)),
    "HR": (LS, 30, dict(amp=18, fold=(58, 46), neck=(6, 0.06), head=(4, 0.12), tail=(10, 4, 0.22)), ears_swivel(12)),
    "UN": (LS, 26, dict(amp=19, fold=(70, 50), neck=(5, 0.05), head=(4, 0.1), tail=(12, 5, 0.2)), both(unicorn, ears_swivel(10))),
    "CW": (LS, 36, dict(amp=14, fold=(45, 38), roll=3, sway=3, neck=(4, 0.08), head=(3, 0.14), tail=(8, 3, 0.25)), both(cow, ears_swivel(14))),
    "BL": (LS, 32, dict(amp=15, fold=(48, 40), roll=3.5, sway=3, neck=(3, 0.08), head=(3, 0.12), tail=(10, 4, 0.25)), both(bull, ears_swivel(8))),
    "EL": (LS, 40, dict(amp=12, fold=(40, 35), roll=3.5, sway=2.5, pitch=1, neck=(2, 0.1), head=(3, 0.15), tail=(8, 3, 0.25), ears=0), trunk_swing),
    "MM": (LS, 40, dict(amp=12, fold=(40, 35), roll=3.5, sway=2.5, pitch=1, neck=(2, 0.1), head=(3, 0.15), tail=(8, 3, 0.25), ears=0), trunk_swing),
    "TR": (LS, 36, dict(amp=13, fold=(40, 34), roll=3, sway=3, neck=(2, 0.1), head=(2, 0.15), tail=(0, 0, 0.2)), tri),
    "LN": (LS, 32, dict(amp=16, fold=(55, 45), roll=3, sway=2, pitch=1, neck=(2, 0.08), head=(1, 0.1), tail=(10, 4, 0.25)), lion),
    "SX": (LS, 30, dict(amp=16, fold=(55, 45), roll=2, sway=2, neck=(2, 0.08), head=(2, 0.1), tail=(12, 4, 0.25)), sphinx),
    "WF": (TROT, 20, dict(amp=20, fold=(60, 50), stance=0.55, roll=1.5, sway=2, neck=(3, 0.06), head=(2, 0.1), tail=(10, 4, 0.2)), ears_swivel(8)),
    "KT": (TROT, 20, dict(amp=19, fold=(65, 52), stance=0.55, roll=1.5, sway=2, neck=(3, 0.06), head=(3, 0.1), tail=(0, 0, 0.2), ears=0), kitsune),
    "FF": (TROT, 16, dict(amp=22, fold=(65, 55), stance=0.52, roll=1.5, sway=2, neck=(4, 0.06), head=(3, 0.1), tail=(12, 6, 0.2), ears=0), fennec),
    "CR": (TROT, 30, dict(amp=22, fold=(40, 35), stance=0.6, roll=2, sway=0, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2)), croc),
    "PL": (TROT, 20, dict(amp=24, fold=(35, 30), stance=0.58, roll=3, sway=0, neck=(0, 0), head=(2, 0.1), tail=(0, 0, 0.2)), platypus),
    "GP": (TROT, 12, dict(amp=26, fold=(0, 0), stance=0.55, roll=2.5, sway=2, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0), guinea),
    "GR": (LS, 30, dict(amp=18, fold=(35, 45), roll=4, sway=4, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2)), gorilla),
    "OS": (BIPED, 24, dict(amp=26, fold=(0, 70), stance=0.55, roll=3, sway=3, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2)), ostrich),
    "OW": (BIPED, 20, dict(amp=16, fold=(0, 0), stance=0.6, roll=0, sway=4, neck=(0, 0), head=(0, 0), tail=(8, 4, 0.2), ears=0), owl),
}


def rig_for(code):
    return bpy.data.objects.get(code + "_Rig_Walk")


def run(codes=None):
    rep = {}
    for code in codes or SPEC:
        gait, N, kw, sig = SPEC[code]
        rig = rig_for(code)
        if not rig:
            rep[code] = "no rig"; continue
        a, err = gl.walk(rig, code + "_Walk", N, gait, extra=sig, **kw)
        rep[code] = round(err, 4)
    return rep


# ---------------------------------------------------------------- non-walkers
def add_root_height(rig, action, N, fn):
    """after ground-lock: lift the root by fn(t) (world studs) - air time for hops, hover for swimmers."""
    from mathutils import Vector
    pb = rig.pose.bones["root"]; Mi = (rig.matrix_world.to_3x3() @ pb.bone.matrix_local.to_3x3()).inverted()
    for fc in gl.fcurves_of(action):
        if fc.data_path == 'pose.bones["root"].location':
            d = Mi @ Vector((0, 0, 1))
            for kp in fc.keyframe_points:
                kp.co.y += d[fc.array_index] * fn(kp.co.x / N)
            fc.update()


def kangaroo(N=24):
    """hop: crouch (anticipation) -> push off, legs trail back -> airborne, body tips forward, tail lifts -> legs reach
    forward -> land and squash. contact 0-0.38, air 0.38-0.9."""
    rig = bpy.data.objects["KG_Rig_Walk"]; g = gl.Gait(rig, N)
    def air(t):
        return max(0.0, math.sin(math.pi * (t - 0.38) / 0.52)) if 0.38 < t < 0.9 else 0.0
    for f in range(N + 1):
        t = f / N; a = air(t)
        crouch = math.sin(math.pi * t / 0.38) if t < 0.38 else 0.0                    # load the spring
        push = max(0.0, math.sin(math.pi * (t - 0.3) / 0.25)) if 0.3 < t < 0.55 else 0.0
        reach = max(0.0, math.sin(math.pi * (t - 0.62) / 0.3)) if 0.62 < t < 0.92 else 0.0
        for l in ("leg_L", "leg_R"):
            g.rotate(l, f, -28 * push + 22 * reach + 10 * crouch, "pitch")
        g.rotate("body", f, -10 * crouch - 14 * a + 6 * reach, "pitch")              # tips forward in flight
        g.rotate("head", f, 8 * crouch + 10 * a - 4 * reach, "pitch")                # head stays level
        g.rotate("tail", f, 14 * a - 8 * crouch, "pitch")                            # tail lifts in flight (counterweight)
        g.rotate("tail", f, 6 * math.sin(PI2 * t), "yaw")
        for s, arm in ((1, "arm_L"), (-1, "arm_R")):
            g.rotate(arm, f, -18 * a + 10 * crouch, "pitch")                         # little arms tuck in the air
        g.rotate("ear_L", f, 20 * a, "pitch"); g.rotate("ear_R", f, 20 * a, "pitch")  # ears stream back
    act = g.write("KG_Walk")
    err = gl.ground_lock(rig, act, N)
    add_root_height(rig, act, N, lambda t: 1.6 * air(t))
    gl.install(rig, act); return err


def crab(N=16):
    """sideways scuttle on alternating tripods (L1 R2 L3 / R1 L2 R3), body bobs and rocks, claws pinch, eyes wobble."""
    rig = bpy.data.objects["CB_Rig_Walk.001"]; g = gl.Gait(rig, N)
    ph = {"leg1_L": 0, "leg2_R": 0, "leg3_L": 0, "leg1_R": 0.5, "leg2_L": 0.5, "leg3_R": 0.5}
    for f in range(N + 1):
        t = f / N
        for leg, p in ph.items():
            s = 1 if leg.endswith("_L") else -1
            u = (t - p) % 1
            if u < 0.5:                                                   # planted: sweep sideways
                sweep = 12 * (1 - 4 * u); lift = 0.0
            else:
                w = (u - 0.5) / 0.5; sweep = -12 * math.cos(math.pi * w); lift = math.sin(math.pi * w)
            g.rotate(leg, f, sweep + s * 22 * lift, "roll")
            g.rotate(leg, f, 6 * lift * (1 if "1" in leg else -1 if "3" in leg else 0), "yaw")
        g.rotate("body", f, 4 * math.sin(2 * PI2 * t), "roll")
        for s, c in ((1, "claw_L"), (-1, "claw_R")):
            g.rotate(c, f, 12 + 6 * math.sin(PI2 * t), "pitch")                    # claws held up
            g.rotate(c, f, s * 10 * max(0.0, math.sin(2 * PI2 * (t - (0 if s > 0 else 0.25)))) ** 3, "yaw")  # pinch
        g.rotate("eye_L", f, 8 * math.sin(2 * PI2 * (t - 0.1)), "roll")
        g.rotate("eye_R", f, 8 * math.sin(2 * PI2 * (t - 0.2)), "roll")
    act = g.write("CB_Walk"); err = gl.ground_lock(rig, act, N); gl.install(rig, act); return err


def whale(N=48):
    """a whale doesn't walk: it swims. body floats, the fluke beats up and down with a travelling lag, fins paddle."""
    rig = bpy.data.objects["WH_Rig_Walk"]; g = gl.Gait(rig, N)
    for f in range(N + 1):
        t = f / N; w = PI2 * t
        g.rotate("body", f, 3 * math.sin(w), "pitch")
        g.rotate("head", f, -2.5 * math.sin(w - 0.6), "pitch")
        g.rotate("tail_1", f, 12 * math.sin(w - 1.0), "pitch")
        g.rotate("fluke", f, 22 * math.sin(w - 2.0), "pitch")
        g.rotate("fin_L", f, 10 * math.sin(w - 0.8), "roll"); g.rotate("fin_R", f, -10 * math.sin(w - 0.8), "roll")
        g.rotate("fin_L", f, 8 * math.sin(w), "yaw"); g.rotate("fin_R", f, -8 * math.sin(w), "yaw")
        g.rotate("body", f, 1.5 * math.sin(w * 0.5 * 2), "roll")
    act = g.write("WH_Walk"); gl.ground_lock(rig, act, N)
    add_root_height(rig, act, N, lambda t: 0.8 + 0.25 * math.sin(PI2 * t - 1.6))   # floats clear, rises as the fluke pushes
    gl.install(rig, act); return 0.0
