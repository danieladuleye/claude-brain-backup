"""2D art / GFX / thumbnail / icon judge with numbers, keep-best and a verdict bank (deep dives 02 + 09).

  py -3.14 -I art_judge.py score IMG [--ref REF] [--kind art|icon|thumb|pixel] [--track NAME]
  py -3.14 -I art_judge.py verdict IMG good|bad "reason"        # Daniel's call -> verdict bank (calibrates gates later)
  py -3.14 -I art_judge.py calibrate                            # which metrics separate his good from bad so far
Metrics (all cheap, no downloads):
  value_range     5-95 percentile luminance spread (flat art < 0.45 fails; AVA penalty "too dark / flat")
  value_groups    number of clear value bands after a squint blur (2-4 reads well; 1 = mush, >5 = noisy)
  subject_contrast luminance + warmth difference between the centre subject and the border (subject lighter/warmer reads best)
  read_small      edge structure kept when shrunk to 64 px (icons and thumbnails are seen tiny)
  palette         k-means colours carrying 90% of pixels, hue spread, mean saturation, oversaturation share (PickScore bias)
  busy            edge density (thumbnails: over-busy hides the subject)
  pixel           (kind=pixel) colour count, orphan pixels, mixed pixel sizes
  ref_*           (with --ref) SSIM on value, palette distance, colour histogram overlap
Keep-best: with --track NAME the score is compared with the best so far; a drop prints ROLLBACK and keeps the old best.
Gates are starting points; `calibrate` checks them against the verdict bank. Logs to ~/.claude/score_log.jsonl.
"""
import argparse, json, os, sys, time, shutil
import numpy as np
from PIL import Image, ImageFilter

HOME = os.path.join(os.path.expanduser('~'), '.claude', 'art_judge'); os.makedirs(HOME, exist_ok=True)
BANK = os.path.join(HOME, 'verdicts.jsonl')


def load(p, size=512):
    im = Image.open(p).convert('RGBA'); bg = Image.new('RGBA', im.size, (128, 128, 128, 255)); bg.alpha_composite(im)
    im = bg.convert('RGB'); im.thumbnail((size, size)); return im


def lum(a):
    return a[..., 0] * 0.2126 + a[..., 1] * 0.7152 + a[..., 2] * 0.0722


def kmeans(px, k=8, it=12, seed=0):
    rng = np.random.default_rng(seed); c = px[rng.choice(len(px), k, replace=False)]
    for _ in range(it):
        lab = ((px[:, None] - c[None]) ** 2).sum(-1).argmin(1)
        c = np.array([px[lab == i].mean(0) if (lab == i).any() else c[i] for i in range(k)])
    return c, np.bincount(lab, minlength=k) / len(px)


def edges(L):
    gx = np.abs(np.diff(L, axis=1))[:-1]; gy = np.abs(np.diff(L, axis=0))[:, :-1]; return np.hypot(gx, gy)


