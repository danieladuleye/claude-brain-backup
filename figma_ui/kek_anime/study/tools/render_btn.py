# Approximate render of the Figma recipe in BUTTONS.md (green Equip Best, 197x58)
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,R=197,58,9; S=4; P=14
C=np.array([0x30,0xF8,0x3C],float)/255
def rr(w,h,r,inset=0):
    m=Image.new('L',((w+2*P)*S,(h+2*P)*S),0)
    ImageDraw.Draw(m).rounded_rectangle(((P+inset)*S,(P+inset)*S,(P+w-inset)*S-1,(P+h-inset)*S-1),(r-inset)*S,fill=255)
    return np.asarray(m.resize((w+2*P,h+2*P),Image.LANCZOS),float)/255
yy,xx=np.mgrid[0:H+2*P,0:W+2*P].astype(float); x=(xx-P)/W; y=(yy-P)/H
# L1 base colour; L2 white wash = colour-dodge hard split + overlay(-9deg) -> diagonal white/colour boundary
b=0.74-0.16*x                      # main boundary: near-horizontal, slight rise to the right
t=np.clip((y-b)/0.16,0,1)
sl=x-(0.935-0.20*y)                 # slash line from (0.935,0) down-left to (0.815,0.6)
right=np.clip(sl/0.025,0,1)*np.clip((y-0.10)/0.10,0,1)
t=np.maximum(t,right*0.92)
t=np.maximum(t,np.clip((y-b+0.25)/0.25,0,1)*0.30)   # soft pale-tint halo above the band
img=(1-t)[...,None]*1.0+t[...,None]*C
# L3 satin-inverted: soft light band along lower middle
band=np.exp(-((y-0.86)/0.10)**2)*np.exp(-((x-0.45)/0.30)**2)*t
img=img+(1-img)*band[...,None]*0.45
# L4 bevel-down emulation: darker bottom edge inner shadow + white top inner highlight
inner=rr(W,H,R,3); edge=np.clip(1-inner,0,1)
img=img*(1-0.10*edge*(y>0.7))[...,None]
# L5 corner glimmer: white triangle notch top-right
tri=((np.abs(sl+0.012)<0.010)&(y<0.62)).astype(float)
tri=np.asarray(Image.fromarray((tri*255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.6)),float)/255
img=img*(1-tri[...,None]*0.85)+tri[...,None]*0.85
fill=rr(W,H,R)
# outline (drop shadow spread) and magenta glow under everything
out=np.asarray(Image.fromarray((fill*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1)),float)/255
glow=np.asarray(Image.fromarray((fill*255).astype('uint8')).filter(ImageFilter.GaussianBlur(7)),float)/255
bg=np.ones((H+2*P,W+2*P,3))*np.array([0x2a,0x10,0x3c])/255
bg=bg*(1-glow[...,None]*0.5)+np.array([0x60,0x20,0x80])/255*glow[...,None]*0.5
bg=bg*(1-out[...,None])+np.array([0x1A,0x0A,0x22])/255*out[...,None]
comp=bg*(1-fill[...,None])+img*fill[...,None]
im=Image.fromarray((np.clip(comp,0,1)*255).astype('uint8'))
# text: white, dark stroke 3px, slight shadow
d=ImageDraw.Draw(im)
try: f=ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf',25)
except: f=ImageFont.load_default()
d.text((P+W/2,P+H/2-2),'Equip Best',font=f,anchor='mm',fill='white',stroke_width=3,stroke_fill=(16,8,20))
im.save('btn_render.png')
ref=Image.open('btn_final_equip.png').convert('RGB')
r4=im.resize((im.width*4,im.height*4),Image.LANCZOS)
cmp=Image.new('RGB',(ref.width+r4.width+20,max(ref.height,r4.height)),(40,40,40))
cmp.paste(ref,(0,0)); cmp.paste(r4,(ref.width+20,0)); cmp.save('btn_compare.png')
