# Acted idles: key poses with holds + eased transitions (not sine soup), over a breathing layer, ground-locked.
# Conventions (world axes of the animal, any bone): +pitch = front/nose UP, +yaw = turn to the animal's LEFT, +roll = lean RIGHT.
import bpy, math, importlib.util, sys

W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
_s = importlib.util.spec_from_file_location("gaitlib", W + r"\gaitlib.py")
gl = importlib.util.module_from_spec(_s); _s.loader.exec_module(gl); sys.modules["gaitlib"] = gl
PI2 = 2 * math.pi


def ease(x):
    return x * x * (3 - 2 * x)


def sample(keys, f, bone, axis):
    """keys = [(frame, {bone: {axis: deg}}), ...] sorted, first frame 0, last frame N (same pose = seamless loop)."""
    for (f0, p0), (f1, p1) in zip(keys, keys[1:]):
        if f0 <= f <= f1:
            a = p0.get(bone, {}).get(axis, 0.0); b = p1.get(bone, {}).get(axis, 0.0)
            return a + (b - a) * ease((f - f0) / max(f1 - f0, 1))
    return 0.0


def idle(rig, name, N, keys, breathe=1.2, period=60, lift=None, extra=None):
    g = gl.Gait(rig, N); gl.mute_ik(rig)
    bones = {b for _, p in keys for b in p}
    for f in range(N + 1):
        t = f / N
        for b in bones:
            for ax in ("pitch", "yaw", "roll"):
                v = sample(keys, f, b, ax)
                if v: g.rotate(b, f, v, ax)
        br = math.sin(PI2 * f / period)                       # breathing: chest rises, head floats a touch behind it
        g.rotate("body", f, breathe * br, "pitch")
        g.rotate("neck", f, -breathe * 0.6 * math.sin(PI2 * f / period - 0.6), "pitch")
        g.rotate("head", f, -breathe * 0.4 * math.sin(PI2 * f / period - 1.0), "pitch")
        if extra: extra(g, f, t)
    a = g.write(name); err = gl.ground_lock(rig, a, N)
    if lift:
        sys.modules["walks_mod"].add_root_height(rig, a, N, lift)
    gl.install(rig, a)
    return err


def flicks(frames, bone, axis, deg, dur=6):
    """quick ear/tail flicks: snap out, settle back."""
    def f_(g, f, t):
        for k in frames:
            if k <= f <= k + dur:
                g.rotate(bone, f, deg * math.sin(math.pi * (f - k) / dur), axis)
    return f_


def both(*fns):
    def f_(g, f, t):
        for x in fns: x(g, f, t)
    return f_


def chew(bone, period=10, deg=3, start=0, end=10**9):
    def f_(g, f, t):
        if start <= f <= end: g.rotate(bone, f, deg * math.sin(PI2 * f / period), "roll")
    return f_


# ---------------------------------------------------------------- the beat sheets
H = {}

# zebra: looks around, drops to graze (chewing), ear flicks, rests a hind hoof, tail swish at a fly
H["ZB"] = (180, [
    (0, {}), (20, {"head": {"yaw": 18}, "neck": {"yaw": 6}}), (45, {"head": {"yaw": 18}, "neck": {"yaw": 6}}),
    (65, {"neck": {"pitch": -28}, "head": {"pitch": -34}}), (130, {"neck": {"pitch": -28}, "head": {"pitch": -34}, "bleg_R": {"pitch": 6}, "bshin_R": {"pitch": -14}}),
    (155, {"neck": {"pitch": 4}, "head": {"yaw": -10}}), (180, {})],
    both(chew("head", 9, 4, 70, 128), flicks([30, 100, 150], "ear_L", "yaw", 25), flicks([60, 140], "ear_R", "yaw", -25), flicks([110], "tail", "yaw", 30, 10)))
H["HR"] = (180, [
    (0, {}), (25, {"neck": {"pitch": -28}, "head": {"pitch": -34}}), (95, {"neck": {"pitch": -28}, "head": {"pitch": -34}}),
    (110, {"neck": {"pitch": 10}, "head": {"pitch": 8, "yaw": 15}}), (135, {"neck": {"pitch": 10}, "head": {"pitch": 8, "yaw": 15}}),   # head up: heard something
    (160, {"bleg_L": {"pitch": 6}, "bshin_L": {"pitch": -14}}), (180, {})],
    both(chew("head", 9, 4, 30, 92), flicks([108], "ear_L", "yaw", 30, 8), flicks([108], "ear_R", "yaw", -30, 8), flicks([60, 150], "tail", "yaw", 25, 10)))
