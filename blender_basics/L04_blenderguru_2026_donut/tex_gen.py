"""Procedural PBR map sets (stand-ins for the Poliigon scans he uses; made here, no account/download).
Each set: <name>_BaseColor.png (sRGB), _Roughness.png, _Normal.png (OpenGL, +Y up), _Displacement.png (all Non-Color data).
Runs inside Blender (numpy bundled) or plain python with numpy + PIL."""
import numpy as np, os


def _noise(n, cells, rng):
    """tileable value noise: random lattice of cells x cells, smooth (cosine) interpolation up to n x n"""
    g = rng.random((cells, cells))
    t = np.arange(n) * cells / n
    i0 = np.floor(t).astype(int); f = t - i0; f = (1 - np.cos(f * np.pi)) / 2
    i1 = (i0 + 1) % cells
    a = g[i0][:, i0] * (1 - f)[None, :] + g[i0][:, i1] * f[None, :]
    b = g[i1][:, i0] * (1 - f)[None, :] + g[i1][:, i1] * f[None, :]
    return a * (1 - f)[:, None] + b * f[:, None]


def fbm(n, base, octaves, rng, gain=0.5):
    out = np.zeros((n, n)); amp = 1; tot = 0
    for o in range(octaves):
        c = base * 2 ** o
        if c > n:
            break
        out += _noise(n, c, rng) * amp; tot += amp; amp *= gain
    return out / tot


def speckles(n, count, rmin, rmax, rng):
    m = np.zeros((n, n)); yy, xx = np.mgrid[0:n, 0:n]
    for _ in range(count):
        cx, cy = rng.integers(0, n, 2); r = rng.uniform(rmin, rmax)
        dx = (xx - cx + n / 2) % n - n / 2; dy = (yy - cy + n / 2) % n - n / 2   # wraps: tileable
        d = np.sqrt(dx * dx + dy * dy)
        m = np.maximum(m, np.clip(1 - d / r, 0, 1) ** 0.6)
    return m


def normal_from_height(h, strength):
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * strength
    dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * strength
    nx, ny, nz = -dx, dy, np.ones_like(h)          # OpenGL: image row 0 is the top, so +Y = -d/drow
    l = np.sqrt(nx * nx + ny * ny + nz * nz)
    return np.stack([nx / l, ny / l, nz / l], -1) * 0.5 + 0.5


def save(path, arr):
    arr = np.clip(arr, 0, 1)
    try:
        import bpy
        h, w = arr.shape[:2]
        rgba = np.ones((h, w, 4), np.float32)
        if arr.ndim == 2:
            rgba[..., 0] = rgba[..., 1] = rgba[..., 2] = arr
        else:
            rgba[..., :3] = arr
        img = bpy.data.images.new(os.path.basename(path), w, h, alpha=False, float_buffer=False)
        img.colorspace_settings.name = 'Non-Color'          # write the values as-is
        img.pixels.foreach_set(rgba[::-1].ravel())           # Blender rows are bottom-up
        img.filepath_raw = path; img.file_format = 'PNG'; img.save(); bpy.data.images.remove(img)
    except ImportError:
        from PIL import Image
        Image.fromarray((arr * 255).astype(np.uint8)).save(path)


