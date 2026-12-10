---
name: trendwatch-tool
description: "TrendWatch — free zero-usage Roblox chart + news monitor at Documents\\Assets\\01 Projects\\TrendWatch; scheduled every 6h, read today.md before any idea research."
metadata:
  node_type: memory
  type: reference
  originSessionId: 851f417b-b08e-4b4c-a9e7-c941bc4bb760
  modified: 2026-12-04T23:06:13.706Z
---

Built 2026-12-04. Lives at `C:\Users\Eriol\Documents\Assets\01 Projects\TrendWatch\`.

- `watch.py` pulls all 5 Roblox charts (computer+phone, us+gb), snapshots to `snapshots/`, diffs vs a ~24h-old snapshot, flags new games (<=60d) and decayers, pulls Google News roblox buzz, writes **`today.md`**.
- Runs itself via Windows Task Scheduler task **TrendWatch** every 6h (`run.bat`). Uses ZERO Claude usage — plain Python, public endpoints, no keys.
- **Read `today.md` first before any chart/idea research** instead of pulling charts live; it builds real multi-day trend data the live pulls can't.
- Reddit JSON blocks server IPs (403), so news comes from Google News RSS instead.

**Why:** Daniel wants idea research that doesn't burn usage, and strategy shifted (2026-12-04, Tizzy tweet) to catching short-term front-page waves fast rather than one long-term game — so an always-on EXPLODE-lane radar matters. See [[chart-study-2026-11-15]], [[success-formula]].
