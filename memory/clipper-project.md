---
name: clipper-project
description: "The \"clipper\" auto-clipping app the user is building for a YouTube clip channel"
metadata: 
  node_type: memory
  type: project
  originSessionId: 3ebbb739-fc0c-49bb-b754-a75fc99cabde
---

User is vibecoding an auto-clipping app at `C:\Users\Eriol\clipper` to clip the
"interesting" moments out of stream VODs and post them to YouTube (goal: grow a
clip channel / make money).

Scope decided: support YouTube + Twitch + Kick. Detector = audio loudness spikes
(works on all sources, via ffmpeg ebur128) + chat-rate spikes (YouTube live_chat
works now; Twitch/Kick chat are stubbed hooks in detect.py).

**Why:** user is a beginner-ish hobbyist ("vibecode"), wants something concrete
that produces clips, taste-in-the-loop rather than fully automated.
**How to apply:** keep it simple and runnable; VOD-first not live; next moves are
Twitch chat replay, Whisper captions, vertical Shorts polish, auto-upload.
