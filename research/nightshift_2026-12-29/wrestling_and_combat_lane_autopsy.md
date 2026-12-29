# Combat, Ragdoll & Pro-Wrestling Lane Autopsy (2026-12-29)

**Sources:**
- `data/lane_combat.md` (queries: `boxing`, `wrestling`, `mma`, `ragdoll fight`; 119 unique games enriched, 2026-12-29 09:50 UTC)
- `data/lane_wrestling.md` (queries: `wrestling`, `pro wrestling`, `ragdoll wrestling`, `wrestling empire`, `slap battle`, `chair fight`; 145 unique games enriched, 2026-12-29 10:06 UTC)
- Longitudinal baseline from Daniel's vault: `vault/Markdown/92 - Game Library/_Wave - Crash physics and engine sims 2026-12.md` (snapshots `2026-12-04` and `2026-12-16`).

## 1. Lane Health Summary

| Lane Audit | Queries | Unique Enriched | Combined Live CCU | Top-3 Share | Active Kings (`>=5K`) | Mid-Tier (`500–4,999`) | 90-Day Launches | 90-Day Survivors (`>=500`) | Graveyard (`>=100K` visits, `<100` CCU) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Boxing / MMA / Ragdoll Fight | 4 | 119 | 304,718 | 48.5% | 12 | 30 | 87 | **36 (41.4%)** | 39 |
| Wrestling / Brawl / Chair / Slap | 6 | 145 | 502,540 | 45.7% | 20 | 37 | 75 | **40 (53.3%)** | 48 |

**What the macro numbers say:**
- Both lanes have **healthy dispersion** (`45.7%` and `48.5%` Top-3 share, well below monopoly lock-in) and **30 to 37 mid-tier survivors** sitting at `500–4,999` CCU.
- A massive **41% to 53% of 90-day launches** in search results still hold `>=500` CCU. Demand for physical combat is active right now, not dead.
- **Note on Daniel's rules:** `memory/roblox-concept-graveyard.md` (line 81) confirms Daniel explicitly corrected the earlier note on 2026-12-10: **Ragdoll is OPEN (never banned).**

## 2. 25-Day Longitudinal Check (`Dec 4` -> `Dec 16` -> `Dec 29`)

Comparing the exact ragdoll combat titles logged in `_Wave - Crash physics and engine sims 2026-12.md` against today's live API numbers (note: Dec 4 and Dec 29 were pulled off-peak NA night/early morning UTC, while Dec 16 was pulled midday NA winter-break peak, roughly ~1.3x to 1.45x higher baseline):

