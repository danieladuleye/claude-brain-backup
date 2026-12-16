"""Score a VFX flipbook sheet with numbers (VFX deep dive, 2026-12-15). The builder does not grade itself.

  py -3.14 -I vfx_score.py SHEET.png --grid 4 [--rows 4] [--mode oneshot|loop] [--out DIR] [--additive]
Checks (gate):
  size_pow2        sheet is power-of-two square (classic Roblox flipbook rule; custom layouts are beta)
  grid_ok          grid <= 8x8 (stylized flipbooks rarely need more than 16 frames)
  border_clear     every cell's 2-px border has alpha < 0.02 (otherwise frames bleed into each other)
  peak_early       (oneshot) brightest frame within the first 25% of frames
  fade_out         (oneshot) last frame energy < 5% of peak (no popping)
  fade_in          first frame energy < 60% of peak, or rises within 2 frames (no hard pop-in)
  loop_seam        (loop) first vs last frame mean abs diff < 0.06
  reads_small      shape still reads at 64 px: alpha IoU of the 64-px-down-up peak frame vs full res >= 0.6
  overdraw         mean alpha coverage of the peak frame < 0.55 (big translucent quads are the main cost)
  dark_additive    (with --additive) no dark RGB in opaque areas (dark + additive = invisible)
Also reports energy per frame, colour count and a contact strip. Appends to ~/.claude/score_log.jsonl.
"""
import argparse, json, os, time
import numpy as np
from PIL import Image


def cells(im, cols, rows):
    a = np.asarray(im.convert('RGBA')).astype(np.float32) / 255
    h, w = a.shape[0] // rows, a.shape[1] // cols
    return [a[r * h:(r + 1) * h, c * w:(c + 1) * w] for r in range(rows) for c in range(cols)]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('sheet'); ap.add_argument('--grid', type=int, default=4); ap.add_argument('--rows', type=int)
    ap.add_argument('--frames', type=int, help='used frames if the last cells are empty'); ap.add_argument('--mode', default='oneshot')
    ap.add_argument('--out'); ap.add_argument('--additive', action='store_true')
    a = ap.parse_args(); rows = a.rows or a.grid
    im = Image.open(a.sheet); W, H = im.size
    fr = cells(im, a.grid, rows)[:a.frames or a.grid * rows]
    energy = np.array([float((f[..., 3] * f[..., :3].mean(-1)).mean()) for f in fr])
    alpha_cov = np.array([float(f[..., 3].mean()) for f in fr])
    pk = int(energy.argmax()); n = len(fr)
    chk = {}
    chk['size_pow2'] = W == H and (W & (W - 1)) == 0
    chk['grid_ok'] = a.grid <= 8 and rows <= 8
    border = max(float(max(f[:2, :, 3].max(), f[-2:, :, 3].max(), f[:, :2, 3].max(), f[:, -2:, 3].max())) for f in fr)
    chk['border_clear'] = border < 0.02
    if a.mode == 'oneshot':
        chk['peak_early'] = pk <= max(1, int(np.ceil(0.25 * n)))
        chk['fade_out'] = energy[-1] < 0.05 * energy.max()
        chk['fade_in'] = energy[0] < 0.6 * energy.max() or pk <= 1
    else:
        chk['loop_seam'] = float(np.abs(fr[0] - fr[-1]).mean()) < 0.06
    pa = fr[pk][..., 3]; h = pa.shape[0]
    small = np.asarray(Image.fromarray((pa * 255).astype(np.uint8)).resize((64, 64), Image.BILINEAR).resize((h, h), Image.BILINEAR)).astype(np.float32) / 255
    m1, m2 = pa > 0.3, small > 0.3
    reads = float((m1 & m2).sum() / max((m1 | m2).sum(), 1))
    chk['reads_small'] = reads >= 0.6
    chk['overdraw'] = alpha_cov[pk] < 0.55
    if a.additive:
        f = fr[pk]; opaque = f[..., 3] > 0.5
        chk['dark_additive'] = not (opaque.any() and f[..., :3].mean(-1)[opaque].mean() < 0.35)
    q = (np.asarray(im.convert('RGB')) // 32).reshape(-1, 3); colours = len(np.unique(q, axis=0))
    chk = {k: bool(v) for k, v in chk.items()}
    fails = [k for k, v in chk.items() if not v]
    res = {'pass': not fails, 'fail_checks': fails, 'checks': chk, 'frames': n, 'peak_frame': pk,
           'energy': [round(float(e), 4) for e in energy], 'peak_alpha_coverage': round(float(alpha_cov[pk]), 3),
           'reads_small_iou': round(reads, 3), 'max_border_alpha': round(border, 4), 'colour_bins': colours}
    out = a.out or os.path.splitext(a.sheet)[0] + '_score'
    os.makedirs(out, exist_ok=True)
    cw = fr[0].shape[1]
    strip = Image.new('RGB', (cw * n, cw), (25, 25, 25))
    for i, f in enumerate(fr):
        bg = np.full(f.shape[:2] + (3,), 0.1, np.float32); rgb = f[..., :3] * f[..., 3:4] + bg * (1 - f[..., 3:4])
        strip.paste(Image.fromarray((rgb * 255).astype(np.uint8)), (i * cw, 0))
    strip.resize((max(1, strip.width // 4), max(1, cw // 4))).save(os.path.join(out, 'strip.png'))
    json.dump(res, open(os.path.join(out, 'score.json'), 'w'), indent=1)
    with open(os.path.join(os.path.expanduser('~'), '.claude', 'score_log.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'t': time.time(), 'kind': 'vfx', 'out': os.path.abspath(out), 'pass': res['pass'],
                            'summary': {'fails': len(fails), 'peak_frame': pk, 'reads_small_iou': res['reads_small_iou']}}) + '\n')
    print(json.dumps({k: res[k] for k in ('pass', 'fail_checks', 'peak_frame', 'peak_alpha_coverage', 'reads_small_iou', 'max_border_alpha')}))


if __name__ == '__main__':
    main()
