import numpy as np, json
from PIL import Image
from scipy import ndimage as ndi
b=json.load(open('refboard.json'))['views']
for v in ('side','front'):
    ref=np.asarray(Image.open(f'crop_{v}.png').convert('RGBA'))[...,3]>128
    mo=np.asarray(Image.open(f'chk/{v}_model.png').convert('RGBA')); m=(mo[...,3]>128) if mo[...,3].min()<128 else (mo[...,:3].max(-1)>128)
    if m.shape!=ref.shape: m=np.asarray(Image.fromarray(m.astype(np.uint8)*255).resize(ref.shape[::-1]))>128
    wm=b[v]['w_m']; hm=b[v]['h_m']; sx=wm/ref.shape[1]; sy=hm/ref.shape[0]
    for name,d in (('MISSING',ref&~m),('EXTRA',m&~ref)):
        lab,n=ndi.label(ndi.binary_opening(d,iterations=2)); sizes=ndi.sum(d,lab,range(1,n+1))
        for i in np.argsort(sizes)[::-1][:5]:
            ys,xs=np.nonzero(lab==i+1); print(v,name,int(sizes[i]),'x %.2f..%.2f  z %.2f..%.2f m'%(xs.min()*sx,xs.max()*sx,hm-ys.max()*sy,hm-ys.min()*sy))
