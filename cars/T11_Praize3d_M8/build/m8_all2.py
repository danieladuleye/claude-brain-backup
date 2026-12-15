"""episode 2 build (body + episode 2 parts + bumper), for overlay.py which calls build() with no arguments"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m8_all

def build(): return m8_all.build(2)
