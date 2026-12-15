"""tile.py OUT.png cols width file1 file2 ...  -> labelled grid of frames (label = file stem)"""
import sys, os
import numpy as np, cv2
out, cols, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ims = []
for f in sys.argv[4:]:
    im = cv2.imread(f); h = int(im.shape[0] * w / im.shape[1]); im = cv2.resize(im, (w, h))
    cv2.putText(im, os.path.splitext(os.path.basename(f))[0], (8, h - 10), 0, 0.7, (0, 0, 255), 2); ims.append(im)
while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
rows = [np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]
cv2.imwrite(out, np.vstack(rows)); print(out)
