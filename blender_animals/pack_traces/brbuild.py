# brbuild.py - build one brainrot from its spec, the approved traced-pack-animal way:
#   bones by hand (SPEC.BONES) -> petlib.build_quadruped (whole-island owners, narrow-zone knee bisect, IK targets, level paws)
#   -> walk copy -> gaitlib.walk (gait phases, stance/fold, roll/sway, signature) -> idles.idle (acted key poses + breathing).
# usage in bridge: CODE = "X"; exec(open(brbuild.py).read())  -> result
import bpy, sys, types, math, json
from mathutils import Vector
K = r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts"; W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
PT = r"C:\Users\Eriol\claude-brain-backup\blender_animals\pack_traces"
exec(open(PT + r"\brlib.py").read())
exec(open(K + r"\petlib.py").read())
wns = {}; exec(open(W + r"\walks.py").read(), wns); gl_ = wns["gl"]
m_ = types.ModuleType("walks_mod"); m_.__dict__.update(wns); sys.modules["walks_mod"] = m_
ins = {}; exec(open(W + r"\idles.py").read(), ins)
SP = {"S": math.sin, "P2": 2 * math.pi, "gl": gl_, "ins": ins, "Vector": Vector, "math": math, "lift_legs": lift_legs, "kp": kp, "sys": sys, "add_joint": add_joint, "split_up": split_up, "pedal_legs": pedal_legs, "rigid_part": rigid_part}
exec(open(PT + r"\brainrots\%s.py" % CODE).read(), SP)
wipe(CODE)
ob = bpy.data.objects[CODE + "_Traced"]
B = {k: (Vector(h), Vector(t), p) for k, (h, t, p) in SP["BONES"].items()}
if SP["LEGS"]:
    rig = build_quadruped(ob, ob.name, CODE + "_Rig", B, SP["OWNER"], SP["CUTS"], legs=SP["LEGS"])
else:                                   # legless body plan: whole-island owners only, no knees / paws
    ob, rig, tl = build_rig(CODE, [(k, h, t, p) for k, (h, t, p) in B.items()], lambda i, c, mn, mx: SP["OWNER"](list(mn), list(mx)))
    rig["tally"] = str(tl)
    for up_, (sh_, cy_) in SP.get("KNEES", {}).items():   # FK knees without IK/level paws (legs whose own block reaches the ground)
        add_joint(ob, rig, up_, sh_, cy_)
PAWFIX = fix_paws(ob, SP["LEGS"]) if SP["LEGS"] else 0
rig["ground"] = 0.0
if SP.get("POST_RIG"): SP["POST_RIG"](ob, rig)
mw, rw = walk_copy(CODE)
for pb in rw.pose.bones:
    for c in pb.constraints:
        if hasattr(c, "target") and c.target == rig: c.target = rw
rw["ground"] = 0.0
wk = SP["WALK"]
a, werr = gl_.walk(rw, CODE + "_Walk", wk["N"], wk["phases"], extra=wk.get("sig"), **wk["kw"])
if wk.get("post"): wk["post"](rw, a)
idl = SP["IDLE"]
ierr = ins["idle"](rig, CODE + "_Idle", idl["N"], idl["keys"], breathe=idl.get("breathe", 1.2), period=idl.get("period", 60), extra=idl.get("extra"), lift=idl.get("lift"))
if wk.get("hover"): hover_root(rw, a, wk["N"], wk["hover"], gl_.fcurves_of)
if idl.get("hover"): hover_root(rig, bpy.data.actions[CODE + "_Idle"], idl["N"], idl["hover"], gl_.fcurves_of)
for r_, a_ in ((rig, CODE + "_Idle"), (rw, CODE + "_Walk")):
    act = bpy.data.actions[a_]; gl_.install(r_, act, 480)
result = dict(code=CODE, pawfix=PAWFIX, tally=rig.get("tally"), walk_err=round(werr, 4) if werr is not None else None, idle_err=ierr if not isinstance(ierr, float) else round(ierr, 4),
              seams=seam_report(CODE))
