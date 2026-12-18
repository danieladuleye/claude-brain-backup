# charrig.py - per-character rig + unique animation for the brainrot traces.
# Structure comes from autorig (one rigid bone per welded body part, parented by contact). This layer then
#  1. re-classifies parts from their real geometry (leg/arm/wing/tail/ear/hat/wheel/tentacle/head/foot/part),
#  2. picks the motion KIND from the character (biped, quad, scuttle, waddle, hop, fly, hover, wheel, slither),
#  3. applies the character's own STYLE (stride, bob, sway, arm swing, signature motion) from the STYLE table.
exec(open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\pack_traces\autorig.py").read(), globals())
import hashlib

def bone_boxes(ob, rig):
    me = ob.data; out = {}
    for vg in ob.vertex_groups:
        idx = [v.index for v in me.vertices if any(g.group == vg.index and g.weight > 0.99 for g in v.groups)]
        if idx:
            P = np.array([me.vertices[i].co[:] for i in idx]); out[vg.name] = (P.min(0), P.max(0), len(idx))
    return out

def reclass(ob, rig, roles, kind="biped"):
    """returns (roles2, info). info[b] = dict(c=normalised centre (x right, y up 0..1, z forward), e=normalised extent, role, parent, side)"""
    bb = bone_boxes(ob, rig)
    allp = np.array([v.co[:] for v in ob.data.vertices]); mn = allp.min(0); mx = allp.max(0)
    W = max(mx[0] - mn[0], 1e-3); H = max(mx[1] - mn[1], 1e-3); D = max(mx[2] - mn[2], 1e-3); xc = (mx[0] + mn[0]) / 2; zc = (mx[2] + mn[2]) / 2
    info = {}; r2 = dict(roles)
    for b, (a, c, n) in bb.items():
        if b in ("root", "body"): continue
        cen = (a + c) / 2; e = (c - a)
        nx = (cen[0] - xc) / W * 2; ny = (cen[1] - mn[1]) / H; nz = -(cen[2] - zc) / D * 2   # +z = forward (pack forward is -Z)
        pb = rig.data.bones[b].parent
        info[b] = dict(c=(nx, ny, nz), e=(e[0] / W, e[1] / H, e[2] / D), n=n, role=roles.get(b, "part"), parent=pb.name if pb else None)
    animal = kind in ("quad", "scuttle", "hop", "waddle", "hover", "fly", "slither")
    for b, i in info.items():
        role = roles.get(b, "part"); ex, ey, ez = i["e"]; nx, ny, nz = i["c"]; side = "L" if nx < 0 else "R"
        base = role.split("_")[0]
        if base in ("part", "arm", "foot"):
            small = ex < 0.25 and ey < 0.4 and ez < 0.35
            if ny > 0.8 and abs(nx) < 0.35 and ey < 0.25 and base == "part" and ex < 0.7: r2[b] = "hat"
            elif ny < 0.35 and ex < 0.2 * max(ey, ez, 1e-3) and ey > 0.22 and ez > 0.22: r2[b] = "wheel"
            elif nz < -0.35 and ny < 0.8 and base in ("part", "arm") and small and abs(nx) < 0.35: r2[b] = "tail"
            elif ny > 0.7 and abs(nx) > 0.2 and abs(nx) < 0.95 and small and ey < 0.3 and animal and base in ("part", "arm"): r2[b] = "ear_" + side
            elif base == "part" and abs(nx) < 0.3 and (ex > 0.28 or ez > 0.28 or ey > 0.3): r2[b] = "torso"
            elif base == "arm" and animal and ny < 0.7: r2[b] = "leg_" + side
        if r2[b] == "part" and ey < 0.12 and ez > 0.25 and abs(nx) > 0.5: r2[b] = "wing_" + side
        info[b]["role"] = r2[b]; info[b]["side"] = r2[b].split("_")[1] if "_" in r2[b] else side
    return r2, info

# --- styles: kind + parameters. Fields: N(frames/cycle) stride(deg) bob(frac H) sway(deg) arm(deg) head(deg) tail(deg) flap(deg) idle (see IDLES)
def S(kind, **k): d = dict(kind=kind, N=32, stride=24, bob=0.02, sway=2.5, arm=18, head=2, tail=14, flap=30, idle="breathe", amp=1.0); d.update(k); return d
STYLE = {
 # humanoids / bipeds
 "Tungsahur": S("biped", N=40, stride=18, bob=0.012, sway=1.5, arm=14, idle="sway", amp=0.6),          # tall waffle: slow heavy sway
 "Matteo": S("biped", N=28, stride=20, arm=22, head=3, idle="hat"),
 "Bobritobandito": S("biped", N=30, stride=22, arm=16, sway=3.5, idle="hat"),
 "Timcheese": S("biped", N=26, stride=22, arm=12, sway=1.5, idle="look"),
 "Brrbrrpatapim": S("biped", N=44, stride=26, bob=0.03, sway=4, arm=20, head=4, idle="trunk"),         # heavy stomp, trunk swings
 "Lerulerulerule": S("biped", N=34, stride=20, arm=18, sway=2.5, idle="hat"),
 "Odindindindun": S("biped", N=36, stride=22, bob=0.03, sway=4, arm=24, idle="bounce"),
 "Orangutiniananassini": S("biped", N=34, stride=18, arm=30, sway=3, idle="sway"),
 "Pipipotato": S("biped", N=26, stride=22, bob=0.025, arm=20, idle="bounce"),
 "Pothotspot": S("biped", N=30, stride=18, arm=26, sway=2, idle="look"),
 "Gorillowatermelondrillo": S("biped", N=44, stride=20, bob=0.035, sway=5, arm=28, idle="chest"),
 "Ganganzellitrulala": S("biped", N=28, stride=22, arm=20, idle="hat"),
 "Jobjobjobsahur": S("biped", N=22, stride=26, bob=0.03, arm=30, idle="bounce"),
 "Noomyexamen": S("biped", N=24, stride=24, arm=26, sway=3, idle="wave"),
 "Yessmyexamen": S("biped", N=24, stride=24, arm=26, sway=3, idle="wave"),
 "Smurfogatto": S("biped", N=28, stride=20, arm=16, idle="hat"),
 "Lostralaleritos": S("biped", N=36, stride=18, bob=0.03, sway=4, idle="bounce"),
 "Chillinchili": S("biped", N=30, stride=14, bob=0.03, sway=6, arm=34, idle="wave"),
 "Swagsoda": S("biped", N=26, stride=18, bob=0.035, sway=5, arm=38, idle="wave"),
 "Bananadancana": S("biped", N=24, stride=16, bob=0.04, sway=8, arm=46, idle="dance"),
 "Ballerinolololo": S("biped", N=22, stride=14, bob=0.04, sway=5, arm=30, idle="dance"),
 "Ballerinacappuccina": S("biped", N=26, stride=10, bob=0.035, sway=4, arm=20, idle="twirl"),
 "Espressosignora": S("biped", N=30, stride=8, bob=0.02, sway=3, arm=14, idle="twirl"),
 "Cappuccinoassassino": S("biped", N=22, stride=30, bob=0.015, sway=2, arm=12, head=1, idle="look"),     # sneaky quick tiptoe
 "Triplitotralaleritos": S("biped", N=34, stride=14, sway=2, idle="sway"),
 "Trippitroppitroppatrippa": S("biped", N=32, stride=20, arm=22, idle="look"),
 "Quesadillacrocodila": S("biped", N=34, stride=20, arm=22, sway=3, idle="jaw"),
 "Bananinikittini": S("biped", N=28, stride=22, arm=26, tail=20, idle="tail"),
 "Chimpanzinibananini": S("waddle", N=30, stride=12, bob=0.03, sway=7, arm=24, idle="bounce"),
 "Pandaccinibananini": S("quad", N=30, stride=22, bob=0.02, idle="breathe"),
 "Sixseven": S("biped", N=20, stride=28, bob=0.05, sway=8, arm=30, idle="bounce"),
 "Worl": S("biped", N=28, stride=20, bob=0.03, sway=6, arm=24, idle="bounce"),
 "Gangsterfootera": S("hover", N=48, bob=0.03, sway=3, idle="sway"),
 "Lirililarila": S("quad", N=40, stride=18, bob=0.025, sway=3, idle="trunk"),
 "1x1x1x1": S("biped", N=24, stride=26, bob=0.02, sway=1, arm=20, idle="look"),
 "Pakrahmatmamat": S("hop", N=26, bob=0.1, sway=3, idle="bounce"),
 "Pakrahmatmatina": S("hop", N=26, bob=0.1, sway=3, idle="bounce"),
 "Garamararam": S("biped", N=40, stride=18, bob=0.02, sway=3, idle="sway"),
 "Madudung": S("waddle", N=34, stride=14, bob=0.025, sway=6, idle="sway"),
 "Karkerkarkurkur": S("biped", N=36, stride=18, arm=18, sway=2, idle="look"),
 "Tirilikalikatirilikalako": S("waddle", N=26, stride=22, bob=0.03, sway=6, idle="tail"),
 "Illuminatotriangolo": S("hover", N=64, bob=0.015, sway=1.5, idle="sway"),
 "Esoksekolah": S("waddle", N=26, stride=14, bob=0.03, sway=5, arm=26, idle="tongue"),
 "Cachorritomelonito": S("biped", N=34, stride=24, bob=0.03, sway=4, arm=30, idle="chest"),
 "Strawberrelliflamingelli": S("biped", N=36, stride=16, bob=0.02, sway=3, idle="neck"),
 "Trictracbarabum": S("waddle", N=32, stride=14, bob=0.03, sway=6, idle="look"),
 "Avocadiniguffo": S("waddle", N=28, stride=14, bob=0.03, sway=6, flap=14, idle="owl"),
 "Fluriflura": S("waddle", N=22, stride=24, bob=0.035, sway=5, flap=26, idle="flap"),
 "Brribrribicusdicus": S("waddle", N=24, stride=22, bob=0.035, sway=6, flap=22, idle="flap"),
 "Meowl": S("biped", N=28, stride=18, bob=0.02, sway=3, tail=16, idle="tail"),
 "Tralalerotralala": S("quad", N=26, stride=20, bob=0.02, tail=22, idle="tail"),
 "Tralalitatralala": S("quad", N=28, stride=18, bob=0.02, tail=22, idle="tail"),
 "Tralaledon": S("quad", N=34, stride=16, bob=0.02, tail=26, idle="tail"),
 "Trulimerotrulicina": S("quad", N=24, stride=26, tail=18, idle="tail"),
 "Torrtuginnidragonfrutini": S("quad", N=46, stride=14, bob=0.012, sway=2, idle="breathe"),
 "Nyanninicattalini": S("quad", N=22, stride=28, bob=0.03, tail=26, idle="tail"),
 "Tigroligrefrutonni": S("quad", N=30, stride=24, bob=0.02, tail=20, idle="tail"),
 "Lionelcactuseli": S("quad", N=30, stride=22, bob=0.02, tail=22, idle="tail"),
 "Burbaloniluliloli": S("quad", N=34, stride=20, bob=0.025, sway=3, idle="breathe"),
 "Bambinicrostini": S("quad", N=26, stride=26, bob=0.025, tail=20, idle="ears"),
 "Cocofantoelefanto": S("quad", N=44, stride=18, bob=0.015, sway=2, idle="trunk"),
 "Strawberryelephant": S("quad", N=44, stride=18, bob=0.015, sway=2, idle="trunk"),
 "Zibrazubrazibralini": S("quad", N=28, stride=24, bob=0.02, tail=18, idle="ears"),
 "Girafaceleste": S("quad", N=40, stride=18, bob=0.02, tail=14, idle="neck"),
 "Glorbofruttodrillo": S("scuttle", N=34, stride=16, bob=0.015, sway=3, idle="jaw"),
 "Rhinotoasterino": S("quad", N=36, stride=18, bob=0.025, sway=3, idle="breathe"),
 "Frigocamelo": S("quad", N=42, stride=20, bob=0.02, sway=3, idle="neck"),
 "Svininabombardino": S("quad", N=26, stride=26, bob=0.03, tail=26, idle="tail"),
 "Chefcrabracadabra": S("scuttle", N=18, stride=20, bob=0.03, sway=4, arm=34, idle="claws"),
 "Blueberrinnioctopusini": S("slither", N=48, bob=0.03, sway=3, idle="tentacles"),
 "Trippitroppi": S("scuttle", N=26, stride=22, bob=0.02, sway=3, idle="claws"),
 "Bonecaambalabu": S("hop", N=30, bob=0.14, sway=2, idle="bounce"),
 "Agarrinilapallini": S("hop", N=36, bob=0.08, sway=5, idle="sway"),
 "Dragoncannelloni": S("fly", N=30, bob=0.05, flap=38, idle="flap"),
 "Bombardirocrocodilo": S("fly", N=40, bob=0.03, flap=6, sway=8, idle="bank"),
 "Bombombinigusini": S("fly", N=40, bob=0.03, flap=6, sway=8, idle="bank"),
 "Orcaleroorcala": S("hover", N=36, bob=0.05, sway=6, idle="swim"),
 "Bananitadolphinita": S("hover", N=36, bob=0.05, sway=6, idle="swim"),
 "Chicleteirabicicleteira": S("wheel", N=28, stride=30, bob=0.01, sway=2, idle="pedal"),
 "Chicleteirinabicicleteirina": S("wheel", N=28, stride=30, bob=0.01, sway=2, idle="pedal"),
 "Cavallovirtuoso": S("hover", N=36, bob=0.02, sway=2, idle="play"),
 "Lagrandecombinasion": S("quad", N=40, stride=14, bob=0.02, sway=2, idle="breathe"),
 "Lavaccasaturnosaturnita": S("hover", N=60, bob=0.02, sway=2, idle="sway"),
 "Pipikiwi": S("biped", N=28, stride=20, arm=16, idle="look"),
}
def style_of(code):
    s = STYLE.get(code)
    if s is None:
        h = int(hashlib.md5(code.encode()).hexdigest(), 16)
        s = S("biped", N=24 + h % 16, stride=18 + h % 10, sway=2 + h % 4, idle="look")
    return s

# ---------------- motion kit -----------------
def _legs(info): return [(b, i) for b, i in info.items() if i["role"].startswith("leg")]
def _by(info, pre): return [(b, i) for b, i in info.items() if i["role"].startswith(pre)]
def _phase(kind, i, rank=None):
    nx, _, nz = i["c"]; left = i.get("side", "L" if nx < 0 else "R") == "L"; front = nz > 0
    if kind == "quad": return 0.0 if (left == front) else 0.5           # diagonal trot
    if kind == "scuttle": return (0.0 if left else 0.5) + (0.25 if front else 0)
    return 0.0 if left else 0.5

def walk_motion(g, st, info, H):
    CODE_ = st.get("code")
    N = st["N"]; kind = st["kind"]; amp = st["amp"]
    for f in range(N + 1):
        t = f / N
        bob = st["bob"]
        if kind in ("hover", "fly", "slither"):
            g.move("body", f, (0, 0, bob * H * (1 + S_(P2 * t)) * 0.5 + 0.02 * H)); g.rotate("body", f, st["sway"] * S_(P2 * t), "roll"); g.rotate("body", f, 2.5 * S_(P2 * (t - 0.25)), "pitch")
        elif kind == "hop":
            air = max(0.0, S_(P2 * t)); g.move("body", f, (0, 0, bob * H * air)); g.rotate("body", f, -8 * S_(P2 * t), "pitch")
        elif kind == "wheel":
            g.move("body", f, (0, 0, bob * H * abs(S_(P2 * 2 * t)))); g.rotate("body", f, st["sway"] * S_(P2 * t), "roll")
        else:
            g.move("body", f, (0, 0, bob * H * abs(S_(P2 * t)))); g.rotate("body", f, st["sway"] * S_(P2 * t), "roll"); g.rotate("body", f, 1.2 * S_(P2 * 2 * t), "pitch")
            if kind == "waddle": g.rotate("body", f, st["sway"] * 1.4 * S_(P2 * t), "yaw")
        for b, i in info.items():
            r = i["role"]; base = r.split("_")[0]; s = -1 if i.get("side") == "L" else 1; ph = _phase(kind, i)
            par = info.get(i.get("parent")); lower = base == "leg" and par is not None and par["role"].startswith("leg")
            if lower:
                psw = _phase(kind, par); fold = max(0.0, S_(P2 * (t + psw) - 1.0)) if False else max(0.0, -S_(P2 * (t + psw)))
                g.rotate(b, f, (-0.55 * amp * st["stride"] * S_(P2 * (t + psw)) if kind in ("biped", "quad", "waddle", "wheel") else 0) - 18 * fold * (1 if kind in ("quad", "biped") else 0), "pitch")
            elif base == "leg":
                if kind == "hop": g.rotate(b, f, 32 * max(0.0, S_(P2 * t)) - 6, "pitch")
                elif kind == "scuttle": g.rotate(b, f, 0.0, "pitch"); g.rotate(b, f, st["stride"] * S_(P2 * (t + ph)), "roll")
                elif kind in ("hover", "fly", "slither"): g.rotate(b, f, 8 * S_(P2 * (t + ph)), "pitch")
                elif kind == "wheel": g.rotate(b, f, st["stride"] * S_(P2 * (t + ph)), "pitch")
                else: g.rotate(b, f, amp * st["stride"] * S_(P2 * (t + ph)), "pitch")
            elif base == "foot": g.rotate(b, f, 8 * S_(P2 * (t - 0.1)), "pitch")
            elif base == "arm" and info.get(i.get("parent"), {}).get("role", "").startswith("arm"):
                ps = -1 if info[i["parent"]].get("side") == "L" else 1
                g.rotate(b, f, 0.45 * amp * st["arm"] * ps * S_(P2 * (t - 0.12)), "pitch")        # forearm / hand lags and bends
            elif base == "arm":
                if kind == "quad": g.rotate(b, f, st["stride"] * S_(P2 * (t + _phase("quad", i))), "pitch")
                elif kind == "scuttle": g.rotate(b, f, st["arm"] * S_(P2 * (t * 2 + (0 if s < 0 else 0.5))), "roll")
                elif kind == "hop": g.rotate(b, f, -26 * max(0.0, S_(P2 * t)), "pitch")
                elif kind in ("fly", "hover"): g.rotate(b, f, 6 * S_(P2 * (t + (0 if s < 0 else .5))), "pitch")
                else: g.rotate(b, f, amp * st["arm"] * s * S_(P2 * t), "pitch"); g.rotate(b, f, 3 * s, "roll")
            elif base == "wing":
                fl = st["flap"] if kind in ("fly", "waddle") else 6
                g.rotate(b, f, s * fl * S_(P2 * t * (1 if kind == "fly" else 2)), "roll")
            elif base == "tail": g.rotate(b, f, st["tail"] * S_(P2 * (t - 0.2)), "yaw"); g.rotate(b, f, 6 * S_(P2 * (t - 0.35)), "pitch")
            elif base == "ear": g.rotate(b, f, 6 * S_(P2 * (t - 0.3 - 0.05 * s)), "pitch")
            elif base == "hat": g.rotate(b, f, 4 * S_(P2 * (t - 0.4)), "pitch"); g.rotate(b, f, 2 * S_(P2 * (t - 0.3)), "roll")
            elif base == "wheel": g.rotate(b, f, -360 * t, "pitch")
            elif base == "head":
                g.rotate(b, f, -st["head"] * S_(P2 * 2 * t), "pitch"); g.rotate(b, f, -st["head"] * 1.5 * S_(P2 * t), "yaw")
            elif base == "torso": pass
            else:
                g.rotate(b, f, 3 * S_(P2 * (t - 0.15)), "pitch"); g.rotate(b, f, 2 * S_(P2 * (t - 0.4)), "yaw")
        extras(CODE_, "walk", g, f, t, st, info, H)

def idle_motion(g, st, info, H):
    CODE_ = st.get("code")
    N = 96; idle = st["idle"]
    for f in range(N + 1):
        t = f / N
        g.move("body", f, (0, 0, 0.012 * H * S_(P2 * t))); g.rotate("body", f, 0.8 * S_(P2 * (t + 0.2)), "pitch")
        if idle == "bounce": g.move("body", f, (0, 0, 0.03 * H * abs(S_(P2 * 2 * t))))
        if idle in ("sway", "dance", "twirl"): g.rotate("body", f, 4 * S_(P2 * t), "roll")
        if idle == "twirl": g.rotate("body", f, 30 * S_(P2 * t), "yaw")
        if idle == "dance": g.move("body", f, (0, 0, 0.03 * H * abs(S_(P2 * 2 * t)))); g.rotate("body", f, 8 * S_(P2 * 2 * t), "yaw")
        if idle in ("swim", "bank"): g.rotate("body", f, 7 * S_(P2 * t), "roll"); g.move("body", f, (0, 0, 0.03 * H * S_(P2 * t)))
        for b, i in info.items():
            r = i["role"]; base = r.split("_")[0]; s = -1 if i.get("side") == "L" else 1; ph = (abs(hash(b)) % 100) / 100.0
            if base == "arm" and info.get(i.get("parent"), {}).get("role", "").startswith("arm"):
                g.rotate(b, f, 6 * S_(P2 * (t - 0.15)), "pitch")
            elif base == "arm":
                a = {"wave": 38, "dance": 30, "chest": 24, "claws": 22}.get(idle, 3)
                if idle == "wave" and s > 0: g.rotate(b, f, -50 + 25 * S_(P2 * 3 * t), "roll")
                elif idle == "chest": g.rotate(b, f, -60 * max(0, S_(P2 * 2 * t)), "pitch")
                else: g.rotate(b, f, a * S_(P2 * (t + ph * .3 + (0 if s < 0 else .5))), "pitch"); g.rotate(b, f, 2 * s * S_(P2 * t), "roll")
            elif base == "head":
                g.rotate(b, f, 2.5 * S_(P2 * (t - .15)), "pitch")
                if idle == "look" or idle == "owl": g.rotate(b, f, (25 if idle == "owl" else 14) * S_(P2 * t) * (1 if S_(P2 * t * 2) > -0.3 else 0.4), "yaw")
                elif idle == "play": g.rotate(b, f, 12 * S_(P2 * 4 * t), "pitch")
                else: g.rotate(b, f, 5 * S_(P2 * (t + ph * .2)), "yaw")
            elif base == "tail": g.rotate(b, f, (26 if idle == "tail" else 8) * S_(P2 * 2 * t - ph), "yaw")
            elif base == "ear": g.rotate(b, f, (14 if idle == "ears" else 4) * max(0.0, S_(P2 * 3 * t + ph * 3)), "pitch")
            elif base == "wing": g.rotate(b, f, s * (34 if idle == "flap" else 6) * S_(P2 * (4 if idle == "flap" else 1) * t), "roll")
            elif base == "hat": g.rotate(b, f, (14 if idle == "hat" else 3) * max(0, S_(P2 * t)), "pitch")
            elif base == "wheel": g.rotate(b, f, -360 * t if idle == "pedal" else 0, "pitch")
            elif base == "leg":
                if idle == "pedal": g.rotate(b, f, 28 * S_(P2 * (2 * t + (0 if s < 0 else .5))), "pitch")
                elif idle in ("dance", "bounce"): g.rotate(b, f, 5 * S_(P2 * (2 * t + (0 if s < 0 else .5))), "pitch")
            elif base == "torso": pass
            elif base == "part":
                amp_ = {"tentacles": 18, "trunk": 14, "tongue": 22, "jaw": 12, "neck": 10, "claws": 16}.get(idle, 3)
                g.rotate(b, f, amp_ * S_(P2 * (t - ph)), "pitch"); g.rotate(b, f, amp_ * .6 * S_(P2 * (t - ph - .2)), "yaw")
        extras(CODE_, "idle", g, f, t, st, info, H)


# ---------------- signature moves (the funny, character-specific layer; overrides the listed bones/axes) ----------------
SIG = {"Tatatatasahur": "rattle", "Tungsahur": "sway_slow",
       "Chimpanzinibananini": "squish", "Pandaccinibananini": "squish", "Bananinikittini": "squish", "Bananitadolphinita": "squish",
       "Ballerinacappuccina": "pirouette", "Espressosignora": "pirouette", "Ballerinolololo": "pirouette",
       "Bananadancana": "shimmy", "Chillinchili": "shimmy", "Swagsoda": "shimmy", "Odindindindun": "shimmy",
       "Cappuccinoassassino": "stealth", "Chefcrabracadabra": "snap", "Trippitroppi": "snap",
       "Pakrahmatmamat": "stomp", "Pakrahmatmatina": "stomp", "Gangsterfootera": "stomp", "Bonecaambalabu": "stomp"}
def extras(code, mode, g, f, t, st, info, H):
    k = SIG.get(code)
    if not k: return
    tops = [b for b, i in info.items() if i["role"] in ("hat", "head")]
    arms = [b for b, i in info.items() if i["role"].startswith("arm") and not info.get(i.get("parent"), {}).get("role", "").startswith("arm")]
    if k == "rattle":                                   # boiling kettle: lid chatters in bursts, body shudders, steam-puff hops
        burst = max(0.0, S_(P2 * 2 * t)) ** 2
        for b in tops: g.rotate(b, f, 9 * burst * S_(P2 * 14 * t), "roll"); g.rotate(b, f, 7 * burst * S_(P2 * 11 * t + 1), "pitch")
        g.rotate("body", f, 2.5 * burst * S_(P2 * 17 * t), "yaw")
        if mode == "idle": g.move("body", f, (0, 0, 0.02 * H * burst * abs(S_(P2 * 9 * t))))
    elif k == "squish":                                 # banana-bodied thing: leans and slumps, the whole fused body wobbles
        g.rotate("body", f, 11 * S_(P2 * t), "roll"); g.rotate("body", f, 9 * S_(P2 * (t - .25)), "pitch")
        g.move("body", f, (0, 0, 0.035 * H * (1 - abs(S_(P2 * t))) * (1 if mode == "walk" else .6)))
        for b in tops: g.rotate(b, f, -14 * S_(P2 * (t - .25)), "pitch"); g.rotate(b, f, 8 * S_(P2 * t), "roll")
    elif k == "pirouette":                              # ballerina: spins on her toes in idle, tiny bourree in walk, head tilts
        if mode == "idle":
            u = (t * 2) % 1.0; ease = u * u * (3 - 2 * u); spin = 360 * ease if t < 0.5 else 0
            g.rotate("body", f, spin, "yaw"); g.move("body", f, (0, 0, 0.03 * H * (S_(math.pi * u) if t < 0.5 else 0)))
            for b in arms: g.rotate(b, f, -70 * (S_(math.pi * u) if t < 0.5 else 0), "roll")
        else:
            g.move("body", f, (0, 0, 0.05 * H * abs(S_(P2 * 2 * t)))); g.rotate("body", f, 10 * S_(P2 * t), "yaw")
        for b in tops: g.rotate(b, f, 8 * S_(P2 * t), "roll")
    elif k == "shimmy":                                 # all-out dancer
        g.rotate("body", f, 14 * S_(P2 * 2 * t), "yaw"); g.rotate("body", f, 8 * S_(P2 * 2 * t + 1.5), "roll")
        g.move("body", f, (0, 0, 0.045 * H * abs(S_(P2 * 2 * t))))
        for b in arms:
            sd = -1 if info[b].get("side") == "L" else 1
            g.rotate(b, f, sd * 40 * S_(P2 * 2 * t), "roll"); g.rotate(b, f, 35 * S_(P2 * 2 * t + (0 if sd < 0 else math.pi)), "pitch")
    elif k == "stealth":                                # ninja: crouched creep, katanas sweep, head snaps to look
        g.move("body", f, (0, 0, -0.05 * H)); g.rotate("body", f, -12, "pitch")
        if mode == "idle":
            for b in arms:
                sd = -1 if info[b].get("side") == "L" else 1
                g.rotate(b, f, sd * 70 * max(0.0, S_(P2 * t)), "roll")
            for b in tops: g.rotate(b, f, 30 * (1 if S_(P2 * t) > 0.6 else (-1 if S_(P2 * t) < -0.6 else 0)), "yaw")
    elif k == "snap":                                   # crab: claws clack open/shut, scuttle
        for b in arms:
            sd = -1 if info[b].get("side") == "L" else 1
            g.rotate(b, f, 28 * max(0.0, S_(P2 * 3 * t + (0 if sd < 0 else 1.6))), "roll"); g.rotate(b, f, 20 * S_(P2 * 3 * t), "pitch")
        g.rotate("body", f, 6 * S_(P2 * 2 * t), "yaw")
    elif k == "stomp":                                  # chunky thing hammering the ground with a squash on landing
        a = abs(S_(P2 * t)); g.move("body", f, (0, 0, 0.07 * H * (a ** 0.6))); g.rotate("body", f, 6 * S_(P2 * t), "roll")
    elif k == "sway_slow":
        g.rotate("body", f, 5 * S_(P2 * t), "roll"); g.rotate("body", f, 4 * S_(P2 * t + 1), "yaw")

def build_char(code):
    ob, rig, roles, H = autorig(code)
    st = dict(style_of(code)); st["code"] = code; roles2, info = reclass(ob, rig, roles, st["kind"])
    mw, rw = make_walk_copy(ob, rig, code)
    g = Gait(rig, 96); idle_motion(g, st, info, H); a = g.write(code + "_Idle"); install(rig, a, 480)
    gw = Gait(rw, st["N"]); walk_motion(gw, st, info, H); a2 = gw.write(code + "_Walk")
    err = ground_lock(rw, a2, st["N"]) if st["kind"] in ("biped", "quad", "scuttle", "waddle", "wheel") and _legs(info) else None
    install(rw, a2, 480)
    rig["kind"] = st["kind"]; rw["kind"] = st["kind"]
    tab = {b: dict(role=i["role"], c=[round(x, 2) for x in i["c"]], e=[round(x, 2) for x in i["e"]]) for b, i in info.items()}
    return dict(code=code, kind=st["kind"], idle=st["idle"], roles=sorted({i["role"].split("_")[0] for i in info.values()}), nlegs=len(_legs(info)),
                narms=len(_by(info, "arm")), nwings=len(_by(info, "wing")), ground_err=err, table=tab)
