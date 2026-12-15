"""Convert dots.py output (id x y area) of a registered frame to millimetres in one view.
Usage: py -3.14 -I dots_mm.py name view dots.txt [out.txt]   (side -> Y Z, top -> X Y, front -> X Z)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpcal
n, view, src = sys.argv[1:4]
c = bpcal.load(); lines = []
for l in open(src):
    i, x, y, ar = l.split()
    a, b = bpcal.frame_to_mm(c, n, view, float(x), float(y))
    lines.append(f'{i} {a:.0f} {b:.0f}  ({float(x):.0f},{float(y):.0f})')
out = '\n'.join(lines)
if len(sys.argv) > 4: open(sys.argv[4], 'w').write(out + '\n')
print(out)
