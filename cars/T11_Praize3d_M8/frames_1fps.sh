#!/usr/bin/env bash
# Every second of an episode as a 960-wide JPEG (s_00001.jpg = 0:00), GPU (CUDA) AV1 decode in 4 parallel chunks.
# Usage: frames_1fps.sh EPISODE_DIR     (expects EPISODE_DIR/v.mp4, writes EPISODE_DIR/f1/)
E="$1"; FF=$(ls ~/.vscode/extensions/kilocode.kilo-code-*/bin/ffmpeg.exe | tail -1)
mkdir -p "$E/f1"
DUR=$("$FF" -hide_banner -i "$E/v.mp4" 2>&1 | sed -n 's/.*Duration: \([0-9:]*\).*/\1/p' | awk -F: '{print $1*3600+$2*60+$3}')
N=4; STEP=$(( (DUR + N - 1) / N ))
for k in $(seq 0 $((N-1))); do
  S=$((k*STEP))
  "$FF" -loglevel error -y -hwaccel cuda -ss $S -t $STEP -i "$E/v.mp4" -vf "fps=1,scale=960:-2" -q:v 3 -start_number $((S+1)) "$E/f1/s_%05d.jpg" &
done
wait
echo "FRAMES $(ls "$E/f1" | wc -l) of ${DUR}s"
