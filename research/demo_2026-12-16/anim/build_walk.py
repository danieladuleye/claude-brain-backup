import bpy, math, sys
from mathutils import Vector
argv = sys.argv[sys.argv.index('--')+1:]
OUT = argv[0]; STRIDE = float(argv[1]) if len(argv) > 1 else 0.6; SLIDE_BUG = float(argv[2]) if len(argv) > 2 else 0.0
FPS=24; T=1.0; N=24; L1=L2=0.5; H=1.0; HW=0.92; V=STRIDE/(0.6*T)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=N+1
arm=bpy.data.armatures.new('Rig'); rig=bpy.data.objects.new('Rig',arm); sc.collection.objects.link(rig)
bpy.context.view_layer.objects.active=rig; bpy.ops.object.mode_set(mode='EDIT')
def eb(name,head,tail,parent=None):
    b=arm.edit_bones.new(name); b.head=head; b.tail=tail
    if parent: b.parent=arm.edit_bones[parent]
    return b
eb('root',(0,0,0),(0,0,0.1))
eb('torso',(0,0,H),(0,0,H+0.5),'root')
eb('head',(0,0,H+0.5),(0,0,H+0.75),'torso')
for s,x in (('L',0.12),('R',-0.12)):
    eb('thigh.'+s,(x,0,H),(x,0,H-L1),'root'); eb('shin.'+s,(x,0,H-L1),(x,0,H-L1-L2),'thigh.'+s)
    eb('foot.'+s,(x,0,H-L1-L2),(x,0.2,H-L1-L2),'shin.'+s)
    eb('arm.'+s,(x*2,0,H+0.45),(x*2,0,H+0.45-0.5),'torso')
bpy.ops.object.mode_set(mode='OBJECT')
def box(name,bone,center,size):
    bpy.ops.mesh.primitive_cube_add(size=1,location=center); o=bpy.context.object; o.name=name; o.scale=size
    bpy.ops.object.transform_apply(scale=True); o.parent=rig; o.parent_type='BONE'; o.parent_bone=bone
    from mathutils import Matrix
    bb=arm.bones[bone]; o.matrix_parent_inverse=(rig.matrix_world@bb.matrix_local@Matrix.Translation((0,bb.length,0))).inverted()
    return o
meshes=[box('Torso','torso',(0,0,H+0.25),(0.4,0.22,0.5)),box('Head','head',(0,0,H+0.62),(0.24,0.24,0.24))]
for s,x in (('L',0.12),('R',-0.12)):
    meshes+= [box('Thigh'+s,'thigh.'+s,(x,0,H-L1/2),(0.14,0.14,L1)),box('Shin'+s,'shin.'+s,(x,0,H-L1-(L2-0.08)/2),(0.12,0.12,L2-0.08)),
              box('Foot'+s,'foot.'+s,(x,0.07,0.04),(0.12,0.3,0.08)),box('Arm'+s,'arm.'+s,(x*2,0,H+0.2),(0.1,0.1,0.5))]
# Foot bone tail height 0: sole of foot box (centre 0.04, half 0.04) sits at z=0 when ankle z=0.
def herm(p0,p1,m0,m1,s):
    return (2*s**3-3*s**2+1)*p0+(s**3-2*s**2+s)*m0+(-2*s**3+3*s**2)*p1+(s**3-2*s**2+s)*0+(s**3-s**2)*m1
def foot_target(u):
    d=STRIDE
    if u<0.6: return d/2-d*(u/0.6), 0.0
    s=(u-0.6)/0.4; m=-V*0.4*T
    return herm(-d/2,d/2,m,m,s), 0.10*math.sin(math.pi*s)**2
def ik(fy,fz):
    dz=HW-fz; D=min(math.hypot(fy,dz),L1+L2-1e-4); base=math.atan2(fy,dz)
    a=math.acos((L1*L1+D*D-L2*L2)/(2*L1*D)); b=math.acos((L2*L2+D*D-L1*L1)/(2*L2*D))
    return base+a, base-b
act_pb=rig.pose.bones
for pb in act_pb: pb.rotation_mode='XYZ'
for f in range(1,N+2):
    t=(f-1)/N
    for s,ph in (('L',0.0),('R',0.5)):
        u=(t+ph)%1.0; fy,fz=foot_target(u); fy+=SLIDE_BUG*math.sin(2*math.pi*t)
        t1,t2=ik(fy,fz)
        act_pb['thigh.'+s].rotation_euler.x=t1; act_pb['shin.'+s].rotation_euler.x=t2-t1; act_pb['foot.'+s].rotation_euler.x=-t2
        act_pb['arm.'+s].rotation_euler.x=(0.5 if s=='L' else -0.5)*math.sin(2*math.pi*(t+ph)+math.pi)
        for n in ('thigh.','shin.','foot.','arm.'): act_pb[n+s].keyframe_insert('rotation_euler',frame=f)
    act_pb['root'].location.y=HW-H; act_pb['root'].keyframe_insert('location',frame=f)
    act_pb['torso'].rotation_euler.z=0.06*math.sin(2*math.pi*t); act_pb['head'].rotation_euler.z=-0.06*math.sin(2*math.pi*t)
    for n in ('torso','head'): act_pb[n].keyframe_insert('rotation_euler',frame=f)
for fc in rig.animation_data.action.fcurves if hasattr(rig.animation_data.action,'fcurves') else []: pass
rig.animation_data.action.name='Walk'
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('BUILT',OUT,'speed',V)
