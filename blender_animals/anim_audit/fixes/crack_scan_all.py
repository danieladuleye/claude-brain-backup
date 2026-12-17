# blender -b file --python crack_scan_all.py -- out.json
import bpy, sys, json
exec(open("C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/cracklib.py").read())
def unex(lc):
    lc.exclude=False; lc.hide_viewport=False
    for c in lc.children: unex(c)
unex(bpy.context.view_layer.layer_collection)
out=[crack_scan(o) for o in anim_meshes()]
out.sort(key=lambda r:-r["crack"])
json.dump(out,open(sys.argv[sys.argv.index("--")+1],"w"),indent=1)
for r in out: print("CRK",r)
