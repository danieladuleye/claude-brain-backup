# overlay.py ref.png cand.png out.png : candidate silhouette edge (red) drawn over reference; workbench bg is grey -> mask by difference from corner colour
import sys
from PIL import Image,ImageChops,ImageFilter,ImageOps
ref=Image.open(sys.argv[1]).convert('RGB'); c=Image.open(sys.argv[2]).convert('RGB').resize(ref.size)
bg=c.getpixel((2,2)); diff=ImageChops.difference(c,Image.new('RGB',c.size,bg)).convert('L').point(lambda p:255 if p>12 else 0)
edge=diff.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3))
out=Image.blend(ref,c,0.35); red=Image.new('RGB',ref.size,(255,0,0)); out.paste(red,mask=edge); out.save(sys.argv[3])
