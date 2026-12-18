# Cactohipopotamo = a tall SAGUARO CACTUS body (green, yellow spine dots) with a grey HIPPO head on the front (big snout,
# tusk teeth in the lower jaw, pink-lined ears, square eyes), no legs at all, standing in two big brown leather SANDALS
# (huaraches with green straps) splayed in a V. A lazy beach hippo.
# Walk = sandal SHUFFLE: no legs, so the whole cactus waddles side to side, each sandal lifts a little, slides forward and
#        slaps down flat; ears wiggle (hippos flick their ears), head bobs lazily.
# Idle = the famous HIPPO YAWN (jaw gapes wide, head tips back, ears flatten), ear-flick wiggle, impatient sandal TAP,
#        then a lazy side-to-side sway like it's sunbathing.
BONES = {"root": ((0, -2.79, 0.8), (0, -1.79, 0.8), None), "body": ((0, -2.4, 1.2), (0, 2.7, 1.2), "root"),
         "head": ((0, 1.0, 0.3), (0, 1.0, -1.7), "body"), "jaw": ((0, 0.75, 0.3), (0, 0.0, -1.6), "head"),
         "ear_R": ((0.75, 1.6, -0.1), (1.6, 2.7, -0.1), "head"), "ear_L": ((-0.75, 1.6, -0.1), (-1.6, 2.7, -0.1), "head"),
         "foot_R": ((0.9, -2.6, 0.7), (2.4, -2.6, -2.2), "root"), "foot_L": ((-0.9, -2.6, 0.7), (-2.4, -2.6, -2.2), "root")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2; s = "R" if cx > 0 else "L"
    if mx[1] < -2.0: return "foot_" + s
    if mn[1] > 1.45 and mx[1] > 2.7 and abs(cx) > 0.9: return "ear_" + s
    if mx[1] < 0.9 and mn[1] > -0.2: return "jaw"
    if mx[2] < 0.6: return "head"
    return "body"
LEGS = {}; CUTS = {}
PH = {"foot_L": 0.0, "foot_R": 0.5}
def shuffle(g, f, t, n, ph, stride=0.55, lift=0.3):
    u = (t - ph) % 1.0
    if u < 0.4:                                                         # swing: lift, slide forward, slap
        v = u / 0.4; e = 0.5 - 0.5 * math.cos(math.pi * v)
        g.move(n, f, (0, stride * (2 * e - 1), lift * math.sin(math.pi * v)))
        g.rotate(n, f, -8 * math.sin(math.pi * v), "pitch")             # toe tips up as it lifts
    else:                                                               # stance: planted, slides back linearly
        v = (u - 0.4) / 0.6; g.move(n, f, (0, stride * (1 - 2 * v), 0))
def walk_sig(g, f, t):
    for n, ph in PH.items(): shuffle(g, f, t, n, ph)
    r = -6 * S(P2 * t); g.rotate("body", f, r, "roll"); g.rotate("body", f, 4 * S(P2 * t), "yaw")
    g.move("body", f, (0, 0, 1.45 * math.sin(math.radians(abs(r)))))   # rock on the bottom edge: the corner never sinks below the soles
    g.rotate("head", f, 3 * S(P2 * 2 * (t - 0.1)), "pitch")
    g.rotate("ear_R", f, -10 * S(P2 * 2 * t), "roll"); g.rotate("ear_L", f, 10 * S(P2 * 2 * t + 1.0), "roll")
WALK = dict(N=24, phases={}, sig=walk_sig,
            kw=dict(amp=0, fold=(0, 0), stance=0.6, roll=0, sway=3, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
YAWN = dict(head={"pitch": 16}, jaw={"pitch": 42}, ear_R={"roll": 25}, ear_L={"roll": -25}, body={"pitch": 4})
IKEYS = [(0, {}), (10, {}), (24, YAWN), (40, YAWN), (50, {}), (144, {})]
def idle_fx(g, f, t):
    if 30 <= f <= 40: g.rotate("head", f, 2 * math.sin(2 * math.pi * f / 4), "roll")        # yawn shiver
    if 52 <= f <= 64:                                                                          # ear-flick wiggle
        w = 18 * math.sin(2 * math.pi * f / 2.5); g.rotate("ear_R", f, -w, "roll"); g.rotate("ear_L", f, w, "roll")
    if 68 <= f <= 90:                                                                          # impatient sandal tap
        v = ((f - 68) % 5.5) / 5.5; g.rotate("foot_R", f, -12 * math.sin(math.pi * v), "pitch")
    s_ = (f - 94) / 40.0                                                                     # sunbathing sway, rocking on the base
    if 0 <= s_ <= 1:
        r = 6 * math.sin(2 * math.pi * 1.5 * s_) * math.sin(math.pi * s_); g.rotate("body", f, r, "roll")
        g.move("body", f, (0, 0, 1.45 * math.sin(math.radians(abs(r)))))
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=1.0, period=48)
