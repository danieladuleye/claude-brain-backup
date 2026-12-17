import cv2,numpy as np,sys,json
D,S,out=sys.argv[1:4]
im=cv2.imread(D+'/ref_1920_hq.png');T=json.load(open(S+'/traced.json'))
col={'Header_Blade':(0,255,0),'Header_Shadow':(255,160,0),'Close_Splat':(0,255,255),'Main_Panel':(255,0,255),'Glimmer_L':(0,0,255),'Glimmer_M':(0,128,255),'Glimmer_R':(255,0,128)}
def draw(sc,x0,y0,x1,y1,names=None):
    c=cv2.resize(im[y0:y1,x0:x1],None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)
    for nm,(pts,) in T.items():
        if names and nm not in names:continue
        p=((np.array(pts)-[x0,y0]+0.5)*sc*16).astype(np.int32)
        cv2.polylines(c,[p],True,col[nm],1,cv2.LINE_AA,shift=4)
    return c
cv2.imwrite(out+'/shapes_overlay.png',draw(1,0,0,1920,979))
Z={'left_tip':(3,30,80,330,320),'spikes':(3,520,90,760,200),'right_hook':(3,820,80,1060,300),'splat':(3,1120,110,1310,290),'glimmers':(3,640,110,860,320),'panel_notch':(3,180,170,320,300),'panel_tr':(3,1150,170,1270,260),'bottom_edge':(2,200,160,760,290),'panel_br':(3,1180,860,1270,940),'shadow':(2,0,60,700,320)}
for k,(sc,*b) in Z.items():
    cv2.imwrite(out+f'/overlay_{k}.png',draw(sc,*b,names=['Header_Shadow'] if k=='shadow' else None))
