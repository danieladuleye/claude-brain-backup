import sys
from PIL import Image,ImageFilter
ref=Image.open(sys.argv[1]).convert('RGB'); m=Image.open(sys.argv[2]).getchannel('A').resize(ref.size).point(lambda p:255 if p>128 else 0)
edge=m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3)); out=ref.copy(); out.paste(Image.new('RGB',ref.size,(255,0,0)),mask=edge); out.save(sys.argv[3])