def srgb_to_lin(c):
    c = np.asarray(c, float)
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def make_all(out, n=1024, seed=5):
    os.makedirs(out, exist_ok=True); rng = np.random.default_rng(seed); sets = {}
    # concrete table: low-frequency mottling + fine grain + small air pits
    mott = fbm(n, 4, 6, rng); grain = fbm(n, 64, 4, rng); pits = speckles(n, 900, 1.0, 3.5, rng)
    h = 0.6 * mott + 0.4 * grain - 0.5 * pits
    base = 0.50 + 0.18 * (mott - 0.5) + 0.08 * (grain - 0.5) - 0.18 * pits
    sets['Concrete'] = dict(BaseColor=np.stack([base * 0.98, base * 0.97, base * 0.95], -1),
                            Roughness=0.72 + 0.15 * (grain - 0.5) + 0.15 * pits, Normal=normal_from_height(h, 6.0), Displacement=h)
    # speckled glazed ceramic plate: off-white glaze, dark iron speckles, glossy with slight variation
    sp = speckles(n, 1400, 0.8, 2.6, rng); wav = fbm(n, 8, 5, rng)
    glaze = 0.86 + 0.05 * (wav - 0.5)
    col = np.stack([glaze, glaze * 0.985, glaze * 0.96], -1) * (1 - 0.75 * sp[..., None])
    sets['CeramicSpeckle'] = dict(BaseColor=col, Roughness=0.16 + 0.08 * wav + 0.2 * sp,
                                  Normal=normal_from_height(0.3 * wav + 0.4 * sp, 2.0), Displacement=0.3 * wav + 0.4 * sp)
    # icing: sugar-crystal micro bumps, colour plain (he disconnects the captured colour and uses his own pink)
    cr = speckles(n, 3000, 0.7, 1.8, rng); ripple = fbm(n, 16, 4, rng)
    sets['IcingGlaze'] = dict(BaseColor=np.stack([0.95 + 0 * cr, 0.6 + 0 * cr, 0.8 + 0 * cr], -1),
                              Roughness=0.30 + 0.1 * (ripple - 0.5) - 0.12 * cr, Normal=normal_from_height(0.6 * cr + 0.4 * ripple, 3.0),
                              Displacement=0.6 * cr + 0.4 * ripple)
    # fried donut on a torus UV (u = around the ring, v = around the tube): golden crust, pale band at the oil line
    # (torus v = 0.25 / 0.75 are the outer/inner equators in Blender's torus UVs? we band both equator rows), pores
    v = np.linspace(0, 1, n)[:, None] * np.ones((1, n))
    band = np.exp(-((np.minimum(np.abs(v - 0.5), np.minimum(np.abs(v), np.abs(1 - v)))) / 0.06) ** 2)
    crust = fbm(n, 6, 6, rng); pores = speckles(n, 2500, 0.8, 2.2, rng); fine = fbm(n, 96, 3, rng)
    dark = np.clip(0.55 + 0.6 * (crust - 0.5) - 0.65 * band, 0, 1)
    pale = srgb_to_lin([0.93, 0.80, 0.58]); gold = srgb_to_lin([0.74, 0.44, 0.19]); brown = srgb_to_lin([0.45, 0.24, 0.09])
    col = pale * (1 - dark[..., None]) + (gold * (1 - (dark[..., None] - 0.5).clip(0) * 2) + brown * ((dark[..., None] - 0.5).clip(0) * 2)) * dark[..., None]
    col = col * (1 - 0.25 * pores[..., None])
    hgt = 0.5 * crust + 0.35 * fine - 0.4 * pores
    sets['FriedDough'] = dict(BaseColor=col ** (1 / 2.2), Roughness=0.55 + 0.2 * (fine - 0.5) + 0.1 * pores,
                              Normal=normal_from_height(hgt, 4.0), Displacement=hgt)
    paths = {}
    for name, maps in sets.items():
        for k, a in maps.items():
            p = os.path.join(out, f'{name}_{k}.png'); save(p, a); paths[(name, k)] = p
    return paths


if __name__ == '__main__':
    import sys
    make_all(sys.argv[-1])


def make_foam(out, n=512, seed=11):
    """Coffee crema: warm brown base, paler froth patches, bubbles (rings with dark pits), for his coffee-foam atlas step."""
    rng = np.random.default_rng(seed); os.makedirs(out, exist_ok=True)
    mott = fbm(n, 4, 6, rng); froth = np.clip((fbm(n, 3, 5, rng) - 0.42) * 3, 0, 1)
    big = speckles(n, 140, 2, 7, rng); small = speckles(n, 420, 0.8, 2.2, rng)
    bub = np.maximum(big, small * 0.8)
    ring = np.clip(bub * (1 - bub) * 4, 0, 1)                      # bright bubble walls, dark centres
    dark = np.array([0.36, 0.20, 0.10]); light = np.array([0.80, 0.62, 0.42])
    t = np.clip(0.35 * mott + 0.55 * froth + 0.25 * ring - 0.3 * (bub > 0.85), 0, 1)[..., None]
    col = dark * (1 - t) + light * t
    h = 0.5 + 0.25 * froth + 0.2 * ring - 0.3 * (bub > 0.8)
    maps = dict(BaseColor=col, Roughness=0.35 + 0.25 * (1 - froth) - 0.15 * ring, Normal=normal_from_height(h, 2.0),
                Displacement=h)
    paths = {}
    for k, a in maps.items():
        p = os.path.join(out, f'CoffeeFoam_{k}.png'); save(p, a); paths[('CoffeeFoam', k)] = p
    return paths
