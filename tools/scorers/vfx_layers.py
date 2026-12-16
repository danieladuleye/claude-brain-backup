"""Generate Roblox-ready VFX flipbook LAYERS (Daniel's rule: effects = layered textures, not 3D).
Each layer is a greyscale-in-white RGBA sheet (alpha carries the shape) so Roblox tints it with ParticleEmitter.Color.

  py -3.14 -I vfx_layers.py --out DIR [--layers core,glow,ring,streaks,smoke,sparks,slash] [--grid 4] [--size 1024] [--seed 1]
Writes DIR/<layer>.png (grid x grid frames, power-of-two size), DIR/<layer>_strip.png preview, DIR/layers.json.
Timing per the VFX deep dive: anticipation -> climax in the first 25% of frames -> dissipation, last frame ~0 alpha.
Roblox: Texture=<sheet>, FlipbookLayout=Grid4x4 (or 8x8), FlipbookMode=OneShot, Lifetime = frames/FlipbookFramerate (max 30 fps),
LightEmission 1 for additive glow layers (never for dark smoke). Stack layers as separate emitters.
"""
import argparse, json, os
import numpy as np
from PIL import Image


def env(t, peak=0.18, tail=2.2):
    """0->1 fast rise to the peak, then an ease-out fall to 0 at t=1 (anticipation, climax, dissipation)."""
    return np.where(t < peak, (t / peak) ** 1.5, np.clip(1 - (t - peak) / (1 - peak), 0, 1) ** tail)


def grid_xy(n):
    y, x = np.mgrid[0:n, 0:n].astype(np.float32)
    x = (x + 0.5) / n * 2 - 1; y = (y + 0.5) / n * 2 - 1
    return x, y, np.hypot(x, y), np.arctan2(y, x)


def smoothstep(e0, e1, v):
    t = np.clip((v - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t)


def noise(n, rng, octaves=4):
    out = np.zeros((n, n), np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        k = 4 * 2 ** o
        g = rng.random((k + 1, k + 1)).astype(np.float32)
        im = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC)).astype(np.float32) / 255
        out += im * amp; tot += amp; amp *= 0.5
    return out / tot


def frame(layer, t, n, rng, cache):
    x, y, r, a = grid_xy(n)
    e = float(env(np.array(t)))
    if layer == 'core':      # hot centre, hard-ish edge, shrinks as it fades
        rad = 0.18 + 0.12 * min(t / 0.18, 1)
        return (1 - smoothstep(rad * 0.6, rad, r)) * e
    if layer == 'glow':      # wide soft falloff, lingers a bit longer
        return np.exp(-(r / (0.35 + 0.25 * t)) ** 2) * float(env(np.array(t), 0.2, 1.6)) * 0.85
    if layer == 'ring':      # expanding shockwave, thins as it grows
        rad = 0.15 + 0.75 * (1 - (1 - t) ** 3); w = 0.09 * (1 - t) + 0.015
        return np.exp(-((r - rad) / w) ** 2) * float(env(np.array(t), 0.1, 1.4))
    if layer == 'streaks':   # radial speed lines (the "shockwave as radial streaks" rule)
        if 'ang' not in cache:
            cache['ang'] = rng.random(18) * 2 * np.pi; cache['len'] = 0.4 + rng.random(18) * 0.5; cache['w'] = 0.01 + rng.random(18) * 0.02
        out = np.zeros_like(r)
        head = 0.2 + 0.75 * (1 - (1 - t) ** 2)
        for ang, ln, w in zip(cache['ang'], cache['len'], cache['w']):
            d = np.abs(np.sin(a - ang)) * r; along = np.cos(a - ang) * r
            tail = head - ln * (1 - t) * 0.8
            m = (along > tail) & (along < head * ln * 1.6)
            out = np.maximum(out, np.where(m, np.exp(-(d / w) ** 2) * smoothstep(tail, head * ln * 1.6, along), 0))
        return out * e
    if layer == 'smoke':     # soft noisy puff, rises and dissolves (NOT additive in Roblox)
        if 'nz' not in cache:
            cache['nz'] = noise(n, rng)
        nz = cache['nz']; yy = y + 0.25 * t
        body = np.exp(-((x / (0.45 + 0.3 * t)) ** 2 + (yy / (0.45 + 0.3 * t)) ** 2))
        thr = 0.25 + 0.6 * t
        return np.clip(body * smoothstep(thr - 0.15, thr + 0.15, nz + 0.35 * body), 0, 1) * float(env(np.array(t), 0.25, 1.2))
    if layer == 'sparks':    # small hot dots flying out with drag
        if 'sp' not in cache:
            cache['sp'] = rng.random((26, 3))
        out = np.zeros_like(r)
        for ang, spd, sz in cache['sp']:
            ang *= 2 * np.pi; dist = (0.25 + spd * 0.7) * (1 - (1 - t) ** 2)
            px, py = np.cos(ang) * dist, np.sin(ang) * dist + 0.3 * t * t
            out = np.maximum(out, np.exp(-(((x - px) ** 2 + (y - py) ** 2) / (0.0004 + sz * 0.0008))))
        return out * e
    if layer == 'slash':     # crescent arc that sweeps, then thins out
        sweep = -2.4 + 3.6 * (1 - (1 - min(t / 0.45, 1)) ** 2)
        band = np.exp(-((r - 0.62) / (0.07 * (1 - t) + 0.01)) ** 2)
        da = np.angle(np.exp(1j * (a - sweep)))
        trail = np.where(da < 0, np.exp(da / 1.1), np.exp(-da * 12))
        return band * trail * e
    raise ValueError(layer)