# unicorn: proud mane toss, a little rear-up and front-hoof paw
H["UN"] = (180, [
    (0, {}), (30, {"neck": {"pitch": 10}, "head": {"roll": 12}}), (40, {"neck": {"pitch": 10}, "head": {"roll": -12}}), (50, {"neck": {"pitch": 8}}),
    (80, {"body": {"pitch": 14}, "neck": {"pitch": 6}, "fleg_L": {"pitch": 35}, "fshin_L": {"pitch": -60}, "fleg_R": {"pitch": 25}, "fshin_R": {"pitch": -50}}),
    (96, {"body": {"pitch": 14}, "neck": {"pitch": 6}, "fleg_L": {"pitch": 35}, "fshin_L": {"pitch": -60}, "fleg_R": {"pitch": 25}, "fshin_R": {"pitch": -50}}),
    (115, {}), (130, {"fleg_R": {"pitch": 18}, "fshin_R": {"pitch": -35}}), (140, {"fleg_R": {"pitch": -5}}), (150, {"fleg_R": {"pitch": 18}, "fshin_R": {"pitch": -35}}), (165, {}), (180, {})],
    flicks([60, 120], "tail", "yaw", 30, 12))
# cow: chewing cud all the time, slow head turn, swats a fly with the tail and an ear
H["CW"] = (180, [(0, {}), (50, {"head": {"yaw": 22}, "neck": {"yaw": 8}}), (110, {"head": {"yaw": 22}, "neck": {"yaw": 8}}), (140, {"neck": {"pitch": -10}}), (180, {})],
    both(chew("head", 14, 4), flicks([70, 78], "tail", "yaw", 35, 7), flicks([75], "ear_L", "pitch", 25, 6)))
# bull: paws the ground twice, snort with head toss, then a low glare
H["BL"] = (180, [
    (0, {}), (20, {"neck": {"pitch": -10}, "fleg_R": {"pitch": 20}, "fshin_R": {"pitch": -30}}), (30, {"neck": {"pitch": -10}, "fleg_R": {"pitch": -14}}),
    (40, {"neck": {"pitch": -10}, "fleg_R": {"pitch": 20}, "fshin_R": {"pitch": -30}}), (50, {"neck": {"pitch": -10}, "fleg_R": {"pitch": -14}}), (62, {"neck": {"pitch": -10}}),
    (72, {"neck": {"pitch": -4}, "head": {"pitch": 14}}), (80, {"neck": {"pitch": -14}, "head": {"pitch": -8}}),          # snort toss
    (120, {"neck": {"pitch": -16}, "head": {"pitch": -6, "yaw": 8}}), (150, {"neck": {"pitch": -16}, "head": {"pitch": -6, "yaw": -8}}), (180, {})],
    flicks([90, 140], "tail", "yaw", 30, 10))
# elephant / mammoth: trunk curls up to the mouth (snack), big ear flaps, slow sway
TR_UP = {"trunk_1": {"pitch": 25}, "trunk_2": {"pitch": 35}, "trunk_3": {"pitch": 45}}
H["EL"] = (240, [
    (0, {}), (40, {"body": {"roll": 3}}), (80, {"body": {"roll": -3}}), (110, TR_UP), (135, TR_UP), (160, {"trunk_1": {"yaw": 12}, "trunk_2": {"yaw": 15}}),
    (200, {"trunk_1": {"yaw": -10}, "trunk_2": {"yaw": -12}}), (240, {})],
    both(flicks([20, 32, 170, 182], "ear_L", "yaw", 30, 12), flicks([26, 38, 176, 188], "ear_R", "yaw", -30, 12), flicks([60, 200], "tail", "yaw", 25, 10)))
H["MM"] = (240, H["EL"][1], H["EL"][2])
# triceratops: grazes low, then a heavy frill head-shake and a tail thump
H["TR"] = (180, [
    (0, {}), (30, {"neck": {"pitch": -18}, "head": {"pitch": -12}}), (80, {"neck": {"pitch": -18}, "head": {"pitch": -12}}), (95, {"neck": {"pitch": 4}}),
    (102, {"neck": {"pitch": 4}, "head": {"roll": 14}}), (110, {"neck": {"pitch": 4}, "head": {"roll": -14}}), (118, {"neck": {"pitch": 4}, "head": {"roll": 10}}), (128, {"neck": {"pitch": 4}}),
    (150, {"tail_1": {"yaw": 14}, "tail_2": {"yaw": 18}}), (180, {})],
    chew("head", 10, 3, 35, 78))
