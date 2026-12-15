#!/bin/bash
# ov_bump.sh MODULE OUT  -> overlay a build module on his finished-bumper frames (front 3297.5, side 3296.5) and the
# hood/fender stage frames (side 1604.5, top 1598.5, front 1594.5)
B=C:/Users/Eriol/claude-brain-backup/cars/T11_Praize3d_M8/build
cd "D:/Assets/05 Guides and Research/Car Tutorials/T11_Praize3d_M8/01_ext1_roof_hood_bumper" || exit 1
py -3.14 -I $B/overlay.py "$PWD" "$B/$1" "bp/$2" \
  "front:bp/full_3297.5.png:241:986:0.756:-0.756:0,80,1515,960" \
  "side:bp/full_3296.5.png:3739:991:0.756:-0.756:300,80,1515,960"
