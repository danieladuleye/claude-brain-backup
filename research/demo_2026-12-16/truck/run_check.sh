B=C:/Users/Eriol/Apps/Blender/5.3.0/blender.exe; R=../../../tools/modelling/refboard.py; P="C:/Users/Eriol/claude-brain-backup/research/demo_2026-12-16/truck"
$B -b --factory-startup --python build.py -- truck.blend 2>&1 | grep -E "BUILT|Traceback|Error"
$B -b truck.blend --python $R -- setup --side crop_side.png --front crop_front.png --top crop_top.png --back crop_back.png --length 2.8 --save 2>&1 | grep -E "Traceback|Error"
$B -b truck.blend --python $R -- check --coll CAR --board refboard.json --out "$P/chk" 2>&1 | grep REFCHECK
