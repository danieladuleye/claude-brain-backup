import bpy, sys, json
a = sys.argv[sys.argv.index("--") + 1:]
for i in bpy.data.images:
    if i.filepath.startswith("//studio_export"): i.filepath = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer" + i.filepath[1:]; i.reload()
G = {"CODE": a[0], "SRC": a[1], "COLL": a[2], "ROW_Y": float(a[3]), "__name__": "x"}
for s in a[5:]: exec(open(s).read(), G)
print("RESULT", json.dumps(G.get("result"), default=str))
bpy.ops.wm.save_as_mainfile(filepath=a[4])
