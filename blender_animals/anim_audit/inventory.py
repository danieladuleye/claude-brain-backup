import bpy, json, sys
out=[]
def colls(o): return [c.name for c in o.users_collection]
for o in bpy.data.objects:
    if o.type!='MESH': continue
    for m in o.modifiers:
        if m.type=='ARMATURE' and m.object:
            arm=m.object; ad=arm.animation_data; act=ad.action if ad else None
            out.append(dict(obj=o.name, arm=arm.name, act=act.name if act else None,
              rng=list(act.frame_range) if act else None, bones=len(arm.data.bones), colls=colls(o),
              verts=len(o.data.vertices), hide=o.hide_render, vis=o.visible_get(), strips=bool(ad and ad.nla_tracks)))
json.dump(out, open(sys.argv[-1],'w'), indent=0)
print("N", len(out))
