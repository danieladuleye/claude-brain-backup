# grab.py out.jpg t1 t2 ...  (mm:ss or h:mm:ss). env CROP=x,y,w,h (1080p coords) COLS=2 W=960
import subprocess,sys,os,io
from PIL import Image,ImageDraw,ImageFont
V=r'D:/Assets/05 Guides and Research/Blender Basics Videos/z-Xl9tGqH14/v.mp4'
out=sys.argv[1]; ts=sys.argv[2:]
crop=os.environ.get('CROP'); cols=int(os.environ.get('COLS','2')); W=int(os.environ.get('W','960'))
font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',26); ims=[]
for t in ts:
    s=sum(int(x)*60**k for k,x in enumerate(reversed(t.split(':'))))
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-i',V,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True,check=True).stdout
    im=Image.open(io.BytesIO(b)).convert('RGB')
    if crop: x,y,w,h=map(int,crop.split(',')); im=im.crop((x,y,x+w,y+h))
    im=im.resize((W,int(im.height*W/im.width)))
    d=ImageDraw.Draw(im); d.rectangle((0,0,90,32),fill='black'); d.text((5,2),t,font=font,fill='yellow'); ims.append(im)
cols=min(cols,len(ims)); rows=(len(ims)+cols-1)//cols; h=ims[0].height
S=Image.new('RGB',(W*cols,h*rows))
for i,im in enumerate(ims): S.paste(im,((i%cols)*W,(i//cols)*h))
S.save(out,quality=88)