# lion: big yawn-roar (head back, body rises), look around, lazy tail flick
H["LN"] = (210, [
    (0, {}), (30, {"head": {"yaw": -20}}), (60, {"head": {"yaw": -20}}), (75, {}),
    (95, {"body": {"pitch": 5}, "neck": {"pitch": 12}, "head": {"pitch": 22}}), (125, {"body": {"pitch": 5}, "neck": {"pitch": 12}, "head": {"pitch": 22}}),
    (140, {"neck": {"pitch": -4}, "head": {"roll": 6}}), (175, {"head": {"yaw": 15}}), (210, {})],
    both(flicks([40, 160], "tail", "pitch", 18, 14), flicks([150], "ear_R", "yaw", -20, 6)))
# sphinx (cat): sits proud, slow blink-nod, head tilt, tail curls left-right
H["SX"] = (180, [(0, {}), (30, {"head": {"pitch": -8}}), (40, {}), (70, {"head": {"roll": 14}}), (100, {"head": {"roll": 14}}), (120, {}), (150, {"head": {"yaw": 18}}), (180, {})],
    lambda g, f, t: g.rotate("tail", f, 14 * math.sin(PI2 * t), "yaw"))
# wolf: sniffs the ground, then lifts the head and howls
H["WF"] = (210, [
    (0, {}), (25, {"neck": {"pitch": -25}, "head": {"pitch": -15}}), (70, {"neck": {"pitch": -25}, "head": {"pitch": -15, "yaw": 10}}), (90, {}),
    (110, {"body": {"pitch": 6}, "neck": {"pitch": 30}, "head": {"pitch": 30}}), (160, {"body": {"pitch": 6}, "neck": {"pitch": 32}, "head": {"pitch": 34}}), (185, {}), (210, {})],
    both(lambda g, f, t: g.rotate("head", f, 2 * math.sin(PI2 * f / 6) if 30 <= f <= 68 else 0, "pitch"),        # sniff-sniff
         flicks([112], "ear_L", "pitch", -20, 40), flicks([112], "ear_R", "pitch", -20, 40), flicks([60, 190], "tail", "yaw", 22, 12)))
# kitsune: the five tails fan out in a display, then settle; ears perk
FAN = {"tail_UL": {"yaw": 22, "pitch": 15}, "tail_LL": {"yaw": 14, "pitch": -5}, "tail_LR": {"yaw": -14, "pitch": -5}, "tail_UR": {"yaw": -22, "pitch": 15}, "tail_C": {"pitch": 22}}
H["KT"] = (180, [(0, {}), (35, {"head": {"roll": 10}}), (60, FAN), (100, dict(FAN, head={"pitch": 8})), (130, {}), (180, {})],
    both(lambda g, f, t: [g.rotate(b, f, 4 * math.sin(PI2 * (2 * t - 0.15 * i)), "yaw") for i, b in enumerate(["tail_UL", "tail_LL", "tail_C", "tail_LR", "tail_UR"])],
         flicks([20, 140], "ear_L", "yaw", 18), flicks([28, 146], "ear_R", "yaw", -18)))
# fennec (v4 design): LISTENS. each satellite ear swivels on its own toward a sound, the head follows the second one with a
# curious tilt, then it sniffs the ground in quick little nods and flicks the tail. ears lead, head lags (overlap).
EARS_R = {"ear_R": {"yaw": -32, "roll": -6}}
EARS_L = {"ear_L": {"yaw": 32, "roll": 6}}
H["FF"] = (200, [
    (0, {}),
    (10, EARS_R), (34, EARS_R),                                                     # right ear snaps toward a sound, holds
    (44, dict(EARS_L, ear_R={"yaw": -8})),                                          # left ear catches something else
    (56, dict(EARS_L, head={"yaw": 14}, neck={"yaw": 6})),                          # head follows the left ear (lags it)
    (70, dict(EARS_L, head={"yaw": 16, "roll": 15}, neck={"yaw": 6})),              # curious tilt
    (96, dict(EARS_L, head={"yaw": 16, "roll": 15}, neck={"yaw": 6})),
    (108, {"ear_L": {"pitch": -6}, "ear_R": {"pitch": -6}}),                      # back to centre, ears relax forward
    (122, {"neck": {"pitch": -16}, "head": {"pitch": -18}, "body": {"pitch": -3}, "ear_L": {"pitch": 26, "yaw": 8}, "ear_R": {"pitch": 26, "yaw": -8}}),
    (150, {"neck": {"pitch": -16}, "head": {"pitch": -18}, "body": {"pitch": -3}, "ear_L": {"pitch": 26, "yaw": 8}, "ear_R": {"pitch": 26, "yaw": -8}}),
    (164, {"ear_L": {"yaw": 10}, "ear_R": {"yaw": -10}}),                           # head up, ears perk wide
    (200, {})],
    both(lambda g, f, t: (g.rotate("tail_1", f, 6 * math.sin(PI2 * t), "yaw"), g.rotate("tail_2", f, 9 * math.sin(PI2 * t - 0.8), "yaw")),
         lambda g, f, t: g.rotate("head", f, 4 * max(0.0, math.sin(PI2 * f / 6)) if 126 <= f <= 148 else 0, "pitch"),   # sniff nods
         lambda g, f, t: g.rotate("jaw", f, -3 * max(0.0, math.sin(PI2 * f / 6)) if 126 <= f <= 148 else 0, "pitch"),
         flicks([172], "tail_2", "yaw", 22, dur=8), flicks([175], "tail_1", "yaw", 10, dur=8),
         flicks([22], "ear_R", "roll", -10, dur=4), flicks([62], "ear_L", "roll", 10, dur=4)))      # ear twitches mid-listen
