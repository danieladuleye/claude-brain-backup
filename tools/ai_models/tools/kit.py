"""AI Models kit: one launcher for every trained model we keep on C:. Run with the kit's venv:
  & "C:/Users/Eriol/AI Models/venv/Scripts/python.exe" "C:/Users/Eriol/AI Models/tools/kit.py" <command> ...

MAKING (aids that change what we can build)
  refprep IMG [--out DIR] [--model isnet-general-use]   cut the subject out of a reference photo -> RGBA + mask + tight crop + aspect
  depth IMG [--out DIR]                                 relative depth map (Depth Anything V2) -> profiles, which parts stick out
  segment IMG --box x0 y0 x1 y1 [--out DIR]            SAM mask of one part of a photo (wheel, window, door) -> measure it
  blockout IMG [--out DIR] [--res 256]                  TripoSR single-image mesh -> PROPORTION GUIDE ONLY, rebuild clean on top
  normals IMG [--out DIR]                               Marigold normal map from a photo or painting (texturing, relief ideas)
  pose VIDEO_OR_IMG [--fps 12] [--out DIR]             ViTPose body keypoints per frame -> timing/poses for animation reference
  stems AUDIO [--out DIR]                               Demucs split into vocals/drums/bass/other (study how a sound is layered)
JUDGING (rank versions; a 1-2% gap is a tie; Daniel's verdict wins)
  sim A B                       DINOv2 cosine + DreamSim distance + LPIPS (A vs B; e.g. our render vs the reference photo)
  rank IMG... --prompt "..."    PickScore human-preference ranking for a brief
  aesthetic IMG...              Aesthetic Predictor v2.5 (1-10; >5.5 good, >6.5 strong) - NOT for 3D renders (r=0.15)
  audio_aes AUDIO...            Audiobox Aesthetics: production quality, enjoyment, complexity, usefulness (1-10)
  sound_match AUDIO --pos "a sword hitting metal" --neg "a sword whooshing in air"   CLAP paired-prompt match
"""
import argparse, json, os, sys, time
M = 'C:/Users/Eriol/AI Models'; W = f'{M}/weights/hf'
os.environ.setdefault('HF_HOME', f'{M}/weights/hf_cache'); os.environ.setdefault('TORCH_HOME', f'{M}/weights/torch')
os.environ.setdefault('U2NET_HOME', f'{M}/weights/u2net'); os.environ.setdefault('HF_HUB_DISABLE_TELEMETRY', '1')
import numpy as np
from PIL import Image


def dev():
    import torch
    return 'cuda' if torch.cuda.is_available() else 'cpu'


def outdir(a, img, tag):
    d = a.out or os.path.join(os.path.dirname(os.path.abspath(img)), f'{os.path.splitext(os.path.basename(img))[0]}_{tag}')
    os.makedirs(d, exist_ok=True); return d


def log(kind, data):
    with open(f'{M}/logs/kit_runs.jsonl', 'a', encoding='utf-8') as f:
        f.write(json.dumps({'t': time.time(), 'cmd': kind, **data}) + '\n')


# ---------------- making ----------------
def refprep(a):
    from rembg import remove, new_session
    im = Image.open(a.img).convert('RGB'); d = outdir(a, a.img, 'ref')
    cut = remove(im, session=new_session(a.model))
    al = np.asarray(cut)[..., 3]; ys, xs = np.nonzero(al > 127)
    box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    cut.save(f'{d}/cut.png'); Image.fromarray(((al > 127) * 255).astype(np.uint8)).save(f'{d}/mask.png'); cut.crop(box).save(f'{d}/crop.png')
    r = {'box': box, 'w': box[2] - box[0], 'h': box[3] - box[1], 'aspect_w_over_h': round((box[2] - box[0]) / (box[3] - box[1]), 4),
         'fill': round(float((al > 127).mean()), 3), 'out': d}
    json.dump(r, open(f'{d}/ref.json', 'w'), indent=1); print(json.dumps(r))


def depth(a):
    from transformers import pipeline
    p = pipeline('depth-estimation', model=f'{W}/depth-anything-v2-small', device=0 if dev() == 'cuda' else -1)
    d = outdir(a, a.img, 'depth'); r = p(Image.open(a.img).convert('RGB'))
    r['depth'].save(f'{d}/depth.png'); arr = np.asarray(r['depth']).astype(np.float32) / 255
    np.save(f'{d}/depth.npy', arr); print(json.dumps({'out': d, 'near_share': round(float((arr > 0.7).mean()), 3)}))


