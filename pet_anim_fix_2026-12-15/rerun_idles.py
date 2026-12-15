import bpy, sys, types
W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
codes = sys.argv[sys.argv.index("--") + 1:]
wns = {}; exec(open(W + r"\walks.py").read(), wns)
m = types.ModuleType("walks_mod"); m.__dict__.update(wns); sys.modules["walks_mod"] = m
ins = {}; exec(open(W + r"\idles.py").read(), ins)
print("IDLE", ins["run"](codes))
bpy.ops.wm.save_mainfile()
