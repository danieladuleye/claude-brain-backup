#!/bin/bash
D=C:/Users/Eriol/claude-brain-backup/blender_animals/red_panda; B="C:/Program Files/Blender Foundation/Blender 4.5/blender.exe"; cd $D; rm -f cl_*.png
"$B" -b --factory-startup --python hcl.py -- $D/_turn.blend $D/cl 500 head RP2_Model Animalcat1 >/dev/null 2>&1
py -I -c "
from PIL import Image;import glob,os
fs=sorted(glob.glob('cl_*.png'));S=Image.new('RGB',(4*400,2*400))
for i,f in enumerate(fs): S.paste(Image.open(f).convert('RGB').resize((400,400)),((i%4)*400,(i//4)*400)); os.remove(f)
S.save('head_$1.png')"
