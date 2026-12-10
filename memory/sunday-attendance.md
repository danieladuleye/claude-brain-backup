---
name: sunday-attendance
description: "Sunday school QR check-in web app — local Node server, offline-capable, saves to CSV"
metadata: 
  node_type: memory
  type: project
  originSessionId: e4e9f3e1-4b32-41aa-a2ec-766995151632
---

QR-code attendance app for Sunday school ("who comes every Sunday"). Built 2026-07-12 at `C:\Users\Eriol\sunday-attendance\`.

**Decided design** (from the user): self-scan on people's OWN phones, custom app the user owns, internet availability unknown. Chosen solution: a **local Node HTTP server** (zero npm deps, uses only `node:http`/`node:fs`/`node:os`) that runs on a laptop; phones reach it over the same WiFi or the laptop's Windows Mobile Hotspot (stable address `http://192.168.137.1:8080/`). Works with NO internet. Data saved to `data/attendance.csv` (one row per check-in, server-stamped date+time).

Files: `server.js` (port 8080; routes `/`, `/admin`, `/api/checkin`, `/api/today`, `/api/all`, `/api/export`), `public/checkin.html` (phone form: name, group dropdown, first-time box), `public/admin.html` (live count + "every-week regulars" tab counting distinct Sundays per name + CSV download), `public/style.css`, `start.bat`, `README.md`.

Tested working end-to-end (check-in saves, blank-name rejected, same-name-today flagged `alreadyIn`).

**Offered but not yet built:** in-app QR generation, admin password, name auto-suggest from prior attendees, a true cloud version reachable from anywhere.

Note: contrasts with the user's usual [[human-code-style]] Roblox work — this is a standalone web app. Mobile-first UI matters here too (cf. [[target-all-platforms]]).