def segment(a):
    import torch
    from transformers import SamModel, SamProcessor
    m = SamModel.from_pretrained(f'{W}/sam-vit-base').to(dev()); pr = SamProcessor.from_pretrained(f'{W}/sam-vit-base')
    im = Image.open(a.img).convert('RGB'); inp = pr(im, input_boxes=[[a.box]], return_tensors='pt').to(dev())
    with torch.no_grad():
        o = m(**inp)
    masks = pr.image_processor.post_process_masks(o.pred_masks.cpu(), inp['original_sizes'].cpu(), inp['reshaped_input_sizes'].cpu())[0][0]
    i = int(o.iou_scores[0, 0].argmax()); mk = masks[i].numpy()
    d = outdir(a, a.img, 'seg'); Image.fromarray((mk * 255).astype(np.uint8)).save(f'{d}/mask.png')
    ys, xs = np.nonzero(mk)
    r = {'out': d, 'iou_pred': round(float(o.iou_scores[0, 0, i]), 3), 'area_px': int(mk.sum()),
         'bbox': [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1] if len(xs) else None}
    print(json.dumps(r))


def _fake_torchmcubes():
    import types, torch
    from skimage.measure import marching_cubes
    mod = types.ModuleType('torchmcubes')
    def mc(level, thr):
        v, f, _, _ = marching_cubes(level.detach().float().cpu().numpy(), thr)
        return torch.tensor(v[:, ::-1].copy(), dtype=torch.float32, device=level.device), torch.tensor(f[:, ::-1].copy().astype(np.int64), device=level.device)
    mod.marching_cubes = mc; sys.modules['torchmcubes'] = mod


def blockout(a):
    import torch
    sys.path.insert(0, f'{M}/repos/TripoSR'); _fake_torchmcubes()
    from tsr.system import TSR
    from rembg import remove, new_session
    from omegaconf import OmegaConf
    cfg = OmegaConf.load(f'{W}/triposr/config.yaml'); OmegaConf.resolve(cfg); m = TSR(cfg=cfg)
    ck = torch.load(f'{W}/triposr/model.ckpt', map_location='cpu', weights_only=True)
    def rename(k):  # checkpoint was saved with transformers 4.35 ViT names; transformers 5 renamed them
        for o, n in (('model.encoder.layer.', 'model.layers.'), ('.attention.attention.query', '.attention.q_proj'),
                     ('.attention.attention.key', '.attention.k_proj'), ('.attention.attention.value', '.attention.v_proj'),
                     ('.attention.output.dense', '.attention.o_proj'), ('.intermediate.dense', '.mlp.fc1'), ('.output.dense', '.mlp.fc2')):
            k = k.replace(o, n)
        return k
    m.load_state_dict({rename(k): v for k, v in ck.items()}, strict=True); m.renderer.set_chunk_size(8192); m.to(dev())
    im = remove(Image.open(a.img).convert('RGB'), session=new_session('isnet-general-use'))
    arr = np.asarray(im).astype(np.float32) / 255; al = arr[..., 3:4]; rgb = arr[..., :3] * al + 0.5 * (1 - al)
    ys, xs = np.nonzero(al[..., 0] > 0.5); s = max(np.ptp(xs), np.ptp(ys)) / 0.85; cx, cy = xs.mean(), ys.mean()
    sq = Image.fromarray((rgb * 255).astype(np.uint8)).crop((int(cx - s / 2), int(cy - s / 2), int(cx + s / 2), int(cy + s / 2))).resize((512, 512))
    with torch.no_grad():
        codes = m([sq], device=dev()); mesh = m.extract_mesh(codes, True, resolution=a.res)[0]
    d = outdir(a, a.img, 'blockout'); mesh.export(f'{d}/blockout.obj'); sq.save(f'{d}/input.png')
    print(json.dumps({'out': f'{d}/blockout.obj', 'verts': len(mesh.vertices), 'faces': len(mesh.faces), 'extents': [round(x, 3) for x in mesh.extents]}))


def normals(a):
    import torch, diffusers
    p = diffusers.MarigoldNormalsPipeline.from_pretrained(f'{W}/marigold-normals', variant='fp16', torch_dtype=torch.float16).to(dev())
    im = Image.open(a.img).convert('RGB'); r = p(im)
    vis = p.image_processor.visualize_normals(r.prediction); d = outdir(a, a.img, 'normals'); vis[0].save(f'{d}/normals.png')
    print(json.dumps({'out': f'{d}/normals.png'}))


