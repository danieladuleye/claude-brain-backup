import bpy,sys,runpy
sys.argv=['qa','--','--objects','Torso','Head','LegL','LegR','ArmR','ArmL','--profile','game']
runpy.run_path('C:/Users/Eriol/.claude/skills/blender-asset-qa/scripts/qa_check.py',run_name='__main__')
