"""Carve embedded PNG/JPEG images out of a PureRef .pur file (inside a zip).

Reads bytes only; nothing in the file is executed. Usage:
  py -3.14 -I pur_extract.py ZIP OUT_DIR
"""
import sys, zipfile, os, io

zpath, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
z = zipfile.ZipFile(zpath)
name = [n for n in z.namelist() if n.lower().endswith('.pur')][0]
data = z.read(name)
print('pur bytes', len(data))

found = []
# PNG: signature .. IEND chunk + 4 CRC
i = 0
while True:
    i = data.find(b'\x89PNG\r\n\x1a\n', i)
    if i < 0:
        break
    j = data.find(b'IEND', i)
    if j < 0:
        break
    found.append(('png', i, j + 8))
    i = j + 8
# JPEG: SOI FFD8FF .. EOI FFD9 (take the first EOI after a plausible length)
i = 0
while True:
    i = data.find(b'\xff\xd8\xff', i)
    if i < 0:
        break
    j = data.find(b'\xff\xd9', i + 4)
    # skip embedded thumbnails' EOI: extend while next bytes are not a new SOI/PNG and image is tiny
    if j < 0:
        break
    found.append(('jpg', i, j + 2))
    i = j + 2

found.sort(key=lambda t: t[1])
kept = 0
for k, (ext, a, b) in enumerate(found):
    blob = data[a:b]
    if len(blob) < 20000:
        continue
    p = os.path.join(out, f'pur_{k:03d}_{len(blob)//1024}k.{ext}')
    with open(p, 'wb') as f:
        f.write(blob)
    kept += 1
print('images kept', kept, 'of', len(found))
