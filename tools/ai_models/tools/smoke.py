"""Smoke test every kit command on tests/. Usage: venv python smoke.py [name ...]   -> logs/smoke.json"""
import json, subprocess, sys, time, os
import numpy as np
from PIL import Image, ImageFilter
M = 'C:/Users/Eriol/AI Models'; PY = f'{M}/venv/Scripts/python.exe'; K = f'{M}/tools/kit.py'; T = f'{M}/tests'
if not os.path.exists(f'{T}/car_photo.jpg'):
    c = Image.open(f'{T}/car_render/ref/v1_shaded.png').convert('RGBA'); w, h = c.size; y, x = np.mgrid[0:h, 0:w]
    bg = np.stack([x / w * 200 + 30, y / h * 150 + 60, 180 - x / w * 90], -1) + np.random.default_rng(0).normal(0, 18, (h, w, 3))
    b = Image.fromarray(np.clip(bg, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)).convert('RGBA'); b.alpha_composite(c)
    b.convert('RGB').save(f'{T}/car_photo.jpg')
R = f'{T}/car_render/ref'
CASES = {
    'refprep': ['refprep', f'{T}/car_photo.jpg', '--out', f'{T}/out_refprep'],
    'depth': ['depth', f'{T}/car_photo.jpg', '--out', f'{T}/out_depth'],
    'segment': ['segment', f'{T}/car_photo.jpg', '--box', '60', '150', '460', '380', '--out', f'{T}/out_seg'],
    'sim_same': ['sim', f'{R}/v1_shaded.png', f'{R}/v1_shaded.png'],
    'sim_diff': ['sim', f'{R}/v0_shaded.png', f'{R}/v2_shaded.png'],
    'aesthetic': ['aesthetic', f'{T}/car_photo.jpg'],
    'rank': ['rank', f'{T}/car_photo.jpg', f'{T}/out_depth/depth.png', '--prompt', 'a stylized car'],
    'audio_aes': ['audio_aes', f'{T}/good_hit.wav', f'{T}/clipped_hit.wav'],
    'sound_match': ['sound_match', f'{T}/good_hit.wav', '--pos', 'a short punchy impact hit', '--neg', 'a person speaking'],
    'pose': ['pose', f'{T}/pose_clip.mp4', '--fps', '4', '--out', f'{T}/out_pose'],
    'normals': ['normals', f'{T}/car_photo.jpg', '--out', f'{T}/out_normals'],
    'blockout': ['blockout', f'{T}/car_photo.jpg', '--out', f'{T}/out_blockout', '--res', '192'],
    'stems': ['stems', f'{T}/good_hit.wav', '--out', f'{T}/out_stems'],
}
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
only = sys.argv[1:]; res = {}
rp = f'{M}/logs/smoke.json'; old = json.load(open(rp)) if os.path.exists(rp) else {}
env = dict(os.environ, PYTHONWARNINGS='ignore', PYTHONIOENCODING='utf-8')
for k, cmd in CASES.items():
    if only and k not in only:
        continue
    t = time.time(); p = subprocess.run([PY, K] + cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    lines = [l for l in (p.stdout + '\n' + p.stderr).splitlines() if l.strip() and 'it/s]' not in l and 'Warning' not in l and 'warn(' not in l]
    tail = ' | '.join(lines[-4:])[:500]
    res[k] = {'ok': p.returncode == 0, 's': round(time.time() - t), 'tail': tail}
    print(f"{'OK  ' if p.returncode == 0 else 'FAIL'} {k} ({res[k]['s']}s): {tail}", flush=True)
    old.update(res); json.dump(old, open(rp, 'w'), indent=1)
old.update(res); json.dump(old, open(rp, 'w'), indent=1)
