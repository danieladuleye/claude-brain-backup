# run_all.py - exec every fix_<CODE>.py in this folder inside the current Blender file (headless or live).
#   blender -b file.blend --python run_all.py [-- save_as.blend]
import bpy, glob, os, sys, json
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
allres = {}
for p in sorted(glob.glob(D + "fix_*.py")):
    G = {"__name__": "fix"}
    exec(open(p).read(), G)
    allres[os.path.basename(p)] = G.get("result")
    print("FIX", os.path.basename(p), json.dumps(G.get("result"))[:300])
result = allres
a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if a:
    bpy.ops.wm.save_as_mainfile(filepath=a[0])
