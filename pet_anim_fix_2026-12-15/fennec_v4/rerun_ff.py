import bpy, sys, types
W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
for r in ("FF_Rig", "FF_Rig_Walk"): bpy.data.objects[r]["ground"] = 0.0
wns = {}; exec(open(W + r"\walks.py").read(), wns)
m = types.ModuleType("walks_mod"); m.__dict__.update(wns); sys.modules["walks_mod"] = m
ins = {}; exec(open(W + r"\idles.py").read(), ins)
print("IDLE", ins["run"](["FF"]))
print("NLA", [(t.name, [s.action.name for s in t.strips]) for t in bpy.data.objects["FF_Rig"].animation_data.nla_tracks])
bpy.ops.wm.save_mainfile()
