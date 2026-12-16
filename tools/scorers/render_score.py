"""Score a candidate 3D model against a reference from fixed views. The builder must not grade itself; this does.

Full run (renders with Blender headless, then scores):
  py -3.14 -I render_score.py --ref REF --cand CAND --out DIR [--views 8 --top --fit-scale --align ground]
Score an existing render folder (from render_pair.py):
  py -3.14 -I render_score.py --score-only DIR
Score two images (e.g. a tutorial frame vs my render from the tutor's camera):
  py -3.14 -I render_score.py --img-ref a.png --img-cand b.png --out DIR [--bg auto|#rrggbb]

Writes DIR/score.json and DIR/diff_sheet.png (per view: ref | cand | XOR diff where red = only in ref (missing),
blue = only in cand (extra), and a normal-error heat map). Metrics per view and the mean:
  sil_iou      silhouette intersection over union (1.0 = identical outline)
  normal_deg   mean angle between view-space normals where both models cover the pixel (lower = same surface shape)
  shaded_diff  mean absolute shaded-colour difference in the overlap, 0..1 (materials and colours)
  edge_f1      F1 of silhouette+crease edges within 2 px (catches missing panel lines and creases)
  dreamsim     perceptual distance (lower = more alike), only if the dreamsim package is installed
Gate (default): pass = mean sil_iou >= 0.90, worst view sil_iou >= 0.80, mean edge_f1 >= 0.85, mean normal_deg <= 15.
Tune with --gate-iou / --gate-worst / --gate-edge / --gate-normal. For a "1:1" claim use --gate-iou 0.97 --gate-worst 0.95 --gate-edge 0.93.
Tested 2026-12-15: identical = IoU 1.000; a 2x-narrower top block only = IoU 0.990 / edgeF1 0.935 (so silhouette IoU
alone is lenient on small parts; watch edge_f1 and the worst view); missing wheel + 20% shorter body = IoU 0.846, FAIL. Report the numbers, never "looks right".
"""
import argparse, json, os, subprocess, sys, glob
import numpy as np
from PIL import Image, ImageDraw

BLENDER = os.environ.get('BLENDER_EXE', r'C:/Users/Eriol/Apps/Blender/5.3.0/blender.exe')
HERE = os.path.dirname(os.path.abspath(__file__))


def load_rgba(p):
    return np.asarray(Image.open(p).convert('RGBA')).astype(np.float32) / 255.0


def mask_from_bg(img, bg):
    rgb = img[..., :3]
    if bg == 'auto':
        border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
        bgc = np.median(border, axis=0)
    else:
        h = bg.lstrip('#'); bgc = np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)]) / 255.0
    return np.linalg.norm(rgb - bgc, axis=-1) > 0.08


def edges(mask, shaded=None):
    m = mask.astype(np.uint8)
    e = np.zeros_like(m, bool)
    e[1:, :] |= m[1:, :] != m[:-1, :]; e[:, 1:] |= m[:, 1:] != m[:, :-1]
    if shaded is not None:
        g = shaded[..., :3].mean(-1)
        gy = np.abs(np.diff(g, axis=0, prepend=g[:1])); gx = np.abs(np.diff(g, axis=1, prepend=g[:, :1]))
        e |= ((gx + gy) > 0.12) & mask
    return e


def dilate(m, r):
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out


def edge_f1(ea, eb, r=2):
    if ea.sum() == 0 or eb.sum() == 0:
        return 0.0
    p = (eb & dilate(ea, r)).sum() / eb.sum(); rc = (ea & dilate(eb, r)).sum() / ea.sum()
    return float(2 * p * rc / max(p + rc, 1e-9))


KIT = 'C:/Users/Eriol/AI Models'
_ds = None
def dreamsim_dist(pa, pb):
    global _ds
    try:
        if _ds is None:
            import torch
            from dreamsim import dreamsim
            dev = 'cuda' if torch.cuda.is_available() else 'cpu'
            m, pre = dreamsim(pretrained=True, device=dev, cache_dir=KIT + '/weights/dreamsim'); _ds = (m, pre, dev, torch)
        m, pre, dev, torch = _ds
        def prep(p):
            im = Image.open(p).convert('RGBA'); bg = Image.new('RGBA', im.size, (128, 128, 128, 255))
            return pre(Image.alpha_composite(bg, im).convert('RGB')).to(dev)
        with torch.no_grad():
            return float(m(prep(pa), prep(pb)).item())
    except Exception:
        return None