# crocodile: basks with the jaw gaping, snaps shut, tail sweeps
H["CR"] = (210, [
    (0, {}), (40, {"head": {"pitch": 10}, "jaw": {"pitch": -28}}), (130, {"head": {"pitch": 10}, "jaw": {"pitch": -28}}), (134, {"head": {"pitch": 4}}),
    (160, {"tail_1": {"yaw": 12}, "tail_2": {"yaw": 16}, "tail_3": {"yaw": 20}}), (190, {"tail_1": {"yaw": -6}, "tail_2": {"yaw": -8}, "tail_3": {"yaw": -10}}), (210, {})],
    None)
# platypus: bill dabbling at the ground, tail slap
H["PL"] = (150, [(0, {}), (20, {"head": {"pitch": -14}}), (70, {"head": {"pitch": -14}}), (90, {}), (105, {"tail_1": {"pitch": 18}, "tail_2": {"pitch": 14}}), (112, {"tail_1": {"pitch": -6}}), (125, {}), (150, {})],
    lambda g, f, t: (g.rotate("head", f, 6 * math.sin(PI2 * f / 8) if 22 <= f <= 68 else 0, "yaw"), g.rotate("jaw", f, -6 * max(0, math.sin(PI2 * f / 8)) if 22 <= f <= 68 else 0, "pitch")))
# guinea pig: sniffs, then POPCORNS (the happy jump-twist guinea pigs do)
def gp_air(t):
    return max(0.0, math.sin(math.pi * (t - 0.55) / 0.12)) if 0.55 < t < 0.67 else 0.0
H["GP"] = (150, [(0, {}), (20, {"head": {"pitch": 8, "yaw": 10}}), (45, {"head": {"pitch": 8, "yaw": -10}}), (70, {}),
                 (80, {"body": {"pitch": -6}}), (88, {"body": {"pitch": 10, "roll": 18}, "head": {"yaw": 20}}), (98, {"body": {"roll": -6}}), (110, {}), (150, {})],
    lambda g, f, t: (g.rotate("head", f, 2 * math.sin(PI2 * f / 5) if f < 60 else 0, "pitch"), g.rotate("ear_L", f, 20 * gp_air(t), "pitch"), g.rotate("ear_R", f, 20 * gp_air(t), "pitch")))
# gorilla: chest beat (arms up, alternating), then sits back heavy
UP_L = {"fleg_L": {"pitch": 34, "roll": 30}, "fshin_L": {"pitch": 85}}; UP_R = {"fleg_R": {"pitch": 34, "roll": -30}, "fshin_R": {"pitch": 85}}   # fists to the CHEST, elbows out (v1 raised them over the face)
def gr_beat(g, f, t):
    if 60 <= f <= 110:
        k = math.sin(PI2 * (f - 60) / 8)
        g.rotate("fleg_L", f, 12 * k, "roll"); g.rotate("fleg_R", f, 12 * k, "roll")
H["GR"] = (180, [(0, {}), (40, {"body": {"pitch": 20}}), (60, dict({"body": {"pitch": 22}, "head": {"pitch": -16}}, **UP_L, **UP_R)), (110, dict({"body": {"pitch": 22}, "head": {"pitch": -16}}, **UP_L, **UP_R)),
                 (135, {"body": {"pitch": 4, "roll": 4}}), (180, {})], gr_beat)
