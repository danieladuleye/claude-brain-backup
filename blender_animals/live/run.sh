#!/bin/bash
# usage: run.sh script.py [timeout_s]  -> prints outbox json
D=~/claude-brain-backup/blender_animals/live; n=job_$(date +%s%N); cp "$1" "$D/inbox/$n.py.tmp" && mv "$D/inbox/$n.py.tmp" "$D/inbox/$n.py"
t=${2:-120}; for i in $(seq 1 $((t*4))); do [ -f "$D/outbox/$n.json" ] && { cat "$D/outbox/$n.json"; rm "$D/outbox/$n.json"; exit 0; }; sleep 0.25; done; echo TIMEOUT
