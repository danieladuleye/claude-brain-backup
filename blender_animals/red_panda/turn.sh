#!/bin/bash
# turn.sh vN : turnaround of RP2 + cat into rp folder
D=C:/Users/Eriol/claude-brain-backup/blender_animals/red_panda; B="C:/Program Files/Blender Foundation/Blender 4.5/blender.exe"
"$B" -b --factory-startup --python ../sheep/turnaround.py -- $D/_turn.blend $D/turn_$1.png RP2_Model ${2:-Animalcat1} >/dev/null 2>&1
cd $D; py -I -c "
import json,os,sys
from PIL import Image
t=json.load(open('turn_$1.png.json'));n=6;rows=(len(t)+n-1)//n;S=Image.new('RGB',(n*330,rows*330))
for i,f in enumerate(t): S.paste(Image.open(f).convert('RGB').resize((330,330)),((i%n)*330,(i//n)*330)); os.remove(f)
S.save('turn_$1.png'); os.remove('turn_$1.png.json')"