def pose(a):
    import torch, cv2
    from transformers import AutoProcessor, RTDetrForObjectDetection, VitPoseForPoseEstimation
    dp = AutoProcessor.from_pretrained(f'{W}/rtdetr-person'); dm = RTDetrForObjectDetection.from_pretrained(f'{W}/rtdetr-person').to(dev())
    pp = AutoProcessor.from_pretrained(f'{W}/vitpose-base'); pm = VitPoseForPoseEstimation.from_pretrained(f'{W}/vitpose-base').to(dev())
    frames = []
    if a.src.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
        frames = [(0.0, Image.open(a.src).convert('RGB'))]
    else:
        cap = cv2.VideoCapture(a.src); fps = cap.get(cv2.CAP_PROP_FPS) or 30; step = max(1, round(fps / a.fps)); i = 0
        while True:
            ok, fr = cap.read()
            if not ok:
                break
            if i % step == 0:
                frames.append((i / fps, Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))))
            i += 1
    out = []
    for t, im in frames:
        with torch.no_grad():
            di = dp(images=im, return_tensors='pt').to(dev()); do = dm(**di)
            res = dp.post_process_object_detection(do, target_sizes=torch.tensor([(im.height, im.width)]), threshold=0.3)[0]
            bx = res['boxes'][res['labels'] == 0].cpu().numpy()
            if not len(bx):
                out.append({'t': round(t, 3), 'people': []}); continue
            bx[:, 2:] -= bx[:, :2]
            pi = pp(im, boxes=[bx], return_tensors='pt').to(dev()); po = pm(**pi)
            pr = pp.post_process_pose_estimation(po, boxes=[bx])[0]
        out.append({'t': round(t, 3), 'people': [{'kp': p['keypoints'].cpu().numpy().round(1).tolist(), 'score': p['scores'].cpu().numpy().round(3).tolist()} for p in pr]})
    d = outdir(a, a.src, 'pose'); json.dump({'joints': 'COCO-17', 'frames': out}, open(f'{d}/pose.json', 'w'))
    print(json.dumps({'out': f'{d}/pose.json', 'frames': len(out), 'with_person': sum(bool(f['people']) for f in out)}))


def stems(a):
    import subprocess
    d = outdir(a, a.src, 'stems')
    subprocess.run([sys.executable, '-m', 'demucs', '-o', d, a.src], check=True); print(json.dumps({'out': d}))


# ---------------- judging ----------------
def sim(a):
    import torch
    from transformers import AutoImageProcessor, AutoModel
    A, B = Image.open(a.a).convert('RGB'), Image.open(a.b).convert('RGB'); r = {}
    p = AutoImageProcessor.from_pretrained(f'{W}/dinov2-base'); m = AutoModel.from_pretrained(f'{W}/dinov2-base').to(dev())
    with torch.no_grad():
        e = m(**p(images=[A, B], return_tensors='pt').to(dev())).pooler_output
    r['dinov2_cos'] = round(float(torch.nn.functional.cosine_similarity(e[0:1], e[1:2])), 4)
    try:
        from dreamsim import dreamsim
        dm, pre = dreamsim(pretrained=True, device=dev(), cache_dir=f'{M}/weights/dreamsim')
        with torch.no_grad():
            r['dreamsim_dist'] = round(float(dm(pre(A).to(dev()), pre(B).to(dev()))), 4)
    except Exception as ex:
        r['dreamsim_err'] = str(ex)[:160]
    try:
        import lpips
        lp = lpips.LPIPS(net='alex', verbose=False).to(dev())
        t = lambda im: torch.tensor(np.asarray(im.resize((256, 256))), dtype=torch.float32).permute(2, 0, 1)[None].to(dev()) / 127.5 - 1
        with torch.no_grad():
            r['lpips'] = round(float(lp(t(A), t(B))), 4)
    except Exception as ex:
        r['lpips_err'] = str(ex)[:160]
    r['read'] = 'dinov2_cos higher = more alike (>0.9 near-same); dreamsim/lpips lower = more alike (dreamsim <0.2 close)'
    log('sim', {'a': a.a, 'b': a.b, **{k: v for k, v in r.items() if k != 'read'}}); print(json.dumps(r, indent=1))


