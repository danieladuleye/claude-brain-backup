# 2027 Master Game Dev Playbook (Roblox + General Indie)

*Synthesized from 190+ studied videos, official Roblox Creator Docs (2026+), GameAnalytics benchmarks, Chris Zukowski Steam data, and `@gognaa`'s 20-mechanic framework. Zero-fluff execution reference.*

---

## 1. Idea Selection & Market Validation
- **5 Levels of Market Sophistication:** Avoid Level 1–2 saturated clones unless you have a massive distribution edge. Aim for **Level 3–4**: take a proven core fantasy and introduce a **clear new mechanism** or **genre mashup** (e.g., cozy tycoon + extraction risk, tower defense + roguelite drafting).
- **The 10-Second Hook Test:** Can a stranger understand the fantasy, goal, and first dopamine hit within 10 seconds of spawning?
- **Pre-Build Kill Switch:** Before writing 5,000 lines of Luau, validate the thumbnail/icon CTR + 1-sentence hook. If CTR < 0.5% or Day-1 retention < 10% in a cheap test, fix the hook/loop before scaling content.

---

## 2. Discovery, Algorithm & Marketing
### Roblox (June 2026+ Verified Signals)
- **Play-Through Rate (PTR)** + **Bounce Rate** replaced legacy QPTR. Players clicking and quitting in <30–60s actively tank recommendations.
- **Session Time Cap:** 60-minute effective cap (AFK farming beyond 60m yields diminishing/zero algo lift).
- **Long-Term Retention:** **D7 and D28** + **5-min / 30-min retention** + **Monetization per Impression / Paying User Conversion**.
- **Ads Manager Benchmarks:**
  - *Maximize Plays* objective: target `< $0.01` Cost Per Play for early validation; CTR `< 0.3–0.5%` = weak icon/title/thumbnail.
  - *Earnings* objective: use only after core loop converts; targets **30-day positive ROAS**.

### Steam / Indie
- **Steam Next Fest Benchmarks (Chris Zukowski):** Median ~806 wishlists (surveyed) / ~200 overall; Gold 7K–9,999; Diamond 10K+; Top viral 30K–60K.
- **68%–88%** of Next Fest wishlists come from **capsule + trailer + store page** without touching the demo.
- **Demo Conversion Rate:** 16%–19% median (played -> wishlisted); **30%+** = breakout-ready loop.

---

## 3. Retention, Game Feel & Addiction Loops (`@gognaa` + SDT + 4 Keys)
Every 10–60 seconds of play should feed **Competence**, **Autonomy**, or **Relatedness** (Self-Determination Theory) and hit Nicole Lazzaro's **4 Keys to Fun** (*Hard/Fiero*, *Easy/Novelty*, *Serious/Meaning*, *People/Social*).

- **First 30s Stack:** `Telegraphed Danger` + `Combo Meter` (pitch-up audio/FX) + `Instant Retry` (<1s respawn, zero menu wall).
- **Mid-Session Depth:** `Pick One of Three` (behavior-changing drafts, not +5% stat cards) + `Synergy` + `One Resource, Two Uses` + `Tension & Release`.
- **Session Extension:** `Press Your Luck` (bank anytime or risk multiplier) + `So Close` (honest HP/progress near-misses—never fake paid RNG near-misses) + `Race Your Ghost`.
- **Return Engine:** Open loops that resolve on return (hatching/crafting reveal, capped offline earnings, daily streak/rival).

---

## 4. Engineering & Architecture (2026–2027 Standards)
- **Toolchain:** VS Code + Rokit + Rojo + Wally + Selene + StyLua + Luau-LSP + Git CI/CD.
- **Server Authority (2026+):** Set `Workspace.AuthorityMode = Enum.AuthorityMode.Server`, `UseFixedSimulation = true`, `PlayerScriptsUseInputActionSystem = true`. Put deterministic shared movement/physics inside `RunService:BindToSimulation()` in a shared `ModuleScript`; keep audio/particles out in `RenderStepped`.
- **Networking (`buffer`):** Pack high-frequency combat/movement/FX packets into `buffer` (`templates/luau/BufferNet.luau`) and guard every remote with a per-player token bucket + NaN/Inf/bounds checks.
- **Persistence:** `DataStoreService` with `UpdateAsync` + session locking + `BindToClose` (30s total budget) + `MemoryStoreService` for ephemeral matchmaking/auctions/cross-server state.
- **Procedural Geometry/Textures:** `EditableMesh` & `EditableImage` with Parallel Queries and Batching APIs (`RaycastLocal()`, `ApplyMesh()`).

---

## 5. Visuals, VFX, Animation, Audio & Game Feel
- **Unified Lighting:** Use `Lighting.LightingStyle = Enum.LightingStyle.Soft` (stylized) or `Realistic` (PBR), paired with `Atmosphere` + `ColorGradingEffect` (ACES) (`templates/luau/UnifiedLightingPreset.luau`). Never rescue weak geometry with excessive Bloom.
- **Impact Choreography (`templates/luau/JuiceService.luau`):**
  1. `0 ms`: Burst particles + white/red hit flash + transient SFX + **Trauma** (`shake = trauma^2 * PerlinNoise`).
  2. `Hitstop`: Pause target/attacker `Animator` (`40–60ms` jab, `80–120ms` heavy, `150–200ms` finisher) while keeping UI/input buffers alive.
  3. `Follow-through`: Knockback + FOV kick + volume-preserving squash & stretch (`xzScale = 1 / sqrt(stretchY)`).
- **Modern Audio API (`templates/luau/AudioGraphHelper.luau`):** Use `AudioPlayer -> AudioFader / AudioCompressor -> AudioEmitter` connected via `Wire`, with `SoundService.AcousticSimulationEnabled = true` for real-time wall occlusion/reverb, plus `±8–15%` pitch jitter on repeated SFX.
- **GFX & Thumbnails:** Blender Cycles with Mist + Ambient Occlusion passes, rim lighting for silhouette separation, high-contrast focal subject, and 3-word max readable overlay.

---

## 6. Monetization & Compliance
- **Managed Regional Pricing:** Default on Game Passes and supported on Dev Products & Avatar Items (up to 70% discount). Guard giftable/tradable items with `MarketplaceService:GetUsersPriceLevelsAsync()` to prevent regional arbitrage.
- **Paid Random Items Policy:** Show all outcomes summing to 100% before purchase, label info buttons `"Info"`/`"Details"` (not just `(i)`), update odds live when luck boosts or one-per-player items apply, and handle `PolicyService:GetPolicyInfoForPlayerAsync().ArePaidRandomItemsRestricted`.
- **Consumables & Pacing:** Sell friction relief (time skips, auto-collect, extra slots) only after the core loop is fun; never paywall basic progression.
