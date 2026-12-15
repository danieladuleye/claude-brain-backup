#!/bin/bash
# grab.sh EPDIR OUTPREFIX t1 t2 ...  -> full-res frames OUTPREFIX<t>.png (relative to EPDIR)
E="$1"; P="$2"; shift 2
FF=$(ls ~/.vscode/extensions/kilocode.kilo-code-*/bin/ffmpeg.exe | tail -1)
cd "$E" || exit 1
for t in "$@"; do "$FF" -loglevel error -y -hwaccel cuda -ss "$t" -i v.mp4 -frames:v 1 "${P}${t}.png"; done
echo done