def rank(a):
    import torch
    from transformers import AutoProcessor, AutoModel
    pr = AutoProcessor.from_pretrained(f'{W}/clip-h-processor'); m = AutoModel.from_pretrained(f'{W}/pickscore').eval().to(dev())
    ims = [Image.open(p).convert('RGB') for p in a.imgs]
    with torch.no_grad():
        emb = lambda o: o.pooler_output if hasattr(o, 'pooler_output') else o  # transformers 5 returns an output object
        ie = emb(m.get_image_features(**pr(images=ims, return_tensors='pt').to(dev()))); ie = ie / ie.norm(dim=-1, keepdim=True)
        te = emb(m.get_text_features(**pr(text=[a.prompt], padding=True, truncation=True, max_length=77, return_tensors='pt').to(dev()))); te = te / te.norm(dim=-1, keepdim=True)
        s = (m.logit_scale.exp() * te @ ie.T)[0].cpu().numpy()
    order = np.argsort(-s); print(json.dumps([{'img': a.imgs[i], 'pickscore': round(float(s[i]), 3)} for i in order], indent=1))


def aesthetic(a):
    import torch
    from aesthetic_predictor_v2_5 import convert_v2_5_from_siglip
    m, pre = convert_v2_5_from_siglip(low_cpu_mem_usage=True, trust_remote_code=True)
    m = m.to(torch.float16 if dev() == 'cuda' else torch.float32).to(dev()).eval(); out = []
    for p in a.imgs:
        px = pre(images=Image.open(p).convert('RGB'), return_tensors='pt').pixel_values.to(m.dtype).to(dev())
        with torch.no_grad():
            out.append({'img': p, 'aesthetic_v25': round(float(m(px).logits.squeeze().float()), 3)})
    print(json.dumps(out, indent=1))


def audio_aes(a):
    from audiobox_aesthetics.infer import initialize_predictor
    import torch, soundfile as sf
    def load(p):  # load ourselves (torchaudio now needs torchcodec + shared ffmpeg)
        y, sr = sf.read(p, dtype='float32', always_2d=True)
        return {'path': torch.from_numpy(y.T.copy()), 'sample_rate': sr}
    pr = initialize_predictor(); r = pr.forward([load(p) for p in a.files])
    print(json.dumps([{'file': p, **{k: round(float(v), 2) for k, v in x.items()}} for p, x in zip(a.files, r)], indent=1))
    print('CE=enjoyment CU=usefulness PC=complexity PQ=production quality (1-10). SFX scores are the least reliable (r~0.75).')


def sound_match(a):
    import torch, librosa
    from transformers import ClapModel, ClapProcessor
    m = ClapModel.from_pretrained(f'{W}/clap-htsat').to(dev()); pr = ClapProcessor.from_pretrained(f'{W}/clap-htsat')
    y, _ = librosa.load(a.file, sr=48000, mono=True)
    with torch.no_grad():
        i = pr(text=[a.pos, a.neg], audio=[y], sampling_rate=48000, return_tensors='pt', padding=True).to(dev())
        p = m(**i).logits_per_audio.softmax(-1)[0].cpu().numpy()
    print(json.dumps({'file': a.file, 'p_pos': round(float(p[0]), 3), 'p_neg': round(float(p[1]), 3), 'pos': a.pos, 'neg': a.neg}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = ap.add_subparsers(dest='cmd', required=True)
    s = sp.add_parser('refprep'); s.add_argument('img'); s.add_argument('--out'); s.add_argument('--model', default='isnet-general-use')
    for n in ('depth', 'normals'):
        s = sp.add_parser(n); s.add_argument('img'); s.add_argument('--out')
    s = sp.add_parser('segment'); s.add_argument('img'); s.add_argument('--box', nargs=4, type=int, required=True); s.add_argument('--out')
    s = sp.add_parser('blockout'); s.add_argument('img'); s.add_argument('--out'); s.add_argument('--res', type=int, default=256)
    s = sp.add_parser('pose'); s.add_argument('src'); s.add_argument('--fps', type=float, default=12); s.add_argument('--out')
    s = sp.add_parser('stems'); s.add_argument('src'); s.add_argument('--out')
    s = sp.add_parser('sim'); s.add_argument('a'); s.add_argument('b')
    s = sp.add_parser('rank'); s.add_argument('imgs', nargs='+'); s.add_argument('--prompt', required=True)
    s = sp.add_parser('aesthetic'); s.add_argument('imgs', nargs='+')
    s = sp.add_parser('audio_aes'); s.add_argument('files', nargs='+')
    s = sp.add_parser('sound_match'); s.add_argument('file'); s.add_argument('--pos', required=True); s.add_argument('--neg', required=True)
    a = ap.parse_args(); globals()[a.cmd](a)


if __name__ == '__main__':
    main()
