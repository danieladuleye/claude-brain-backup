# tile.py out.jpg cols pattern1 [pattern2 ...]  -> one row block per pattern
import sys, glob, cv2, numpy as np
out, cols = sys.argv[1], int(sys.argv[2])
blocks = []
for pat in sys.argv[3:]:
    fs = sorted(glob.glob(pat)); ims = []
    for f in fs:
        im = cv2.imread(f); cv2.putText(im, f.split('_')[-1][:-4], (4, 16), 0, 0.5, (0, 200, 255), 2); ims.append(im)
    while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
    blocks += [np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]
w = max(b.shape[1] for b in blocks)
blocks = [np.hstack([b, np.zeros((b.shape[0], w - b.shape[1], 3), np.uint8)]) if b.shape[1] < w else b for b in blocks]
cv2.imwrite(out, np.vstack(blocks), [cv2.IMWRITE_JPEG_QUALITY, 85])
