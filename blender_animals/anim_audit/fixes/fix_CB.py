# fix_CB.py - capybara vs crab. The crab (Crab_Trace: CB_Rig.001 / CB_Rig_Walk.001) owned the actions CB_Idle/CB_Walk,
# leaving the capybara rigs with empty NLA strips. Crab actions are renamed CRB_Idle/CRB_Walk (still on the crab),
# the capybara gets its own trot as CB_Walk (gaitlib walk, rigid knees, ground z=0).
# NOTE: walks.crab()/idles CB in walk_fix still target the names "CB_Walk"/"CB_Idle"; re-running them would hit the
# capybara's action name again - rename there too before re-running.
import bpy
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
exec(open(D + "riglib.py").read()); exec(open(D + "kneelib.py").read())
result = []
for rn, new in (("CB_Rig.001", "CRB_Idle"), ("CB_Rig_Walk.001", "CRB_Walk")):
    r = bpy.data.objects.get(rn); a = r and action_of(r)
    if a and a.name != new:
        if new in bpy.data.actions: bpy.data.actions[new].name = new + "_prev"
        old = a.name; a.name = new; result.append(dict(crab_rig=rn, renamed=old + "->" + new))
result += rigid_legs(["CB_Traced_Walk"])
rig = bpy.data.objects.get("CB_Rig_Walk")
if rig and not action_of(rig):
    gl = gaitlib(); rig["ground"] = 0.0
    TROT = {"fleg_L": 0.0, "bleg_R": 0.0, "fleg_R": 0.5, "bleg_L": 0.5}
    def capy(g, f, t):
        import math
        g.rotate("head", f, 2.5 * math.sin(2 * math.pi * 2 * t - 0.6), "pitch")
        for e, s in (("ear_L", 1), ("ear_R", -1)):
            g.rotate(e, f, 6 * max(0.0, math.sin(2 * math.pi * (t - 0.3 * (s > 0)))) ** 4, "roll")
    a, err = gl.walk(rig, "CB_Walk", 24, TROT, amp=16, fold=(45, 40), stance=0.58, roll=2, sway=2, pitch=1,
                     neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0, extra=capy)
    result.append(dict(capybara_walk=a.name if a else None, ground_err=round(err, 4)))
