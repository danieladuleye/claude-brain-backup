# fix_CR.py - idempotent; exec inside a Blender file containing the animal. sets result.
import bpy
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
OBJS = "CR_Traced,CR_Traced_Walk".split(",")
result = []

# rigid knees/hocks/elbows: no 50/50 stretch ring (kneelib)
exec(open(D + "kneelib.py").read())
result += rigid_legs(OBJS)

# idle loop: last frame = first frame
exec(open(D + "looplib.py").read())
result.append(close_loop("CR_Idle"))
