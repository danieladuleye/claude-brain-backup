"""body + bumper together (for overlays and the Blender build). ep=2 adds the episode 2 parts."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m8_body, m8_bumper

def build(ep=1):
    P = m8_body.build(ep)
    if ep >= 2:
        import m8_ep2
        P.update(m8_ep2.build(P['roof'], P['fender']))
    P.update(m8_bumper.build())
    if ep >= 2:
        import m8_ep2_front
        P.update(m8_ep2_front.build(P))
    return P

if __name__ == '__main__':
    ep = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    for k, s in build(ep).items():
        print(f'{k:16s} {len(s.v):4d} v {len(s.f):4d} f  sharp {len(getattr(s, "sharp", []))}')