# ostrich: pecks at the ground twice, then a bobbing look around
PECK = {"body": {"pitch": -24}, "leg_L": {"pitch": 24}, "leg_R": {"pitch": 24}, "tail": {"pitch": 20}, "neck": {"pitch": -112}, "head": {"pitch": 74}}   # v2: reaches the ground (v1 stopped mid-air)
H["OS"] = (180, [(0, {}), (25, PECK), (30, {"body": {"pitch": -20}, "leg_L": {"pitch": 20}, "leg_R": {"pitch": 20}, "tail": {"pitch": 16}, "neck": {"pitch": -92}, "head": {"pitch": 60}}), (35, PECK), (55, {}), (80, {"head": {"yaw": 35}}), (110, {"head": {"yaw": -35}}), (140, {}), (180, {})],
    lambda g, f, t: g.rotate("wing_L", f, 10 * max(0, math.sin(PI2 * (f - 150) / 20)) if 150 <= f <= 170 else 0, "roll") or g.rotate("wing_R", f, -10 * max(0, math.sin(PI2 * (f - 150) / 20)) if 150 <= f <= 170 else 0, "roll"))
# owl: snaps its head round almost backwards and holds, tufts twitch
H["OW"] = (180, [(0, {}), (18, {"head": {"yaw": 110}}), (60, {"head": {"yaw": 110}}), (72, {"head": {"yaw": 110, "roll": 20}}), (90, {"head": {"yaw": 110, "roll": 20}}),
                 (104, {}), (118, {"head": {"yaw": -100}}), (150, {"head": {"yaw": -100}}), (165, {}), (180, {})],
    both(flicks([40, 130], "tuft_L", "roll", 15), flicks([44, 134], "tuft_R", "roll", -15), lambda g, f, t: g.rotate("body", f, 3 * math.sin(PI2 * t), "roll")))
# kangaroo: stands up tall on its tail to look, scratches, drops back down
H["KG"] = (180, [(0, {}), (30, {"body": {"pitch": 18}, "head": {"pitch": -14}, "tail": {"pitch": -8}}), (80, {"body": {"pitch": 18}, "head": {"pitch": -14, "yaw": 25}, "tail": {"pitch": -8}}),
                 (95, {}), (110, {"arm_R": {"pitch": 50, "roll": 20}, "head": {"roll": -10}}), (140, {"arm_R": {"pitch": 50, "roll": 20}, "head": {"roll": -10}}), (160, {}), (180, {})],
    both(lambda g, f, t: g.rotate("arm_R", f, 10 * math.sin(PI2 * f / 5) if 112 <= f <= 138 else 0, "pitch"), flicks([40, 70], "ear_L", "yaw", 20), flicks([50], "ear_R", "yaw", -20)))
# crab: claw wave / snap at you, eye stalks look around
H["CB"] = (150, [(0, {}), (25, {"claw_L": {"pitch": 35}, "claw_R": {"pitch": 35}}), (75, {"claw_L": {"pitch": 35}, "claw_R": {"pitch": 35}}), (95, {}), (150, {})],
    lambda g, f, t: (g.rotate("claw_L", f, 14 * max(0, math.sin(PI2 * f / 10)) if 28 <= f <= 72 else 0, "yaw"), g.rotate("claw_R", f, -14 * max(0, math.sin(PI2 * (f + 5) / 10)) if 28 <= f <= 72 else 0, "yaw"),
                     g.rotate("eye_L", f, 12 * math.sin(PI2 * 2 * t), "roll"), g.rotate("eye_R", f, 12 * math.sin(PI2 * 2 * t + 1), "roll")))
# whale: floats, lazy barrel roll of the fins and a slow fluke wave
H["WH"] = (240, [(0, {}), (120, {"body": {"roll": 12}}), (240, {})],
    lambda g, f, t: (g.rotate("tail_1", f, 6 * math.sin(PI2 * 2 * t), "pitch"), g.rotate("fluke", f, 12 * math.sin(PI2 * 2 * t - 1), "pitch"),
                     g.rotate("fin_L", f, 10 * math.sin(PI2 * 3 * t), "roll"), g.rotate("fin_R", f, -10 * math.sin(PI2 * 3 * t), "roll")))


def rig_for(code):
    return bpy.data.objects.get(code + "_Rig") if code != "CB" else bpy.data.objects.get("CB_Rig.001")


def run(codes=None):
    rep = {}
    for code in codes or H:
        N, keys, extra = H[code]
        rig = rig_for(code)
        if not rig: rep[code] = "no rig"; continue
        lift = None
        if code == "GP": lift = lambda t: 0.9 * gp_air(t)
        if code == "WH": lift = lambda t: 0.8 + 0.2 * math.sin(PI2 * t)
        rep[code] = round(idle(rig, code + "_Idle", N, keys, extra=extra, lift=lift), 4)
    return rep
