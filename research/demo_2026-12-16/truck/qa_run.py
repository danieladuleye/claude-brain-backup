import bpy,sys,runpy
names=[o.name for o in bpy.data.collections['CAR'].objects]
sys.argv=['qa','--','--objects']+names+['--profile','game']
runpy.run_path('C:/Users/Eriol/.claude/skills/blender-asset-qa/scripts/qa_check.py',run_name='__main__')
