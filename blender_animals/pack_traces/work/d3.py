import bpy
r=bpy.data.objects["PB_Rig"]; bpy.context.scene.frame_set(90)
for n in ("ik_fleg_L","paw_fleg_L","fshin_L"):
    pb=r.pose.bones[n]; print("D3",n,[round(x,2) for x in pb.rotation_euler],[ (c.type,c.subtarget,c.mute) for c in pb.constraints], [round(x,2) for x in (r.matrix_world@pb.matrix).to_euler()])
