STUDIED 2026-12-14
# Master Synthesis: 5 Tweets + 14 YouTube Videos (2026-12-14)
All 5 tweets and all 14 YouTube videos were pulled with real stats/replies/transcripts and inspected visually via timestamped contact sheets (and full-res frames where small text appeared).

## 1. Signal vs. Hype Audit (All 19 Sources)

### 5 X / Twitter Posts
| Handle / ID | Topic & Stats | Verdict & Real Takeaway |
|---|---|---|
| `@NAAGStudio` (`2131475573570732430`) | `6-8% CTR` Roblox thumbnail skill (`42.2k` views, `114.4x` reach, `2.06` bkmk/like) | **Partially real:** `6.7%` CTR on `32.7k` impressions shown, but replies confirm it isn't truly "automatic" (needs high effort + contrast fixes). Funnel to Discord + `Intelfy-Co/virality-skills`. |
| `@NAAGStudio` (`2131083111928660301`) | Scraped `7,882` Roblox thumbnails (`43.4k` views, `117.6x` reach, `2.56` bkmk/like) | **Research hook** for the repo above; key idea is comparing top vs low performers *within the same genre*. |
| `@whothefukboris` (`2131510751453925720`) | "Free 3D animation pack" (`235k` views, `4,377` bkmks = `2.45x` likes) | **HYPE / MISATTRIBUTED:** Attached video has `"Zelva"` on the flip phone (`1:02`, `1:18`, `1:36`) and `"Z"` on the hoodie — it's `@zelvastudio`'s studio short, NOT Claude+Blender output. |
| `@finnardley` (`2131719018994139469`) | 1-shot Kurzgesagt coded video via GPT-6.3 Astra (`403.5k` views, `2,667` bkmks) | **Real tech, hyped claim:** Genuine 49s continuous coded vector video (`15 min`, `20%` of 5h `$20` plan on `xhigh` + ElevenLabs). Close visually, weaker pacing/SFX than real Kurzgesagt; `finnardley.com/plugin` flagged as dark-pattern funnel. |
| `@sammy_capital` (`2132195784456331573`) | Codex for Open Source Pro kit (`92.9k` views, `1,095` bkmks = `2.49x` likes) | **Legit guide:** `openai.com/form/codex-for-oss` (6 mo Pro + credits for active OSS maintainers). `$1,200` assumes `$200` tier; checklist + "claim -> source table" prompt is worth keeping. |

---

## 2. Top Reusable Workflows for Daniel

### A. AI 3D Modeling & Stylized Maps (`qB1KBbq8-tM`, `hgGt8KfL-jQ`, `uwIY2SN4zoI`)
1. **Never let an AI nudge vertices blind — use deterministic Python rebuild scripts (`qB1KBbq8-tM`, `uwIY2SN4zoI`):**
   - Calibrate your style on **1 hero prop** step-by-step first, then codify the rules + closed-mesh checks + side-by-side reference render comparison into a reusable skill.
   - Generate a **4-view turnaround sheet (`hero / front / side / back`)** before Blender scripting (`hgGt8KfL-jQ`).
   - Save a copy via `bpy.ops.wm.save_as_mainfile` before clearing scenes, and enforce triangle/part budgets (caught a `113,000`-vertex leaf tree in `qB1KBbq8-tM`).
2. **Blocky "Voxel" Simulator Rules (`hgGt8KfL-jQ` `FREE VOXEL BUILD PROMPT v1.1`):**
   - `"Voxel"` = chunky faceted style (`60–160 named parts`, faceted 8–10 sided lofts, flat solid 1-material-per-color shading, big edge fur/flame tufts), **NOT** thousands of unit cubes or smooth subdivided blobs.
3. **Stylized Map Pipeline (`uwIY2SN4zoI` — YorusDevs):**
   - **Concept art anchor first** -> **8-stud grid graybox + 24-bot lane/sightline test** (*"Fair first, pretty after"*) -> **183 parametric `build()` + `paint()` Python recipes** (`5,946` pieces in 7s, `864` approved Studio uploads) -> **5 Watercolor Rules:** one color family per material, flat base, angled `+1` step value strokes (varied per wall), **lavender** under-ledge AO (never gray), **matte zero-shine** materials.
   - Cull decorative props (`jars, cushions`) on low graphics while keeping gameplay cover identical across devices; fix Roblox's skybox face flip/rotation when cutting a painted panorama.

