---
name: steal-guard-ladder
description: "Steal's guard speed ladder — the per-district chase speeds that gate strip progression, and why a thin margin reads as a broken chase"
metadata: 
  node_type: memory
  type: project
  originSessionId: 09e71787-47a3-4d60-928d-8902da44721f
  modified: 2026-07-31T19:50:13.575Z
---

The guards on Steal's strip ([[steal-game]]) each run at **their own district's speed**, and that ladder IS the progression gate — you cannot walk deeper than your legs allow. Before 2026-07-31 every guard shared one flat `ChaseSpeed = 34`, so the man outside shop 6 was no more dangerous than the man outside shop 1 and both just trailed behind an upgraded player.

`GuardConfig.ChaseSpeeds = { 30, 45, 60, 75, 90, 105 }` — **guard N = 15 + 15N**. Against `SpeedConfig` (Base 22 + Step 5 × 20 levels → 22…122) you clear district N at speed **level 3N-1** and beat him by exactly 2:

| guard | chase | thief chase | clear at |
|---|---|---|---|
| 1 | 30 | 33.6 | lvl 2 (32) |
| 2 | 45 | 50.4 | lvl 5 (47) |
| 3 | 60 | 67.2 | lvl 8 (62) |
| 4 | 75 | 84.0 | lvl 11 (77) |
| 5 | 90 | 100.8 | lvl 14 (92) |
| 6 | 105 | 117.6 | lvl 17 (107) |

Level 20 (122) is the endgame where nobody on the strip can touch you.

**The law worth keeping: the MARGIN matters as much as the gate.** A guard a hair faster than you never actually closes — he trails at a fixed distance, which reads as a *broken chase* rather than a threat. Under-levelled you want to be a good 13 studs/s slower than the man behind you so he is on you in a couple of seconds. That is why the ladder steps by 15 rather than tracking the player's speed.

`ThiefChaseBonus = 1.12` — robbing his shop costs **one more speed level than walking past it** (clear at 3N-1, rob at 3N). `ReturnSpeedFor()` is 0.7× his chase with the old 26 as a floor, because a strip-6 guard sprinting at 105 and then ambling home at 26 looks broken. The walk home stays slow on purpose: while he is off his post that district is open to everyone else.

Wired in `GuardService` via `state.chaseSpeed` / `state.returnSpeed`, cached in `setup()` off `tonumber(guard.Name:match("%d+"))`. The walk animation playback derives from `state.moved`, so faster guards get faster feet for free.