def score_pair(ref_sh, cand_sh, ref_n=None, cand_n=None, ref_mask=None, cand_mask=None):
    a = load_rgba(ref_sh); b = load_rgba(cand_sh)
    ma = ref_mask if ref_mask is not None else a[..., 3] > 0.5
    mb = cand_mask if cand_mask is not None else b[..., 3] > 0.5
    inter = ma & mb; union = ma | mb
    r = {'sil_iou': float(inter.sum() / max(union.sum(), 1)),
         'ref_px': int(ma.sum()), 'cand_px': int(mb.sum()),
         'missing_px': int((ma & ~mb).sum()), 'extra_px': int((mb & ~ma).sum())}
    r['shaded_diff'] = float(np.abs(a[..., :3] - b[..., :3])[inter].mean()) if inter.any() else 1.0
    r['edge_f1'] = edge_f1(edges(ma, a), edges(mb, b))
    heat = None
    if ref_n and cand_n:
        na = load_rgba(ref_n)[..., :3] * 2 - 1; nb = load_rgba(cand_n)[..., :3] * 2 - 1
        na /= np.linalg.norm(na, axis=-1, keepdims=True) + 1e-9; nb /= np.linalg.norm(nb, axis=-1, keepdims=True) + 1e-9
        ang = np.degrees(np.arccos(np.clip((na * nb).sum(-1), -1, 1)))
        r['normal_deg'] = float(ang[inter].mean()) if inter.any() else 90.0
        heat = np.where(inter, np.clip(ang / 45.0, 0, 1), 0)
    xor = np.zeros(ma.shape + (3,), np.uint8)
    xor[inter] = (235, 235, 235); xor[ma & ~mb] = (230, 40, 40); xor[mb & ~ma] = (40, 90, 240)
    return r, xor, heat


def tile(images, labels, out, cell=256):
    rows = len(images); cols = max(len(r) for r in images)
    sheet = Image.new('RGB', (cols * cell, rows * (cell + 16)), (30, 30, 30)); d = ImageDraw.Draw(sheet)
    for y, row in enumerate(images):
        for x, im in enumerate(row):
            if im is None:
                continue
            if isinstance(im, np.ndarray):
                im = Image.fromarray(im)
            if im.mode == 'RGBA':
                bg = Image.new('RGBA', im.size, (90, 90, 90, 255)); im = Image.alpha_composite(bg, im)
            sheet.paste(im.convert('RGB').resize((cell, cell)), (x * cell, y * (cell + 16) + 16))
        d.text((4, y * (cell + 16) + 2), labels[y], fill=(255, 255, 0))
    sheet.save(out)


def log_score(kind, out, passed, summary):
    """Every scorer appends here; the Stop hook (tools/hooks/visual_claim_gate.py) reads it."""
    import time
    p = os.path.join(os.path.expanduser('~'), '.claude', 'score_log.jsonl')
    with open(p, 'a', encoding='utf-8') as f:
        f.write(json.dumps({'t': time.time(), 'kind': kind, 'out': os.path.abspath(out), 'pass': bool(passed),
                            'summary': {k: v for k, v in summary.items() if isinstance(v, (int, float, bool))}}) + '\n')


def gate(summary, a):
    reasons = []
    if summary['sil_iou'] < a.gate_iou: reasons.append(f"mean sil_iou {summary['sil_iou']:.3f} < {a.gate_iou}")
    if summary['worst_sil_iou'] < a.gate_worst: reasons.append(f"worst view sil_iou {summary['worst_sil_iou']:.3f} (view {summary['worst_view']}) < {a.gate_worst}")
    if summary.get('edge_f1') is not None and summary['edge_f1'] < a.gate_edge:
        reasons.append(f"mean edge_f1 {summary['edge_f1']:.3f} < {a.gate_edge} (outlines/creases/panel lines differ)")
    if summary.get('normal_deg') is not None and summary['normal_deg'] > a.gate_normal:
        reasons.append(f"mean normal_deg {summary['normal_deg']:.1f} > {a.gate_normal}")
    return not reasons, reasons


