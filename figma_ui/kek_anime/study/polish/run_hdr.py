import sys;sys.path.insert(0,'polish'); from polish import *
import json
name=sys.argv[1]; par=json.loads(sys.argv[2]); mask=M['bref' if name=='Header_Blade' else 'shref']
runs=fit(mask,**par); P=B.flatten(segs(runs)); r=rast(P,mask.shape)
print(name,'anchors',len(segs(runs)),'corners',len(runs),'IoU',round(iou(r,mask),4),'wiggles',wiggles(runs))
np.save(f'polish/{name}.npy',np.array(segs(runs)),allow_pickle=True)
json.dump(dict(runs=[[c.tolist() for c in rr] for rr in runs]),open(f'polish/{name}_runs.json','w'))
