# configs for the pack DOG and CAT (new codes DOG/CAT; the old DG/CT rigs were not traces of the pack originals)
def own_dog(mn, mx):
    cc = [(a + b) / 2 for a, b in zip(mn, mx)]; side = "L" if cc[0] < 0 else "R"
    if mx[1] < 0.5 and mn[1] < -1.8 and abs(cc[0]) > 0.3: return ("fleg_" if cc[2] < -0.3 else "bleg_") + side
    if mn[2] > 1.0 and mx[1] > 1.0: return "tail"
    if abs(cc[0]) > 0.65 and mx[2] < -1.0 and mn[1] > 0.0: return "ear_" + side
    if mx[2] < -0.75 and mn[1] > -0.1: return "head"
    return "body"
def own_cat(mn, mx):
    cc = [(a + b) / 2 for a, b in zip(mn, mx)]; side = "L" if cc[0] < 0 else "R"
    if mx[1] < 0.2 and mn[1] < -1.4 and abs(cc[0]) > 0.2: return ("fleg_" if cc[2] < -0.3 else "bleg_") + side
    if mn[2] > 0.5 and mx[1] > 0.0 and mx[2] > 1.5: return "tail"
    if mn[1] > 0.8 and mx[2] < -1.2: return "ear_" + side
    if mx[2] < -0.75 and mn[1] > -0.2: return "head"
    return "body"
def sig_dog(S, P2):
    def sig(g, f, t):
        g.rotate("tail", f, 22 * S(P2 * 2 * t), "yaw"); g.rotate("ear_L", f, 10 * S(P2 * (t - 0.2)), "pitch"); g.rotate("ear_R", f, 10 * S(P2 * (t - 0.2)), "pitch")
        g.rotate("head", f, 2 * S(P2 * (t + 0.1)), "pitch")
    return sig
def sig_cat(S, P2):
    def sig(g, f, t):
        g.rotate("tail", f, 12 * S(P2 * (t - 0.15)), "yaw"); g.rotate("tail", f, 6 * S(P2 * (t - 0.3)), "pitch")
        g.rotate("head", f, -2 * S(P2 * (t + 0.1)), "roll")
    return sig
def fx_dog(ins):
    return ins["both"](ins["flicks"]([20, 100], "ear_L", "pitch", 18), ins["flicks"]([60, 130], "ear_R", "pitch", 18), ins["flicks"]([10, 40, 70, 100, 130, 160], "tail", "yaw", 28, dur=8))
def fx_cat(ins):
    return ins["both"](ins["flicks"]([30, 120], "ear_L", "yaw", 16), ins["flicks"]([60, 150], "ear_R", "yaw", -16), ins["flicks"]([45, 110, 170], "tail", "yaw", 24, dur=14))
LOOK = lambda y, p: {"head": {"yaw": y, "pitch": p}}
DOG = dict(code="DOG", src="Animaldog1", coll="Dog_Traced_Study", G=-2.1, knee=-1.5, hip=-0.7, FZ=-1.13, BZ=0.7, LX=0.7,
    bones={"body": ((0, -0.3, 1.4), (0, -0.3, -1.5), "root"), "head": ((0, 0.2, -1.0), (0, 0.6, -2.5), "body"), "ear_L": ((-0.85, 1.45, -1.5), (-1.2, 0.3, -1.5), "head"),
           "ear_R": ((0.85, 1.45, -1.5), (1.2, 0.3, -1.5), "head"), "tail": ((0, 0.4, 1.2), (0, 2.0, 2.7), "body")},
    owner=own_dog, gait="LS", N=24, walk=dict(amp=22, fold=(40, 34), stance=0.58, roll=2, sway=2, pitch=1.2, neck=(2, 0.1), head=(2, 0.12), tail=(0, 0, 0), ears=0), sig=sig_dog,
    idle_n=180, idle_keys=[(0, {}), (30, LOOK(14, 6)), (60, LOOK(14, 6)), (80, {}), (110, LOOK(-14, 4)), (140, LOOK(-14, 4)), (160, {}), (180, {})], idle_fx=fx_dog)
CAT = dict(code="CAT", src="Animalcat1", coll="Cat_Traced_Study", G=-1.59, knee=-1.0, hip=-0.5, FZ=-0.985, BZ=0.28, LX=0.48,
    bones={"body": ((0, -0.2, 0.8), (0, -0.2, -0.8), "root"), "head": ((0, 0.3, -0.8), (0, 0.5, -1.9), "body"), "ear_L": ((-0.28, 0.86, -1.32), (-0.35, 1.59, -1.32), "head"),
           "ear_R": ((0.28, 0.86, -1.32), (0.35, 1.59, -1.32), "head"), "tail": ((0, 0.2, 0.7), (0, 0.9, 2.0), "body")},
    owner=own_cat, gait="LS", N=28, walk=dict(amp=20, fold=(44, 38), stance=0.6, roll=2, sway=3, pitch=1, neck=(2, 0.1), head=(0, 0), tail=(0, 0, 0), ears=0), sig=sig_cat,
    idle_n=200, idle_keys=[(0, {}), (40, LOOK(-18, 8)), (80, LOOK(-18, 8)), (100, {}), (130, LOOK(12, -6)), (160, LOOK(12, -6)), (180, {}), (200, {})], idle_fx=fx_cat)