def score_dir(d, a):
    meta = json.load(open(os.path.join(d, 'views.json')))
    per, rows, labels = [], [], []
    for v in meta['views']:
        i = v['i']
        f = lambda t, k: os.path.join(d, t, f'v{i}_{k}.png')
        r, xor, heat = score_pair(f('ref', 'shaded'), f('cand', 'shaded'), f('ref', 'normal'), f('cand', 'normal'))
        if a.deep:
            r['dreamsim'] = dreamsim_dist(f('ref', 'shaded'), f('cand', 'shaded'))
        r.update(view=i, azimuth=v['azimuth'], elevation=v['elevation']); per.append(r)
        if heat is None:
            hm = None
        else:  # grey = overlap with < 10 deg error, orange->red = surface shape differs
            ov = (heat > 0) | (load_rgba(f('ref', 'shaded'))[..., 3] > 0.5) & (load_rgba(f('cand', 'shaded'))[..., 3] > 0.5)
            bad = np.clip((heat * 45 - 10) / 35, 0, 1)
            hm = np.zeros(heat.shape + (3,), np.uint8); hm[ov] = (70, 70, 70)
            m = bad > 0; hm[m] = np.stack([255 * np.ones_like(bad[m]), 160 * (1 - bad[m]), np.zeros_like(bad[m])], -1).astype(np.uint8)
        rows.append([Image.open(f('ref', 'shaded')), Image.open(f('cand', 'shaded')), xor, hm])
        labels.append(f"v{i} az{v['azimuth']:.0f} IoU {r['sil_iou']:.3f}  normal {r.get('normal_deg', 0):.1f}deg  edgeF1 {r['edge_f1']:.2f}  missing {r['missing_px']} extra {r['extra_px']}")
    summary = {k: float(np.mean([p[k] for p in per if p.get(k) is not None])) for k in ('sil_iou', 'normal_deg', 'shaded_diff', 'edge_f1', 'dreamsim') if any(p.get(k) is not None for p in per)}
    w = min(per, key=lambda p: p['sil_iou']); summary['worst_sil_iou'] = w['sil_iou']; summary['worst_view'] = w['view']
    rd, cd = np.array(meta['ref_dims']), np.array(meta['cand_dims'])
    summary['dims_ratio_xyz'] = [float(x) for x in cd / np.maximum(rd, 1e-9)]
    ok, why = gate(summary, a)
    res = {'pass': ok, 'fail_reasons': why, 'summary': summary, 'views': per, 'meta': meta}
    json.dump(res, open(os.path.join(d, 'score.json'), 'w'), indent=1)
    tile(rows, labels, os.path.join(d, 'diff_sheet.png'))
    log_score('3d', d, ok, summary)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ref'); ap.add_argument('--cand'); ap.add_argument('--out')
    ap.add_argument('--score-only'); ap.add_argument('--img-ref'); ap.add_argument('--img-cand'); ap.add_argument('--bg', default='auto')
    ap.add_argument('--views', type=int, default=8); ap.add_argument('--top', action='store_true'); ap.add_argument('--res', type=int, default=512)
    ap.add_argument('--elev', type=float, default=12.0); ap.add_argument('--align', default='ground'); ap.add_argument('--fit-scale', action='store_true')
    ap.add_argument('--persp', type=float, default=0.0)
    ap.add_argument('--deep', action='store_true', help='add DreamSim (needs the dreamsim package)')
    ap.add_argument('--gate-iou', type=float, default=0.90); ap.add_argument('--gate-worst', type=float, default=0.80); ap.add_argument('--gate-normal', type=float, default=15.0)
    ap.add_argument('--gate-edge', type=float, default=0.85)
    a = ap.parse_args()
    if a.deep:  # DreamSim lives in the AI Models kit venv; re-run there if this Python can't import it
        import importlib.util, subprocess
        vpy = KIT + '/venv/Scripts/python.exe'
        if importlib.util.find_spec('dreamsim') is None and os.path.exists(vpy) and os.path.abspath(sys.executable).lower() != os.path.abspath(vpy).lower():
            sys.exit(subprocess.run([vpy, os.path.abspath(__file__)] + sys.argv[1:]).returncode)
    if a.img_ref:
        os.makedirs(a.out, exist_ok=True)
        ra, ca = load_rgba(a.img_ref), load_rgba(a.img_cand)
        if ra.shape != ca.shape:
            Image.open(a.img_cand).convert('RGBA').resize((ra.shape[1], ra.shape[0])).save(os.path.join(a.out, 'cand_resized.png'))
            a.img_cand = os.path.join(a.out, 'cand_resized.png'); ca = load_rgba(a.img_cand)
        mr = ra[..., 3] > 0.5 if (ra[..., 3] < 0.99).any() else mask_from_bg(ra, a.bg)
        mc = ca[..., 3] > 0.5 if (ca[..., 3] < 0.99).any() else mask_from_bg(ca, a.bg)
        r, xor, _ = score_pair(a.img_ref, a.img_cand, ref_mask=mr, cand_mask=mc)
        if a.deep: r['dreamsim'] = dreamsim_dist(a.img_ref, a.img_cand)
        r['pass'] = r['sil_iou'] >= a.gate_iou
        tile([[Image.open(a.img_ref), Image.open(a.img_cand), xor]], [f"IoU {r['sil_iou']:.3f} edgeF1 {r['edge_f1']:.2f}"], os.path.join(a.out, 'diff_sheet.png'), cell=384)
        json.dump(r, open(os.path.join(a.out, 'score.json'), 'w'), indent=1); log_score('image', a.out, r['pass'], r)
        print(json.dumps(r, indent=1)); return
    d = a.score_only
    if not d:
        d = a.out
        cmd = [BLENDER, '-b', '--factory-startup', '--python', os.path.join(HERE, 'render_pair.py'), '--',
               '--ref', a.ref, '--cand', a.cand, '--out', d, '--res', str(a.res), '--views', str(a.views),
               '--elev', str(a.elev), '--align', a.align, '--persp', str(a.persp)] + (['--top'] if a.top else []) + (['--fit-scale'] if a.fit_scale else [])
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
        if 'RENDER_PAIR_OK' not in p.stdout:
            sys.exit('render failed:\n' + p.stdout[-3000:] + p.stderr[-2000:])
    res = score_dir(d, a)
    s = res['summary']
    print(json.dumps({'pass': res['pass'], 'fail_reasons': res['fail_reasons'], 'summary': s}, indent=1))
    print('diff sheet:', os.path.join(d, 'diff_sheet.png'))


if __name__ == '__main__':
    main()