def make(layer, grid, size, seed):
    n = size // grid; rng = np.random.default_rng(seed); cache = {}
    frames = grid * grid
    sheet = np.zeros((size, size), np.float32)
    for i in range(frames):
        t = i / (frames - 1)
        f = np.clip(frame(layer, t, n, rng, cache), 0, 1)
        f[:2, :] = f[-2:, :] = 0; f[:, :2] = f[:, -2:] = 0      # transparent cell border (no bleeding between frames)
        gy, gx = divmod(i, grid); sheet[gy * n:(gy + 1) * n, gx * n:(gx + 1) * n] = f
    rgba = np.zeros((size, size, 4), np.uint8); rgba[..., :3] = 255; rgba[..., 3] = (sheet * 255).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True); ap.add_argument('--layers', default='core,glow,ring,streaks,smoke,sparks,slash')
    ap.add_argument('--grid', type=int, default=4); ap.add_argument('--size', type=int, default=1024); ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    meta = {}
    for L in a.layers.split(','):
        im = make(L, a.grid, a.size, a.seed); p = os.path.join(a.out, f'{L}.png'); im.save(p)
        n = a.size // a.grid
        strip = Image.new('RGBA', (n * a.grid * a.grid, n), (0, 0, 0, 255))
        for i in range(a.grid * a.grid):
            gy, gx = divmod(i, a.grid); cell = im.crop((gx * n, gy * n, (gx + 1) * n, (gy + 1) * n))
            strip.alpha_composite(cell, (i * n, 0))
        strip.convert('RGB').resize((strip.width // 4, n // 4)).save(os.path.join(a.out, f'{L}_strip.png'))
        meta[L] = {'sheet': p, 'grid': a.grid, 'frames': a.grid * a.grid, 'additive': L not in ('smoke',),
                   'roblox': {'FlipbookLayout': f'Grid{a.grid}x{a.grid}', 'FlipbookMode': 'OneShot', 'LightEmission': 0 if L == 'smoke' else 1}}
    json.dump(meta, open(os.path.join(a.out, 'layers.json'), 'w'), indent=1); print('LAYERS_OK', list(meta))


if __name__ == '__main__':
    main()