def metrics(p, kind):
    im = load(p); a = np.asarray(im).astype(np.float32) / 255; L = lum(a); m = {}
    lo, hi = np.percentile(L, [5, 95]); m['value_range'] = round(float(hi - lo), 3)
    sq = np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(max(im.size) / 60))).astype(np.float32) / 255
    h, _ = np.histogram(sq, 16, (0, 1)); h = h / h.sum()
    peaks = sum(1 for i in range(16) if h[i] > 0.04 and h[i] >= h[max(i - 1, 0)] and h[i] >= h[min(i + 1, 15)])
    m['value_groups'] = int(peaks)
    H, W = L.shape; cy, cx = slice(H // 4, 3 * H // 4), slice(W // 4, 3 * W // 4)
    border = np.ones_like(L, bool); border[cy, cx] = False
    warm = a[..., 0] - a[..., 2]
    m['subject_lum_minus_bg'] = round(float(L[cy, cx].mean() - L[border].mean()), 3)
    m['subject_warm_minus_bg'] = round(float(warm[cy, cx].mean() - warm[border].mean()), 3)
    e_full = edges(L)
    g = im.convert('L'); mid = np.asarray(g.resize((128, 128), Image.BOX)).astype(np.float32) / 255
    sm = np.asarray(g.resize((64, 64), Image.BOX).resize((128, 128), Image.BILINEAR)).astype(np.float32) / 255
    em = edges(np.asarray(Image.fromarray((mid * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1))).astype(np.float32) / 255); es = edges(sm)
    # how much of the 128-px shape structure survives at 64 px (big clear shapes ~1, fine detail/noise ~0)
    m['read_small'] = round(float(np.corrcoef(em.ravel(), es.ravel())[0, 1]), 3) if em.std() > 1e-4 and es.std() > 1e-4 else 0.0
    m['busy'] = round(float((e_full > 0.08).mean()), 3)
    px = a.reshape(-1, 3)[:: max(1, a.size // 3 // 40000)]
    c, w = kmeans(px, 10); order = np.argsort(-w); cum = np.cumsum(w[order])
    m['palette_n90'] = int(np.searchsorted(cum, 0.9) + 1)
    import colorsys
    hsv = np.array([colorsys.rgb_to_hsv(*x) for x in c]); sig = w > 0.03
    m['palette_hex'] = ['#%02x%02x%02x' % tuple((c[i] * 255).astype(int)) for i in order[:6]]
    hues = hsv[sig & (hsv[:, 1] > 0.2), 0]
    m['hue_spread_deg'] = round(float(np.degrees(np.abs(np.angle(np.exp(1j * 2 * np.pi * hues[:, None]) / np.exp(1j * 2 * np.pi * hues[None]))).max())) if len(hues) > 1 else 0.0, 1)
    full_hsv = np.asarray(im.convert('HSV')).astype(np.float32) / 255
    m['mean_sat'] = round(float(full_hsv[..., 1].mean()), 3); m['oversat_share'] = round(float((full_hsv[..., 1] > 0.92).mean()), 3)
    if kind == 'pixel':
        raw = np.asarray(Image.open(p).convert('RGB'))
        m['pixel_colours'] = int(len(np.unique(raw.reshape(-1, 3), axis=0)))
        same = np.zeros(raw.shape[:2], int)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            same += (np.roll(raw, (dy, dx), (0, 1)) == raw).all(-1)
        m['orphan_share'] = round(float((same == 0).mean()), 4)
    return m, a


def ref_metrics(a, ref):
    b = np.asarray(load(ref).resize((a.shape[1], a.shape[0]))).astype(np.float32) / 255
    La, Lb = lum(a), lum(b)
    mu1, mu2 = La.mean(), Lb.mean(); s1, s2 = La.var(), Lb.var(); s12 = ((La - mu1) * (Lb - mu2)).mean()
    C1, C2 = 0.01 ** 2, 0.03 ** 2
    ssim = ((2 * mu1 * mu2 + C1) * (2 * s12 + C2)) / ((mu1 ** 2 + mu2 ** 2 + C1) * (s1 + s2 + C2))
    ha = np.histogramdd(a.reshape(-1, 3), bins=8, range=[(0, 1)] * 3)[0].ravel(); hb = np.histogramdd(b.reshape(-1, 3), bins=8, range=[(0, 1)] * 3)[0].ravel()
    return {'ref_value_ssim': round(float(ssim), 3), 'ref_hist_overlap': round(float(np.minimum(ha / ha.sum(), hb / hb.sum()).sum()), 3),
            'ref_mean_rgb_diff': round(float(np.abs(a.mean((0, 1)) - b.mean((0, 1))).mean()), 3)}


def gate(m, kind):
    c = {'value_range': m['value_range'] >= 0.45, 'value_groups': 2 <= m['value_groups'] <= 5, 'not_oversaturated': m['oversat_share'] < 0.25}
    if kind in ('icon', 'thumb'):
        c['read_small'] = m['read_small'] >= 0.55
        c['subject_pops'] = abs(m['subject_lum_minus_bg']) >= 0.06 or m['subject_warm_minus_bg'] >= 0.05
    if kind == 'thumb':
        c['not_busy'] = m['busy'] < 0.30
    if kind == 'pixel':
        c['few_colours'] = m['pixel_colours'] <= 64; c['no_orphans'] = m['orphan_share'] < 0.01
    if 'ref_value_ssim' in m:
        c['matches_ref_values'] = m['ref_value_ssim'] >= 0.7; c['matches_ref_palette'] = m['ref_hist_overlap'] >= 0.6
    return {k: bool(v) for k, v in c.items()}


def composite(m, checks):
    return round(sum(checks.values()) / max(len(checks), 1) + 0.1 * m.get('ref_value_ssim', 0) + 0.05 * m.get('ref_hist_overlap', 0), 4)


def cmd_score(a):
    m, arr = metrics(a.img, a.kind)
    if a.ref:
        m.update(ref_metrics(arr, a.ref))
    if a.learned:  # trained scorers from the AI Models kit: they RANK versions, they never decide pass/fail
        import subprocess
        kit, vpy = 'C:/Users/Eriol/AI Models/tools/kit.py', 'C:/Users/Eriol/AI Models/venv/Scripts/python.exe'
        def run(*args):
            p = subprocess.run([vpy, kit, *args], capture_output=True, text=True, encoding='utf-8', errors='replace')
            s = p.stdout; i = s.find('[') if s.lstrip().startswith('[') else s.find('{')
            try:
                return json.loads(s[i:s.rfind(']' if s.lstrip().startswith('[') else '}') + 1])
            except Exception:
                return {'error': (p.stderr or s)[-200:]}
        aes = run('aesthetic', a.img)
        m['learned_aesthetic_v25'] = aes[0]['aesthetic_v25'] if isinstance(aes, list) else aes
        if a.ref:
            r = run('sim', a.img, a.ref); m['learned_dinov2_cos'] = r.get('dinov2_cos'); m['learned_dreamsim'] = r.get('dreamsim_dist')
    checks = gate(m, a.kind); m['checks'] = checks; m['fail_checks'] = [k for k, v in checks.items() if not v]
    m['pass'] = not m['fail_checks']; m['score'] = composite(m, checks)
    if a.track:
        d = os.path.join(HOME, 'tracks', a.track); os.makedirs(d, exist_ok=True); bp = os.path.join(d, 'best.json')
        best = json.load(open(bp)) if os.path.exists(bp) else None
        if best is None or m['score'] >= best['score']:
            shutil.copy(a.img, os.path.join(d, 'best' + os.path.splitext(a.img)[1])); json.dump({'score': m['score'], 'img': os.path.abspath(a.img)}, open(bp, 'w'))
            m['track'] = 'NEW BEST' if best else 'FIRST'
        else:
            m['track'] = f"ROLLBACK: {m['score']} < best {best['score']} ({best['img']})"
    with open(os.path.join(os.path.expanduser('~'), '.claude', 'score_log.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'t': time.time(), 'kind': 'art', 'out': os.path.abspath(a.img), 'pass': m['pass'],
                            'summary': {'score': m['score'], 'fails': len(m['fail_checks'])}}) + '\n')
    print(json.dumps(m, indent=1))


def cmd_verdict(a):
    m, _ = metrics(a.img, 'art')
    with open(BANK, 'a', encoding='utf-8') as f:
        f.write(json.dumps({'t': time.time(), 'img': os.path.abspath(a.img), 'verdict': a.verdict, 'reason': a.reason,
                            'metrics': {k: v for k, v in m.items() if isinstance(v, (int, float))}}) + '\n')
    print('saved verdict', a.verdict)


def cmd_calibrate(a):
    rows = [json.loads(l) for l in open(BANK, encoding='utf-8')] if os.path.exists(BANK) else []
    g = [r for r in rows if r['verdict'] == 'good']; b = [r for r in rows if r['verdict'] == 'bad']
    print(f'{len(g)} good, {len(b)} bad verdicts')
    if not g or not b:
        print('need at least one of each'); return
    for k in g[0]['metrics']:
        gv = np.array([r['metrics'].get(k, np.nan) for r in g]); bv = np.array([r['metrics'].get(k, np.nan) for r in b])
        sep = abs(np.nanmean(gv) - np.nanmean(bv)) / (np.nanstd(np.concatenate([gv, bv])) + 1e-9)
        print(f'{k:24} good {np.nanmean(gv):8.3f}  bad {np.nanmean(bv):8.3f}  separation {sep:.2f}')


def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    s = sp.add_parser('score'); s.add_argument('img'); s.add_argument('--ref'); s.add_argument('--kind', default='art'); s.add_argument('--track'); s.add_argument('--learned', action='store_true', help='add trained scorers (aesthetic v2.5, DINOv2/DreamSim vs --ref) from the AI Models kit')
    v = sp.add_parser('verdict'); v.add_argument('img'); v.add_argument('verdict', choices=['good', 'bad']); v.add_argument('reason', nargs='?', default='')
    sp.add_parser('calibrate')
    a = ap.parse_args(); {'score': cmd_score, 'verdict': cmd_verdict, 'calibrate': cmd_calibrate}[a.cmd](a)


if __name__ == '__main__':
    main()