### B. Avoiding Unbounded Agent Loops (`DByAR5Su1Yw`)
- Across 200 "Make it better" rounds (`Sonnet 5.5` vs `Opus 5.5`), **neither model searched the web once (`0` searches)**.
- `Opus 5.5` took `4.5x` longer (`8h 31m`), cost `6.2x` more (`$136.63` vs `$21.93`), and bloated to `~21,000` lines until it broke its own UI and spammed upsells.
- **Rule:** Cap iteration rounds, inject external references/skills explicitly, and require a simplicity/deletion check.

### C. Coded Video, Trailers & Motion Graphics (`msgzWF9VFqo`, `exJn2LHEk0I`, `2131719018994139469`)
- **GPT-6.3 Astra (`High` in Work/Codex)** beat `Claude Opus 5.5` `4–0` on 3D depth, lighting, and creative direction (`exJn2LHEk0I`) and beat `Gemini 4 Hydrogen` `2–1` on cinematic shaders & Roblox story shorts (`msgzWF9VFqo`).
- **Two critical prompt tricks from `msgzWF9VFqo`:**
  1. **Playwright/Puppeteer self-check loop:** Have the agent render the `.html` / Remotion build, screenshot `t = 1, 6, 11, 16, 19s`, compare against reference, and fix twice before handing off.
  2. **Describe visuals instead of brand names:** Astra refused `"Crossy Road"` by name (`Gemini 4 Hydrogen` didn't), so describe camera pitch (`55°`), voxel style, and palette swatches instead.
- **Don't burn quota on `Extra High / Max / Ultra`** unless needed (`High` used `0.10%–0.18%` of `$200` Pro weekly quota per 15–30s clip).

---

## 3. Roblox Growth, Onboarding, Ads & Monetization Playbook (`UB1Pv-mw7jc`, `-EJ457DvSwM`, `kIrje9TVTOU`, `JNEWJkjLzNw`, `RxtdMSGTJf4`, `8px0Q9J9v-4`, `YCyD6LmvUVc`)

### Hard Platform Realities (`JNEWJkjLzNw`)
- **DevEx math:** Roblox takes `30%` marketplace fee -> you keep `70%` -> **`$0.0038`/earned Robux** standard (`$3.80/1k`, min `30,000` earned Robux = `$114`, once/month) or **`$0.0054`/earned Robux** on eligible US 18+ spend.
- **16+ Evaluation Gate:** New games are hidden from `<16` players until reaching **`250` unique plays by highly engaged age-checked users within 60 days** — don't judge kids-game ads while still gated at 16+!
- **Real earnings vs clickbait:** Aura (`-EJ457DvSwM`) personally made **`$15,318.27`** (`4.03M` payout Robux across 30+ rapid games, team gross ~$30k–$45k, most now dead); Tap (*Incremental Piece*) legitimately made **`~$7,000–$7,200`** (`1.9M` Robux) at `100` peak CCU by targeting older spenders + `$200–$700+` ad backing; `c dev` lost **`-$209`** net (`4,167` Robux vs `$225` ads) with 29k lines of pure AI code.

### Idea Scouting (`UB1Pv-mw7jc`)
1. `roterminal.co` **non-branded high search volume (`300k–500k+`)** -> Roblox search autocomplete -> fill missing genre.
2. **itch.io (`New & Popular -> Godot/Unity`)** -> catch sticky loops before Steam -> differentiate on Roblox with bolder packaging.
3. **Top themes + missing genre** / **Rising game types cross-referenced with RoTrends game count** (low supply, high demand).
4. **Port a proven `+1` or physics-sandbox mechanic onto a new progression spine** (e.g., `+1 Spider Arm` -> `Steal with Spider Arms`, `Fling Things and People` -> `Fling Arena`).

### First-3-Minutes Onboarding Checklist (`8px0Q9J9v-4`, `kIrje9TVTOU`)
1. **Strip `task.wait(5)` from `ReplicatedFirst` loading screens**; enable `Workspace.StreamingEnabled = true` on big maps (test scripts!).
2. **Match thumbnail promise in `<60s`** (Discovery penalizes highly mismatched thumbnails).
3. **Spawn facing the objective (`kIrje9TVTOU`) with starter gear/cash (`~5s` on phone from load to core action)**.
4. **Timed Hints (`11s` highlight only if stuck) + Contextual Tutorials** (explain Shop only when they can afford something; Pets only on first pet).
5. **First win `<30s`** with juicy audio/VFX + first upgrade `<60s`.
6. **Minute-2 goal visibility:** Persistent next-goal bar + locked rare egg/zone preview so players don't ask *"Okay, what now?"*.

### Sponsored Ads & Algorithm Levers (`RxtdMSGTJf4`, `YCyD6LmvUVc`, `JNEWJkjLzNw`)
- **Game page video is mandatory:** Tap saw **`300/400` (`75%`)** play conversion with a game-page video vs **`25/1,000` (`2.5%`)** without!
- **Two-phase Sponsored Ads (`Plays` + `All players`):**
  - *Phase 1 (Thumbnail test):* `5 Ad Credits` lifetime / `2 days` across 4–5 (or top 10 of 100) thumbnails -> pick `10–13%+ CTR`.
  - *Phase 2 (Audience seeding):* `20 Ad Credits/day` for `7 days` -> watch `Top sources -> Home Recommendation` overtake ads and `Impressions by thumbnail` climb.
- **The Big 3 Algorithm Targets (Simulation ~1K CCU ~84th pct benchmark):**
  - `Average playtime`: **`~23+ min`** (boost via granular `10s/20s/.../5m` funnels + `20-min` countdown reward).
  - `Payer conversion`: **`~1.4%+`** (boost via physical in-world 3D gamepass/product pads near spawn + affordable utility passes for older spenders).
  - `Day 7 retention`: **`~2.5%+`** (boost via daily 24h rewards, offline earnings, and weekly Notify-Me live events).
- **Localize fast:** Check `Analytics -> Demographics` — when non-English >50% (e.g., `57.6%` in Arow's screenshot: Spanish `19.6%`, Indonesian `9.6%`, Arabic `5.5%`, Portuguese `5.4%`), translate all UI immediately.

---

## 4. Exact GitHub Repos & Tools Mentioned (Scan with SkillSpector Before Use!)
- **Blender Skills:** `https://github.com/arthur-pedro/blender-object-bundle` (MIT — 3 Blender modeling skills + `.claude-plugin`, verified in `qB1KBbq8-tM`) — **scan with SkillSpector first**.
- **Roblox Thumbnail Skill:** `https://github.com/Intelfy-Co/virality-skills` (from `@NAAGStudio`) — **scan with SkillSpector first** (also `https://intelfy.co/library`).
- **Game Engine Repos (`rIWmppww07s`, mostly Godot/C++/Unity/Unreal):**
  - `https://github.com/jrouwe/JoltPhysics` (Jolt Physics)
  - `https://github.com/TokisanGames/Terrain3D` (Godot 4 C++ MIT terrain)
  - `https://github.com/effekseer/Effekseer` (MIT particle VFX tool — useful if exporting flipbook sprites)
  - Voxel Tools (`Zylann/godot_voxel` for Godot) & Recast Navigation (`recastnavigation/recastnavigation` — shown in demo, URL not printed on card)
- **Unverified reply mention (`2131510751453925720`):** `https://github.com/wrong-nebula/sculta` — **scan/audit before touching**.
- **Web/Research Tools:** `roterminal.co`, RoTrends, `itch.io`, `openai.com/form/codex-for-oss`.
- **Paid/Sponsored/Gatekept Tools to Treat Skeptically:** RoPilot (`ropilot.ai`), ForgeGUI (`forgegui.com`), Whimsica Discord `$5` Voxel Kit, `whothefukboris.com`, `finnardley.com/plugin` (dark-pattern warning), Skool communities (`randomai-community`, `monarchs-workshop`).
