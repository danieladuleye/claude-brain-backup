---
name: laptop-health-check
description: "Daily read-only laptop health check (scheduled task daily-laptop-health, 10am) and the script/report folder it uses"
metadata:
  node_type: memory
  type: project
  originSessionId: 5048f450-4330-4452-8714-131751e6d58d
  modified: 2026-11-21T05:16:14.520Z
---

Daniel asked 2026-11-19 for a daily laptop check (performance, wifi speed, drivers, everything). Set up as scheduled task `daily-laptop-health` (10:00 daily, bypass mode) running `C:\Users\Eriol\laptop-health\check.ps1`, which saves `laptop-health\reports\YYYY-MM-DD.txt`. Read-only; the task only reports and suggests.

Laptop: HP OMEN 16-am0xxx, Core 7 240H, RTX 5060 Laptop, 16 GB RAM, Samsung 1 TB C: + 465 GB D:.

Baseline 2026-11-19: C: only 7% free (Temp 21 GB, D: 89% free and nearly unused), RAM 92% used with ~10 GB pagefile, 4 pending Windows Update items (3 drivers), 39 winget upgrades, 1 Kernel-Power 41 that week. Wifi on campus `airuc-guest` = ~11 Mbps down despite 286 Mbps link, that's network throttling not the laptop.

D: is actually the external USB hard drive (JMicron, "External HDD"), not internal; archive goes in `D:\Laptop Archive`.

Cleanup 2026-11-20 (on his yes): deleted NVIDIA DXCache (29 GB, regrows from games), D3DSCache, CrashDumps, temp older than a day (skipping `Temp\claude`); moved Videos\Discord Clips + NVIDIAFortnite to `D:\Laptop Archive\Gameplay Captures`; turned off startup for Roblox tray, utweb, Opera assistant, Chrome autolaunch, Epic Playtime, Ollama via StartupApproved (Task Manager toggle, reversible). Left alone: `Documents\ChatGPT\Youtube Channel\.git` is 38.7 GB of committed video (active project), OneDrive. Freezing cause = RAM 96% (16 GB): Claude ~3 GB across sessions, Chrome, OneDrive 1.1 GB, Discord, ChatGPT, Steam; each Claude session also spawns its own MCP node set.

**Why:** he wants the laptop kept optimal without babysitting it.
**How to apply:** fixes (deleting temp, updates, startup items) only on his yes in a chat; never change system settings.
