"""Records a SkitKit film out of Roblox Studio at an exact frame rate.

Studio plays the film time-sliced (each film frame held for a few render ticks, its index stamped
as a barcode in the black margin, the film rendered sideways for full resolution). This script
captures the Studio window with Windows Graphics Capture, then rebuilds the film frame by frame.

  1) python tools/record.py capture films/<id>/out/cap.mkv --seconds 70
     (start this first, then run K.record("<id>") in Studio through the MCP)
  2) python tools/record.py decode films/<id>/out/cap.mkv films/<id>/out/picture.mp4 --frames 912
     python tools/record.py decode cap.mkv sheet.png --stills --labels "0.5,1.2,..."

The capture is lossless (x264 qp 0, 4:4:4) so the barcode and colours survive exactly.
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

# must match SkitKit.Kit.BARCODE
BITS, CELL, GAP, X_FROM_LEFT, Y_START = 16, 0.03, 0.012, 2.2, 0.18


def restore_studio(pattern="roblox studio"):
    """Windows Graphics Capture gets nothing from a minimised window (a real 11-minute stall on a first run),
    so bring Studio back up first, without stealing focus. Returns how many windows were restored."""
    if sys.platform != "win32":
        return 0
    import ctypes
    from ctypes import wintypes
    user32 = ctypes.windll.user32
    found = []

    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def each(hwnd, _):
        n = user32.GetWindowTextLengthW(hwnd)
        if n and user32.IsWindowVisible(hwnd):
            buf = ctypes.create_unicode_buffer(n + 1)
            user32.GetWindowTextW(hwnd, buf, n + 1)
            if pattern in buf.value.lower():
                found.append(hwnd)
        return True

    user32.EnumWindows(each, 0)
    restored = 0
    for hwnd in found:
        if user32.IsIconic(hwnd):
            user32.ShowWindow(hwnd, 4)  # SW_SHOWNOACTIVATE
            restored += 1
    if restored:
        print("Roblox Studio was minimised; restored it so it can be recorded")
        time.sleep(1.5)
    return restored


def capture(out, seconds, title="(?i)roblox studio", crop=None, fps=60, crf=0, auto=False):
    """crop = (x0, y0, x1, y1) in window pixels (film rect + barcode column, from a stills run);
    crf 0 is lossless, a small crf (6-10) keeps the barcode exact at a fraction of the size.
    auto = stop by itself when Studio shows the green done screen (seconds becomes a safety limit)."""
    restore_studio()
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    src = f"gfxcapture=window_title={title}:capture_cursor=0:max_framerate={fps}"
    vf = "hwdownload,format=bgra"
    if crop:
        x0, y0, x1, y1 = crop
        vf += f",crop={x1 - x0}:{y1 - y0}:{x0}:{y0}"
    q = ["-qp", "0"] if crf == 0 else ["-crf", str(crf)]
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"{src},{vf}",
           "-t", str(seconds), "-c:v", "libx264", "-preset", "ultrafast", *q, "-pix_fmt", "yuv444p",
           str(out)]
    print(" ".join(cmd))
    if not auto:
        subprocess.run(cmd, check=True)
        print("captured", out)
        return
    # auto: a second, tiny capture watches the film rect; when Studio shows the green "done" screen
    # (after the magenta calibration was seen) the main capture is stopped cleanly with "q"
    main = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    cw, ch = (crop[2] - crop[0], crop[3] - crop[1]) if crop else (1920, 1009)
    mw = 160
    mh = max(2, int(mw * ch / cw) // 2 * 2)
    mcrop = f",crop={cw}:{ch}:{crop[0]}:{crop[1]}" if crop else ""
    mon = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            f"gfxcapture=window_title={title}:capture_cursor=0:max_framerate=4,hwdownload,format=bgra"
                            f"{mcrop},scale={mw}:{mh}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    seen_calib, t0 = False, time.time()
    n = mw * mh * 3
    while time.time() - t0 < seconds:
        buf = mon.stdout.read(n)
        if len(buf) < n:
            break
        frame = np.frombuffer(buf, np.uint8).reshape(mh, mw, 3)
        r, g, b = (frame[..., i].astype(int) for i in range(3))
        magenta = ((r > 200) & (g < 60) & (b > 200)).mean()
        green = ((g > 200) & (r < 60) & (b < 60)).mean()
        if magenta > 0.25:
            seen_calib = True
        if seen_calib and green > 0.25:
            print("done screen seen, stopping capture")
            break
    mon.kill()
    try:
        main.stdin.write(b"q")
        main.stdin.flush()
    except OSError:
        pass
    main.wait()
    print("captured", out, f"({time.time() - t0:.0f}s)")


def probe(path):
    path = str(path).split(",")[0]
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height", "-of", "json", path], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)["streams"][0]
    return s["width"], s["height"]


def frames(path, w, h):
    # path may be "a.mkv,b.mkv": overlapping captures are read in order (duplicate codes are ignored)
    for one in str(path).split(","):
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", one, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        n = w * h * 3
        while True:
            buf = p.stdout.read(n)
            if len(buf) < n:
                break
            yield np.frombuffer(buf, np.uint8).reshape(h, w, 3)
        p.kill()
        p.wait()


def find_rect(img, color):
    r, g, b = img[..., 0].astype(int), img[..., 1].astype(int), img[..., 2].astype(int)
    if color == "magenta":
        m = (r > 225) & (g < 40) & (b > 225)
    else:
        m = (g > 225) & (r < 40) & (b < 40)
    if m.sum() < 20000:
        return None
    ys, xs = np.nonzero(m)
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def cells(rect):
    x0, y0, x1, y1 = rect
    h = y1 - y0  # short side of the film
    c = h * CELL
    cx = x0 - X_FROM_LEFT * c
    out = []
    for i in range(BITS + 1):
        cy = y0 + h * Y_START + i * (c + h * GAP) + c / 2
        out.append((int(round(cx)), int(round(cy)), max(1, int(c * 0.25))))
    return out


def read_code(img, cl):
    vals = []
    for (x, y, r) in cl:
        patch = img[y - r:y + r + 1, x - r:x + r + 1]
        vals.append(patch.mean() > 127)
    if not vals[0]:  # marker cell must be white
        return None
    n = 0
    for v in vals[1:]:
        n = (n << 1) | int(v)
    return n


def decode(cap, out, nframes, stills=False, labels=None, fps=60, rotate="ccw", width=1080, height=1920):
    w, h = probe(cap)
    rect = None
    got = {}
    encoder = None
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    last_written = -1
    pending = None
    cur_code, cur_crop = None, None

    def emit(code, crop):
        # keeps the LAST capture of each film frame: Studio draws billboards (rays, stars, bubbles)
        # one render behind 3D moves, so the first capture after a change can show stale effects
        nonlocal encoder, last_written, pending
        if stills:
            got[code] = crop
            return
        got[code] = True
        if encoder is None:
            vf = {"ccw": "transpose=2", "cw": "transpose=1", "none": "null"}[rotate]
            hh, ww = crop.shape[:2]
            encoder = subprocess.Popen(
                ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ww}x{hh}",
                 "-r", str(fps), "-i", "-", "-vf", f"{vf},scale={width}:{height}:flags=lanczos",
                 "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", "-r", str(fps), str(out)],
                stdin=subprocess.PIPE)
        while last_written < code - 1 and pending is not None:
            encoder.stdin.write(pending)
            last_written += 1
        pending = np.ascontiguousarray(crop).tobytes()
        encoder.stdin.write(pending)
        last_written = code

    for img in frames(cap, w, h):
        if rect is None:
            rect = find_rect(img, "magenta")
            if rect is not None:
                cl = cells(rect)
                print("film rect", rect, "size", rect[2] - rect[0], "x", rect[3] - rect[1])
            continue
        code = read_code(img, cl)
        if code == 65534:
            break
        if code is None or code >= nframes or code in got:
            continue
        x0, y0, x1, y1 = rect
        if code != cur_code:
            if cur_code is not None:
                emit(cur_code, cur_crop)
            cur_code = code
        cur_crop = img[y0:y1, x0:x1].copy()
    if cur_code is not None and cur_code not in got:
        emit(cur_code, cur_crop)
    missing = [i for i in range(nframes) if i not in got]
    if stills:
        sheet(got, out, labels, rotate)
    elif encoder:
        while last_written < nframes - 1 and pending is not None:
            encoder.stdin.write(pending)
            last_written += 1
        encoder.stdin.close()
        encoder.wait()
    print(f"frames {len(got)}/{nframes}, missing {len(missing)}" + (f" e.g. {missing[:10]}" if missing else ""))
    return missing


def sheet(got, out, labels, rotate, cols=6, tw=270):
    keys = sorted(got)
    ims = []
    for k in keys:
        im = Image.fromarray(got[k])
        if rotate == "ccw":
            im = im.transpose(Image.ROTATE_90)
        elif rotate == "cw":
            im = im.transpose(Image.ROTATE_270)
        th = int(im.height * tw / im.width)
        ims.append(im.resize((tw, th), Image.LANCZOS))
    if not ims:
        print("no stills decoded")
        return
    th = ims[0].height
    rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (cols * tw, rows * th), (0, 0, 0))
    d = ImageDraw.Draw(sh)
    try:
        font = ImageFont.truetype("arialbd.ttf", 16)
    except OSError:
        font = ImageFont.load_default()
    for i, (k, im) in enumerate(zip(keys, ims)):
        x, y = (i % cols) * tw, (i // cols) * th
        sh.paste(im, (x, y))
        lab = labels[k] if labels and k < len(labels) else str(k)
        d.rectangle([x, y + th - 22, x + 90, y + th], fill=(0, 0, 0))
        d.text((x + 4, y + th - 20), lab, fill=(255, 230, 0), font=font)
    sh.save(out)
    print("sheet", out, sh.size)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("capture")
    c.add_argument("out")
    c.add_argument("--seconds", type=float, required=True)
    c.add_argument("--crop", default=None, help="x0,y0,x1,y1 window pixels")
    c.add_argument("--fps", type=int, default=60)
    c.add_argument("--crf", type=int, default=0)
    c.add_argument("--auto", action="store_true", help="stop when Studio shows the done screen")
    d = sub.add_parser("decode")
    d.add_argument("cap")
    d.add_argument("out")
    d.add_argument("--frames", type=int, required=True)
    d.add_argument("--stills", action="store_true")
    d.add_argument("--labels", default=None)
    d.add_argument("--fps", type=int, default=60)
    d.add_argument("--rotate", default="ccw", choices=["ccw", "cw", "none"])
    a = ap.parse_args()
    if a.cmd == "capture":
        crop = tuple(int(v) for v in a.crop.split(",")) if a.crop else None
        capture(a.out, a.seconds, crop=crop, fps=a.fps, crf=a.crf, auto=a.auto)
    else:
        labels = a.labels.split(",") if a.labels else None
        miss = decode(a.cap, a.out, a.frames, a.stills, labels, a.fps, a.rotate)
        sys.exit(1 if miss and not a.stills else 0)