| Game | PlaceId | Age (Dec 29) | CCU Dec 04 | CCU Dec 16 (midday) | CCU Dec 29 (off-peak) | Like % Trend (Dec 16 -> Dec 29) | Trajectory Verdict |
|---|---:|---:|---:|---:|---:|---|---|
| Hyper Realistic Ragdoll | [101277003916102](https://www.roblox.com/games/101277003916102) | 61d | 55,518 | 90,625 | **100,378** | 91.6% -> 91.5% | **Still Climbing** (beat midday peak at off-peak!) |
| Half Ragdoll | [123731982401408](https://www.roblox.com/games/123731982401408) | 16d | - | - | **42,714** | 76.0% | **New Wave Leader** (#1 Console Action) |
| Ragdoll Prison | [92528719214375](https://www.roblox.com/games/92528719214375) | 27d | - | 25,216 | **21,819** | 58.9% -> **63.7%** | **Holding Strong + Quality Improving** |
| Ragdoll Soccer | [106931373443671](https://www.roblox.com/games/106931373443671) | 77d | 13,464 | 52,828 | **21,749** | 78.8% -> 79.4% | Settling after viral spike (still up vs Dec 4) |
| Half Punch | [73547227876007](https://www.roblox.com/games/73547227876007) | 64d | - | - | **16,666** | 91.9% | **Sustained Earner** (#12 Con / #30 Mob Earning) |
| Fight 100 Ragdolls | [100004149878976](https://www.roblox.com/games/100004149878976) | 16d | - | - | **13,494** | 79.2% | **New Breakout** (compact diner prop-brawl) |
| Ragdoll MMA Club | [130651619661025](https://www.roblox.com/games/130651619661025) | 41d | 8,696 | 11,489 | **9,825** | 77.8% -> **80.1%** | **Rock Solid Retention** (+13% vs Dec 4) |
| Ragdoll Wars! | [123701727018513](https://www.roblox.com/games/123701727018513) | 73d | 5,503 | 8,709 | **6,923** | 92.7% -> 91.4% | **Holding + #76 US Mobile Top Earning** |
| Realistic Ragdoll MMA | [124780003623150](https://www.roblox.com/games/124780003623150) | 54d | 7,267 | 8,256 | **5,139** | 76.4% -> 76.6% | Slow fade (-29% vs Dec 4) |
| [UPD] Ragdoll MMA | [76205942520539](https://www.roblox.com/games/76205942520539) | 70d | - | - | **31** | 54.3% | **Dead Clone** (24.6M visits -> 31 CCU) |

**Key Longitudinal Takeaway:**
Generic ragdoll sandboxes fade or get moderated, while **framed ragdoll games with a clear setting, role, or progression wrapper** (`Ragdoll Prison`, `Ragdoll MMA Club`, `Half Punch`, `Fight 100 Ragdolls`, `Ragdoll Wars!`) are **holding or growing** 30 to 75 days post-launch!

## 3. The Pro-Wrestling / MDickie Vacuum (Observed Fact)

Look at the top 20 results returned for `wrestling`, `pro wrestling`, `ragdoll wrestling`, `wrestling empire`, `slap battle`, `chair fight` (`data/lane_wrestling.md`):
- **Total combined CCU:** `502,540` across 145 games.
- **Number of pure pro-wrestling / ring-chaos games in the Top 20:** **ZERO (0 of 20).**
- Every top result is general ragdoll sandbox, MMA, street fighting, battlegrounds, or slap/bed/chair minigames.
- **Where are the actual wrestling games?** All sitting in the graveyard or sub-2K tier:
  - `Wrestling Legends` ([104243526201936](https://www.roblox.com/games/104243526201936)): `76.7M` visits -> **97 CCU** (77.6% likes).
  - `Sumo Wrestling Simulator` ([14021953565](https://www.roblox.com/games/14021953565)): `90.9M` visits -> **41 CCU** (88.9% likes).
  - `WWE 26 Roleplay` ([9431517274](https://www.roblox.com/games/9431517274)): `29.6M` visits -> **71 CCU** (88.7% likes).
  - `WWE / Entrance Practice` ([7933711027](https://www.roblox.com/games/7933711027)): `17.2M` visits -> **47 CCU** (87.3% likes).
  - `Build A Wrestling Show!` (logged in vault Dec 19): ~1,960 CCU (tycoon/manager, not physics brawler).

**Why this matters for Daniel's MDickie *Wrestling Empire* question:**
1. **`Ragdoll Prison` (`21.8K` CCU, 27d) ALREADY proved the MDickie *Hard Time* formula on Roblox:** Instant character/sentence card -> compact building map -> limb-injury silhouette HUD -> NPC rival/friend dialogue -> 5-slot backpack of grab-and-hit props -> solo-first (`MaxPlayers=1`) with optional Online button.
2. **`Fight 100 Ragdolls` (`13.5K` CCU, 16d) ALREADY proved the "hit people with chairs/tables/props" chaos loop:** 70+ grab objects in a tiny compact venue (a single diner!) + 21 weapon passes (`5–1,499 R$`).
3. **Yet NOBODY has fused that exact modern Roblox ragdoll engine + compact arena + chair/table/ring-rope chaos + NPC rival career into a Pro Wrestling / Boxing Entertainment game.** The old wrestling games (`Wrestling Legends`, `WWE 26 RP`) are outdated R6/simulator relics from 2 to 5 years ago.

## 4. Burned-Out Graveyard Warnings (What Kills Combat Games)

Across the 48 graveyard corpses in `lane_wrestling.md` and 39 in `lane_combat.md`, four clear killers repeat:
1. **Gore / Blood Branding -> Moderation Takedown:** As documented in `_Wave - Crash physics`, **6 of 11 dropped ragdoll games** between Dec 4 and Dec 16 became `[TITLE UNAVAILABLE]` (moderated/deleted), heavily concentrated in blood-emoji (`🩸`) and `Bloody` / `Destruction` titles. **Rule:** Never use gore/blood icons or titles; lean into cartoon physics impact, stars/dizzy VFX, and bone/band-aid comedy.
2. **One-Action Click/Stat Simulators -> Steep Collapse Despite 95% Likes:** `Power Slap Simulator` (`124.1M` visits, **95.3% likes** -> `5` CCU), `Knockback Battles!` (`18.0M` visits, **96.4% likes** -> `0` CCU), `Boxing Battles` (`36.0M` visits, **95.5% likes** -> `52` CCU). Repeating one tap/lift action with bigger numbers dies fast.
3. **PvP-Only Pad Queues -> Empty Server Death Spiral:** `BONK! Ragdoll Boxing` (`15.1M` visits, **93.3% likes** -> `41` CCU, `0.50%` first-badge rate). Without solo AI fights or solo-first story/career progression, small servers kill the session in 30 seconds.
4. **Low-Effort Clones of Live Hits:** `[UPD] Ragdoll MMA` (`76205942520539`, `24.6M` visits, `54.3%` likes -> `31` CCU) vs. `Ragdoll MMA Club` (`130651619661025`, `41.3M` visits, `80.1%` likes -> `9,825` CCU). Same premise, wildly different polish, lobby speed, and monetization structure.
