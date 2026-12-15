"""body + bumper together (for overlays and the Blender build)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m8_body, m8_bumper

def build():
    P = m8_body.build(); P.update(m8_bumper.build()); return P
