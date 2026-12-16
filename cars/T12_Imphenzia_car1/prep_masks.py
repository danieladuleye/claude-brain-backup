"""Cut the car silhouette out of the tutorial's orthographic frames (screen-recording of Blender: car on dark grid).
Calibration: side frame, wheel duplicate typed as 2.501 m = 454 px between wheel centres => 181.5 px/m.
Output: crop_side/front/top.png (RGBA, tight), masks_debug.png"""
import numpy as np, sys
from PIL import Image
from scipy import ndimage as ndi
R='ref/'
def mask_from(path,box,bgpts,thr=40,open_px=7,keep_box=None):
    im=np.array(Image.open(path).convert('RGB')).astype(int); x0,y0,x1,y1=box
    sub=im[y0:y1,x0:x1]
    bg=np.median(sub[-60:-8,20:300].reshape(-1,3),axis=0) if sub.shape[0]>550 or sub.shape[1]>1000 else np.median(np.concatenate([sub[2:12,2:12].reshape(-1,3),sub[-12:-2,2:12].reshape(-1,3)]),axis=0)
    d=np.abs(sub-bg).sum(2)
    fg=d>thr
    fg=ndi.binary_opening(fg,structure=np.ones((open_px,open_px)))
    lab,n=ndi.label(fg)
    if n==0: raise SystemExit('empty mask '+path)
    sizes=ndi.sum(fg,lab,range(1,n+1)); keep=lab==(1+int(np.argmax(sizes)))
    keep=ndi.binary_fill_holes(ndi.binary_closing(keep,structure=np.ones((5,5))))
    return keep,sub,bg
def save(name,keep,sub,rot=0):
    ys,xs=np.where(keep); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    rgba=np.zeros((y1-y0,x1-x0,4),np.uint8); rgba[...,:3]=sub[y0:y1,x0:x1]; rgba[...,3]=keep[y0:y1,x0:x1]*255
    img=Image.fromarray(rgba)
    if rot: img=img.rotate(rot,expand=True)   # PIL rotates counter-clockwise
    img.save(name); return (x1-x0,y1-y0,x0,y0)
out={}
# side: crop away N-panel, toolbar, text, operator panel
k,s,bg=mask_from(R+'full_235.png',(285,180,1450,600),None); k[:395-180,(1300-285):]=False; out['side']=save('crop_side.png',k,s)
# front: car 1 only (left of the three), crop between the cars
k2,s2,_=mask_from(R+'full_260.png',(640,405,975,695),None,open_px=3); out['front']=save('crop_front.png',k2,s2)
# top: car 1 (left); front points DOWN in the tutorial -> rotate 90 deg clockwise so the front points LEFT (refboard top convention)
k3,s3,_=mask_from(R+'full_261.png',(640,318,975,830),None,open_px=3); out['top']=save('crop_top.png',k3,s3,rot=-90)
print(out)
# debug sheet
ims=[Image.open(f'crop_{v}.png') for v in ('side','front','top')]
H=max(i.height for i in ims); W=sum(i.width for i in ims)+40
sheet=Image.new('RGB',(W,H),(30,30,36)); x=0
for i in ims:
    bgim=Image.new('RGB',i.size,(30,30,36)); bgim.paste(i,(0,0),i); sheet.paste(bgim,(x,0)); x+=i.width+20
sheet.save('masks_debug.png')
