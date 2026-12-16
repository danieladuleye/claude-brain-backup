"""Download the kit's model weights into C:/Users/Eriol/AI Models/weights/hf/<name>. Safe to re-run (skips finished ones).
Only safetensors/json/txt/model files are pulled (no pickled .bin when a safetensors copy exists).
"""
import os, sys, json, time
M = 'C:/Users/Eriol/AI Models'
os.environ['HF_HOME'] = f'{M}/weights/hf_cache'
from huggingface_hub import snapshot_download

MODELS = {
    # name: (repo, purpose, licence, allow patterns)
    'dinov2-base':        ('facebook/dinov2-base', 'image/3D-render similarity, part matching', 'Apache-2.0', None),
    'depth-anything-v2-small': ('depth-anything/Depth-Anything-V2-Small-hf', 'depth from a reference photo -> profiles, proportions, relief', 'Apache-2.0', None),
    'sam-vit-base':       ('facebook/sam-vit-base', 'click/box segmentation of reference photos into parts', 'Apache-2.0', None),
    'vitpose-base':       ('usyd-community/vitpose-base-simple', 'body keypoints from reference video -> animation timing/poses', 'Apache-2.0', None),
    'rtdetr-person':      ('PekingU/rtdetr_r50vd_coco_o365', 'person boxes for ViTPose', 'Apache-2.0', None),
    'pickscore':          ('yuvalkirstain/PickScore_v1', 'rank image versions by human preference (ranking only)', 'MIT', None),
    'clip-h-processor':   ('laion/CLIP-ViT-H-14-laion2B-s32B-b79K', 'processor for PickScore', 'MIT', ['*.json', '*.txt']),
    'clap-htsat':         ('laion/clap-htsat-unfused', 'sound vs text match (use paired opposite prompts)', 'Apache-2.0', None),
    'triposr':            ('stabilityai/TripoSR', 'single photo -> rough mesh for blockout proportions (never the final model)', 'MIT', None),
    'marigold-normals':   ('prs-eth/marigold-normals-v1-1', 'normal map from a photo/painting for texturing', 'Apache-2.0', None),
}

only = sys.argv[1:]
manifest_p = f'{M}/weights/manifest.json'
manifest = json.load(open(manifest_p)) if os.path.exists(manifest_p) else {}
for name, (repo, why, lic, allow) in MODELS.items():
    if only and name not in only:
        continue
    dst = f'{M}/weights/hf/{name}'
    t = time.time()
    try:
        snapshot_download(repo, local_dir=dst, allow_patterns=allow,
                          ignore_patterns=['*.onnx', '*.msgpack', '*.h5', '*.ot', 'flax_model*', 'tf_model*', 'openvino*', 'coreml*'])
        files = [os.path.join(dp, f) for dp, _, fs in os.walk(dst) for f in fs if '.cache' not in dp]
        size = sum(os.path.getsize(f) for f in files)
        manifest[name] = {'repo': repo, 'purpose': why, 'licence': lic, 'path': dst, 'size_mb': round(size / 1e6), 'got': time.strftime('%Y-%m-%d')}
        print(f'OK   {name:24} {size/1e6:8.0f} MB  {time.time()-t:5.0f}s', flush=True)
    except Exception as e:
        print(f'FAIL {name:24} {type(e).__name__}: {str(e)[:200]}', flush=True)
    json.dump(manifest, open(manifest_p, 'w'), indent=1)
print('WEIGHTS_DONE')
