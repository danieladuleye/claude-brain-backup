import json,os,sys
from PIL import Image
d=os.path.expanduser('~/claude-brain-backup/blender_animals/sheep'); name=sys.argv[1]; t=json.load(open(f'{d}/{name}.json'))
n=6; rows=(len(t)+n-1)//n; S=Image.new('RGB',(n*330,rows*330))
for i,f in enumerate(t): S.paste(Image.open(f).convert('RGB').resize((330,330)),((i%n)*330,(i//n)*330)); os.remove(f)
S.save(f'{d}/{name}')
