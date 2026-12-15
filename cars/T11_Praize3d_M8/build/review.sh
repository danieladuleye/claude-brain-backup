#!/bin/bash
# review.sh BLEND OUTPREFIX "obj1 obj2 ..."  -> OUTPREFIX_solid.png (one colour per object) + OUTPREFIX_wire.png, then QA json
BL=C:/Users/Eriol/Apps/Blender/5.3.0/blender.exe
S=C:/Users/Eriol/.claude/skills/blender-asset-qa/scripts
F="$1"; P="$2"; OBJ=$3
"$BL" -b "$F" -P $S/review_shots.py -- --objects $OBJ --out "${P}_solid.png" --views front right top three_quarter --mode random --res 640 2>&1 | tail -1
"$BL" -b "$F" -P $S/review_shots.py -- --objects $OBJ --out "${P}_wire.png" --views front right three_quarter --mode wire --res 640 2>&1 | tail -1
"$BL" -b "$F" -P $S/qa_check.py -- --objects $OBJ --profile render 2>&1 | sed -n '/^{/,$p' > "${P}_qa.json"
echo qa: $(wc -c < "${P}_qa.json") bytes
