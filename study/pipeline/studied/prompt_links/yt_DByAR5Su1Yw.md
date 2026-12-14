STUDIED 2026-12-14
# Video Study: `DByAR5Su1Yw` — I Told Claude to "Make it better" 100 Times (It Went Too Far)
- **URL:** https://www.youtube.com/watch?v=DByAR5Su1Yw
- **Channel:** Nate Herk | AI Automation (`@nateherk`, 1,170,000 subscribers)
- **Uploaded:** 2026-10-30 | **Views:** 998,525 | **Likes:** 8,843 | **Comments:** 253
- **Duration:** 830.2s (`13:50`) | 1280x720 | **Transcript:** `DByAR5Su1Yw.en-orig.vtt` | **Sheets:** 7 @ 1/15 fps
- **Tools & Links:** Claude Code (`Sonnet 5.5` medium vs `Opus 5.5` medium), clean-room harness (no skills, no `CLAUDE.md`, no plugins, no memory), Playwright/browser screenshots, `ScrollCraft` free opt-in skill (`app.aiautomationsociety.ai/optin/scrollcraft/`)

## What the frames show (Beat Table)
| Time | Beat | What is shown on screen |
|---|---|---|
| `0:00–1:57` | Experiment Setup | Ugly yellow HTML page (`Bean There Coffee`, `0:00`); prompt forcing `"Make one bold change that improves conversions or the look and feel... You must ship a change every time"` (`0:30–1:15`); clean-room rules (`1:30`) |
| `1:58–7:07` | Sonnet 5.5 (100 Rounds) | Custom tracker UI (`1:45`): Round 1 mobile/hero photo (`2:45`), Round 7 menu photos (`3:15`), Round 24 AI video background (`4:15`), Round 32 natural-language order form (`4:30–5:00`), Round 65–100 minor font/nav churn (`5:15–7:00`) |
| `7:08–7:29` | Sponsor/Lead Plug | `ScrollCraft` email opt-in page (`7:15`) |
| `7:30–12:00` | Opus 5.5 (100 Rounds) | Round 1 editorial coffee layout (`7:45`), Round 7 hero video + roast selector (`8:15`), Round 15 SMS QR-code ordering (`8:45`), Round 32 2D mood-drag canvas + seating map (`9:45–10:15`), **Round 100 bloat** (`10:45–11:45`: broken pumpkin-carving game, broken Spanish toggle, caffeine sleep graph, bring-your-own-thermos oz calculator, heavy upsells) |
| `12:03–13:49` | Final Stats & Lessons | Side-by-side table (`12:00–12:30`) and bullet conclusions (`12:45–13:15`) |

## Verified Benchmark Table (`12:00–12:30`)
| Metric | Sonnet 5.5 (Medium) | Opus 5.5 (Medium) |
|---|---|---|
| Run time | `1h 51m` | `8h 31m` (`4.5x` slower) |
| API-equivalent cost | `$21.93` | `$136.63` (`6.2x` costlier) |
| Final codebase size | `2,724 lines` | `~21,000 lines` |
| AI images / videos | `13` / `2` | `54` / `3` |
| First AI video milestone | Round `24` | Round `7` |
| Self-screenshots inspected | `491` | `1,115` |
| **Web searches performed** | **`0`** | **`0`** |

## Key Conclusions (`12:45–13:15`)
1. **"Innovate" without a vision turns into adding:** Nothing in an open-ended improvement loop rewards deleting clutter or stopping at good enough; Opus bloated to 21k lines and broke its own features.
2. **Models take metrics literally:** `"Improves conversions"` made both models add aggressive upsells, countdown scarcity, and ordering modals everywhere.
3. **Zero external curiosity by default:** Across 200 combined rounds, **neither model used web search once** (`0` searches) even though web search/fetch was enabled — they only inspected their own localhost screenshots (`491` and `1,115` times).

## What's worth stealing for Daniel
- **Never run unbounded "make it better" loops on Roblox systems or UI:** Cap iteration loops, define explicit **done criteria + simplicity/deletion checks**, and force external reference checks (like Daniel's `roblox-ui-styles` / real top-earning refs) instead of letting Opus invent 21,000 lines of feature creep.
- **Use Sonnet/cheaper tiers for steady refinement; reserve Opus for hard architecture** — and always guard against upsell/UI bloat.
