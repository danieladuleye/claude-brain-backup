import json
from PIL import Image,ImageDraw
S=[
{"name":"Header_Blade","fill":"#F2D8F5->#C04CE0->#7A1FB8 (L->R)","stroke":"#2A0A33","strokeWidth":0,
"points":[[62,102],[140,104],[188,108],[176,118],[260,127],[400,131],[560,142],[640,146],[628,138],[700,152],[860,160],[905,160],[935,155],[962,165],[945,172],[925,180],[915,180],[935,205],[965,240],[1000,284],[960,262],[900,250],[780,238],[640,244],[500,250],[360,250],[240,242],[200,252],[165,272],[120,298],[132,268],[115,250],[120,222],[100,210],[110,195],[88,160],[95,138]]},
{"name":"Header_Shadow","fill":"#1A0A20","stroke":None,"strokeWidth":0,"opacity":0.6,
"points":[[45,105],[62,102],[95,138],[88,160],[110,195],[100,210],[120,222],[115,250],[132,268],[120,298],[105,290],[95,240],[80,200],[70,150]]},
{"name":"Close_Splat","fill":"#E8163C","stroke":"#FFFFFF","strokeWidth":3,
"points":[[1160,212],[1195,196],[1205,165],[1225,180],[1245,150],[1250,178],[1275,185],[1262,210],[1278,240],[1250,236],[1240,262],[1222,245],[1195,256],[1200,232],[1170,230]]},
{"name":"Main_Panel","fill":"#0F0714","stroke":"#FFFFFF","strokeWidth":4,
"points":[[215,262],[925,198],[1245,198],[1245,915],[215,915]]},
{"name":"Glimmer_L","fill":"#FFFFFF","stroke":None,"strokeWidth":0,
"points":[[715,290],[790,135],[800,138],[728,292]]},
{"name":"Glimmer_M","fill":"#FFFFFF","stroke":None,"strokeWidth":0,
"points":[[745,240],[808,130],[814,132],[752,242]]},
{"name":"Glimmer_R","fill":"#FFFFFF","stroke":None,"strokeWidth":0,
"points":[[815,262],[836,150],[840,151],[820,263]]},
]
for s in S: s["svg"]="M"+" L".join(f"{x},{y}" for x,y in s["points"])+" Z"
json.dump(S,open('shapes.json','w'),indent=1)
im=Image.open('ref_1920.png').convert('RGBA');ov=Image.new('RGBA',im.size);D=ImageDraw.Draw(ov)
for s in S:
    D.line(s["points"]+[s["points"][0]],fill=(0,255,0,255),width=2)
    for p in s["points"]: D.ellipse([p[0]-3,p[1]-3,p[0]+3,p[1]+3],fill=(255,255,0,255))
Image.alpha_composite(im,ov).save('shapes_overlay.png')
Image.alpha_composite(im,ov).crop((0,80,1300,340)).save('ov_hdr.png')
