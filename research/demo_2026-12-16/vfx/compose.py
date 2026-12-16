import numpy as np
from PIL import Image
G=4; F=256
def frames(n):
    a=np.asarray(Image.open(f'vfx/{n}.png').convert('RGBA')).astype(np.float32)/255
    inten=a[...,3]*a[...,:3].mean(-1) if a[...,3].min()<0.99 else a[...,:3].mean(-1)
    return [inten[(i//G)*F:(i//G+1)*F,(i%G)*F:(i%G+1)*F] for i in range(G*G)]
L={n:frames(n) for n in ('core','glow','ring','sparks','slash')}
# (layer, tint rgb, gain, frame delay)
rec=[('glow',(1.0,0.35,0.05),1.0,0),('ring',(1.0,0.75,0.2),1.2,0),('slash',(1.0,0.9,0.7),1.6,1),('sparks',(1.0,0.8,0.3),1.8,0),('core',(1.0,0.97,0.85),1.5,0)]
out=[]
for f in range(16):
    acc=np.zeros((F,F,3),np.float32)
    for n,tint,gain,d in rec:
        k=f-d
        if 0<=k<16: acc+=L[n][k][...,None]*np.array(tint)*gain
    out.append(np.clip(acc,0,1))
sheet=np.zeros((G*F,G*F,4),np.uint8)
for i,fr in enumerate(out):
    a=fr.max(-1,keepdims=True)  # alpha from brightness, rgb straight
    rgb=np.where(a>0,fr/np.maximum(a,1e-6),0)
    cell=np.concatenate([rgb,a],-1)
    sheet[(i//G)*F:(i//G+1)*F,(i%G)*F:(i%G+1)*F]=(cell*255).astype(np.uint8)
Image.fromarray(sheet).save('impact_fx.png')
# preview gifs: additive over a dark scene gradient
bg=np.zeros((F,F,3),np.float32); yy=np.linspace(0,1,F)[:,None,None]; bg+=np.array([0.10,0.12,0.2])*(1-yy)+np.array([0.05,0.05,0.08])*yy
pv=[Image.fromarray((np.clip(bg+fr,0,1)*255).astype(np.uint8)).resize((512,512),Image.LANCZOS) for fr in out]
pv=pv+[pv[-1]]*4
pv[0].save('impact_fx_preview.gif',save_all=True,append_images=pv[1:],duration=55,loop=0)
rowimgs=[pv[i].resize((256,256)) for i in range(0,16,2)]
s=Image.new('RGB',(256*8,256)); [s.paste(im,(256*i,0)) for i,im in enumerate(rowimgs)]; s.save('impact_fx_frames.png')
print('done')
