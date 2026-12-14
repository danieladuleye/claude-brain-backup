STUDIED 2026-12-14
# Roblox Shorts promo postmortem (`Draw It Blind`): 5k views -> 11 visits (search collision & empty servers)
2:54 (174.2s) long, 30 fps. Honest indie postmortem running daily YouTube Shorts + TikToks (`"Day 1–6 promoting my Roblox game"`) and diagnosing why 5,000+ video views yielded only 11 game visits.

## What the frames show
- **0:00–0:59 (Daily Shorts/TikTok grind):** tracks YT Studio (`2k -> 1.2k -> 400` views, `0:00.0–0:29.8`) and TikTok Studio (`0:44.7`), spending longer animating a talking avatar intro (`0:14.9`) than gameplay.
- **1:29–2:29 (`11 Visits` diagnosis):** shows search results ranking **`Draw It Blind` #3 behind `Blind Draw`** (`1:44.4`), empty `1/8` multiplayer servers (`"It's still dead"`, `2:29.2`) causing instant 10-second bounces, and concludes: **buy Roblox Sponsored Ads**.

## Technique (my words)
1. **Check Roblox Search before naming your game:** picking a word-swapped clone title (`Draw It Blind` vs top-ranking `Blind Draw`) feeds your organic search traffic straight to the competitor.
2. **Never launch a multiplayer-only game without solo bots / practice fallback:** early ad/video clickers who join an empty `1/8` lobby bounce in 10 seconds, tanking playthrough rate and playtime before the algorithm ever seeds lobbies.
3. **Use native Roblox Sponsored Ads to kickstart real DAU & funnel data rather than grinding low-intent 2am Shorts.**

## What I take / fix
- **Always add AI bots / instant solo fallback (`Bot Arena` / NPC opponents) for any PvP/party game at launch** so `1/8` servers still feel alive immediately (`2:29.2`).
- Verify exact **Roblox Search uniqueness** before finalizing a game title, and save organic Shorts for *proven* hooks rather than initial cold traffic.
