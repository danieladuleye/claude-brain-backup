# for each named object: the 3 worst-stretched edges, their frame, and the vertex groups (bones) at both ends
import bpy, sys, numpy as np
scn=bpy.context.scene
names=sys.argv[sys.argv.index("--")+1:]
def W(o):
    dg=bpy.context.evaluated_depsgraph_get(); me=o.evaluated_get(dg).data; n=len(me.vertices)
    a=np.empty(n*3); me.vertices.foreach_get("co",a); return a.reshape(n,3)
for name in names:
    o=bpy.data.objects[name]; rig=[m.object for m in o.modifiers if m.type=='ARMATURE'][0]
    ad=rig.animation_data; act=ad.action or ad.nla_tracks[0].strips[0].action
    for t in ad.nla_tracks: t.mute=True
    ad.action=act
    if ad.action_slot is None: ad.action_slot=act.slots[0]
    rig.data.pose_position='REST'; scn.frame_set(0); R=W(o); rig.data.pose_position='POSE'
    e=np.array([tuple(x.vertices) for x in o.data.edges]); L0=np.linalg.norm(R[e[:,0]]-R[e[:,1]],axis=1); k=L0>0.005; e=e[k]; L0=L0[k]
    best=np.ones(len(e)); bf=np.zeros(len(e),int)
    for f in range(int(act.frame_range[0]),int(act.frame_range[1])+1,2):
        scn.frame_set(f); P=W(o); r=np.linalg.norm(P[e[:,0]]-P[e[:,1]],axis=1)/L0
        m=r>best; best[m]=r[m]; bf[m]=f
    gn={g.index:g.name for g in o.vertex_groups}
    def vg(v): 
        w=sorted([(g.weight,gn[g.group]) for g in o.data.vertices[v].groups if g.weight>0.01],reverse=True)
        return ",".join("%s:%.2f"%(n,x) for x,n in w[:3])
    idx=np.argsort(-best)[:4]
    print("WORST",name,act.name,[ (round(float(best[i]),2),int(bf[i]),vg(e[i][0]),vg(e[i][1])) for i in idx],flush=True)
