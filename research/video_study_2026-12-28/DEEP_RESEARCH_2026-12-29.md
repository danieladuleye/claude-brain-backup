# Roblox Full-Stack Dev Research: AI Workflows, Scripting, Building, Animation, VFX/GFX, Audio & Monetization (2026-12-29)

Compiled from 12 full video transcripts studied on Dec 29, 2026 across every pillar of solo/AI-assisted Roblox production.

---

## 1. AI-Assisted Development, Rojo, Studio MCP & CI/CD

### Crusherfire — "How Pros Build Roblox Games with VS Code, Rojo, and Claude" (`J7-8pSjvToI`, 61m)
- **URL:** https://www.youtube.com/watch?v=J7-8pSjvToI
- **Why Local Files + Rojo + Git Beats Studio-Only MCP:**
  - AI coding agents (Claude Code) are built to read, search, and edit local files—editing scripts inside Studio via MCP is slower and burns more tokens.
  - Git gives full diff review, PRs, and instant rollback if an agent breaks something.
  - **`git worktree`** lets you check out multiple branches simultaneously so multiple agents can build separate features in parallel without colliding.
- **Recommended Windows Toolchain:**
  - **VS Code** + **Luau Language Server** (type checking/autocomplete, platform = Roblox) + **StyLua** (formatter) + **Selene** (linter).
  - **Rokit** (toolchain manager) + **Pesde** (package manager) + **Rojo** (two-way/one-way sync into Studio).
  - **Claude Code + Roblox Studio MCP** (for live playtesting/verification inside Studio) + **Skills** teaching Claude Roblox conventions.
  - **GitHub Actions CI/CD:** Run automated checks/tests on every PR; auto-publish to staging/production via **Roblox Open Cloud** on version-tagged releases (`v1.0.0`).

---

## 2. Scripting Architecture, Remotes & Anti-Exploit

### Crusherfire — "Roblox Devs, Stop Rewriting Code (Do THIS Instead)" (`6Q_p2ObUXSo`, 28m)
- **URL:** https://www.youtube.com/watch?v=6Q_p2ObUXSo
- **Game-Agnostic Service Pattern:** Build reusable drop-in systems modeled after Roblox Services:
  - `SharedService`: runs on both client/server, zero game-specific dependencies, holds shared signals (`_internal` private helpers + public APIs).
  - `ServerService`: inherits `SharedService` via metatable; owns DataStore, receipt validation, and authoritative state; writes state to a per-player `Configuration` instance/attributes.
  - `ClientService`: inherits `SharedService`; observes player `Configuration` attribute changes for UI/SFX and sends requests.
  - `Network` module: owns remotes.
  - `Types` module: exports Luau types + pre-built assets.
- **Pseudo Game Passes (Giftable Passes):** Implement giftable passes as **Developer Products** backed by DataStore ownership records so players can buy them multiple times for friends.

### Ludius — "We've Been Using Remotes Wrong" (`K7TMllq-kPo`, 7m36s)
- **URL:** https://www.youtube.com/watch?v=K7TMllq-kPo
- **Module Loaders Replace Most Bindables:** With a module loader, same-context scripts require each other directly instead of using BindableEvents/BindableFunctions.
- **Remote Optimization Rules:**
  - Don't funnel everything through 1 giant RemoteEvent with string identifiers + big tables—tables are heavy to serialize and hurt latency on high-frequency combat inputs (M1, block, dash).
  - Assign dedicated remotes per action and send minimal primitives (e.g., 1 number instead of tables).
  - Use Roblox's **`buffer` API** to pack small integers into 8-bit bytes instead of 64-bit Lua numbers for high-frequency remotes.

### GnomeCode — "How to Secure your Game Against Exploiters" (`2jvahdJnQRI`, 28m)
- **URL:** https://www.youtube.com/watch?v=2jvahdJnQRI
- **4 Non-Negotiable Security Rules:**
  1. **Assume all RemoteEvent arguments are malicious:** Never accept prices/amounts from the client (e.g., `-10000` gold exploits). Look up prices/stats from server-authoritative tables.
  2. **Lock Network Ownership:** Call `part:SetNetworkOwner(nil)` on server-spawned NPCs, mobs, and pickups so exploiters can't drag them when they enter the client's network ownership sphere.
  3. **Validate `.Touched` Distance Server-Side:** Clients can spoof touch events. Always verify `(playerRoot.Position - target.Position).Magnitude < maxRange` on the server.
  4. **Movement Anti-Exploit (Rubber-Band, Don't Insta-Kick):** Check horizontal speed + downward raycast for fly/air-time; on violation, **teleport back to `lastGoodCFrame`** so laggy legitimate players aren't falsely kicked.

---

## 3. Monetization & Purchase Pathways

### MoseyTube77 — "My Roblox Game Made $43,292 (Here's Exactly How to Monetize Yours)" (`-PoyiiGhoNo`, 6m05s)
- **URL:** https://www.youtube.com/watch?v=-PoyiiGhoNo
- **Case Study (*Sell Potatoes*):**
  - **Consumable Dev Products > One-Time Game Passes:** Top 3 sellers were all repeatable **Developer Products** solving real player friction: (1) **Speed Boost** (fixes slow walking), (2) **5× Cash** (fixes mid-game grind), (3) **Auto Collect** (fixes active-clicking fatigue).
  - **Watch players for 5 minutes** to find where they slow down or get annoyed—those friction points are your best products.
  - **Purchase Pathways (Eye-Level Placement):** Don't hide everything in one corner Shop button. Add a `+` button next to the Cash HUD and place physical product NPCs/pads **in the 3D world** along the path players walk 20× per session.
  - **Passes vs. Products Split:** Keep Game Passes strictly for permanent feel-changers (2× Cash, VIP, cosmetics); make things like **2× Offline Earnings** repeatable Dev Products.

---

## 4. Building, Unified Lighting & Atmosphere

### BONES — "Unified Lighting Explained" (`6zSe8cuBB_I`, 3m57s)
- **URL:** https://www.youtube.com/watch?v=6zSe8cuBB_I
- **Unified Lighting Presets (`Soft` vs. `Realistic`):**
  - **Soft:** Flatter PBR response and softer/cheaper shadows; **best for stylized, low-poly, outdoor scenes, and mobile performance**.
  - **Realistic:** Full PBR response and crisp dynamic point-light shadows, but much heavier (every shadow emits extra draw calls/triangles) and can show beta shadow artifacts.
- **Studio Preview Tip:** `File > Studio Settings > Render > Editor Quality = 21` for high-res screenshots (reset lower for smooth editing).

### RingWorld Studio — "How I Do Lighting & Atmosphere in Roblox" (`UlvSrWHESwA`, 12m15s)
- **URL:** https://www.youtube.com/watch?v=UlvSrWHESwA
- **Step-by-Step Lighting Pass:**
  1. **Start with Mood & Contrast:** Set `ClockTime` (e.g., `14` for crisp afternoon shadow contrast) so sun rays and shadows carve depth into the map.
  2. **Lighting Properties:** Raise `Brightness` for outdoor realism; tint `Ambient` subtly warm (yellow undertone) for sunny scenes or cool blue for night.
  3. **Post-Processing Stack:** Skybox + `BloomEffect` + `Atmosphere` (`Density`, `Haze`, `Glare` matching your palette) + `ColorCorrectionEffect` (subtle warmth/contrast/saturation tweaks) + `SunRaysEffect` + `DepthOfFieldEffect` (distance blur).
  4. **Dark/Rainy Scenes:** Drop `ClockTime` to night, dial down `Brightness` and `Glare`, tint `ColorCorrection` blue, layer **two PointLights** (one bright close-range, one softer long-range) as visual focal points, and add **`Clouds`** under `Terrain` (`Cover` + `Density` + tint).
  5. **Audio Completes Atmosphere:** Always pair the visual pass with looping ambient audio in `SoundService` (forest, rain, wind).

---

## 5. 3D Animation (Blender ↔ Roblox R6 & R15)

### Sw1tch — "Import Blender Animations Into Roblox R6 AND R15 Rigs [2026]" (`X140xvLc_Rs`, 11m21s)
- **URL:** https://www.youtube.com/watch?v=X140xvLc_Rs
- **Pipeline:**
  - Install **RBX Animations** Blender add-on + matching **Roblox Studio plugin**.
  - Use dedicated **R6** and **R15** IK/FK Blender rigs (switch limbs between IK boxes and FK circles in the `N` sidebar rig properties).
  - Animate in Blender's **Action Editor** (keep first & last keyframe identical for clean loops), click **Bake to Clipboard** in the RBX Animations panel, then **Import from Clipboard** onto a matching R6/R15 rig in Studio and publish to get the Animation ID.

---

## 6. GFX & Thumbnail Production (Blender Cycles + Photoshop)

### gfxrhino — "How to Make Roblox GFX in 2026" (`wqtbhRFM_P8`, 13m20s) & "How to Make Roblox RIVALS Thumbnails" (`QE6ezmvvqhM`, 20m35s)
- **URLs:** https://www.youtube.com/watch?v=wqtbhRFM_P8 | https://www.youtube.com/watch?v=QE6ezmvvqhM
- **3D Render Pipeline:**
  1. Export avatar from Studio as `.obj` at `0, 3, 0` (avoiding floor clipping); import into Blender with **Split by Group** enabled and recenter origin (`Set Origin > Origin to Geometry`).
  2. Parent head accessories to head/neck bone and torso accessories (chains, backpacks) to **upper torso** so poses don't break.
  3. Swap default faces with **HD Faces** in Shader Editor; pose in Pose Mode.
  4. Light with an **Environment Texture (HDRI)** in World Shader + key/rim lights.
  5. **Render Settings:** Set Cycles `Max Samples = 256` (4,000 default is overkill) and enable `Film > Transparent`.
- **Pro Thumbnail Compositing (RIVALS Style):**
  - Export **Mist Pass** (depth haze) and **Ambient Occlusion (AO) Pass** (`Color Management = Raw` for AO) alongside the beauty render.
  - In Photoshop: **Camera Raw Filter** → selective saturation masks on clothes/skin → **AO pass** multiplied for deep shadow contrast → **Mist pass** for atmospheric depth → **Radial Gradient** adjustment layer to spotlight the center subject.

---

## 7. Sound Design, VFX & Mechanical Gamefeel

### simbas435 — "The Role That Makes Roblox Games Feel ALIVE" (`j6imKWnQIR4`, 3m03s) & Henry Scott — "How To Make Better Sounding Games | Auditory Feedback" (`B4HEiD6Dg2I`, 11m28s)
- **URLs:** https://www.youtube.com/watch?v=j6imKWnQIR4 | https://www.youtube.com/watch?v=B4HEiD6Dg2I
- **Practical Audio Rules:**
  - **Every core action needs short, crisp SFX** (UI clicks, hits, pickups, rewards) + looping ambient beds (`SoundService`), tested at normal game volume so mixes don't get muddy.
  - **Audio as Mechanical Feedback (Beyond Juice):**
    - **Directional threat/combat cues:** Audible attack callouts or distinct enemy footsteps (louder/clearer than friendly footsteps, even through walls).
    - **Spatial collectible/hazard beacons:** Subtle 3D looping audio on hidden chests/collectibles and approaching hazards so players navigate by ear as well as eye.
    - **State/urgency warnings:** Low-ammo click cues on final shots; tempo-accelerating music or warning beeps for timers/low HP instead of relying only on HUD numbers.
    - **Dynamic range:** Keep quiet moments actually quiet so loud combat/reward peaks hit hard.

---

## 8. Marketing, Publishing & The June 2026 Algorithm

### Roblox Creators Official (`tUz_OekIIiU`, 35m) & Tizzy RBLX (`pu2o80prNV8`, 15m42s) — "How Home Recommendations & Ads Actually Work / June 2026 Algorithm Update"
- **URLs:** https://www.youtube.com/watch?v=tUz_OekIIiU | https://www.youtube.com/watch?v=pu2o80prNV8
- **June 2026 Algorithm Shift:**
  - **QPTR was deprecated** and replaced by **PTR (Play-Through Rate)** + **First-Play Bounce Rate** (`<60s` and `61–180s` windows) for cleaner visibility into packaging vs. onboarding leaks.
  - **28-Day Evaluation Window:** Tracks **D28 retention**, **Play days per user**, and **Playtime per user** (capped at 60 min/day).
  - **How Ads Interact with Home Recs:** Ads create retrieval/initial player volume, **not** permanent Home Rec rank—if ad-acquired or organic players don't stay, impressions decay. Ads are also useful mid-lifecycle for testing new thumbnails/updates, not just launch day.
  - **Onboarding vs. Bounce Rate:** Top devs use fast **15s intro cutscenes** or immediate world hooks to carry players smoothly past the `<60s` bounce cliff into the core loop.

### CallMeDogey (`7QfaQe4rsq8`, 9m38s) & DitchyDevelopments (`cfLbW2j2VLs`, 4m04s) — Organic + Paid Acquisition
- **URLs:** https://www.youtube.com/watch?v=7QfaQe4rsq8 | https://www.youtube.com/watch?v=cfLbW2j2VLs
- **Organic Pre-Launch Community:** Build in public on TikTok/Shorts/YouTube by letting viewers name maps, vote on features, and follow the dev journey so launch day hits an invested audience rather than cold strangers.
- **Publishing & Creator Hub Checklist:**
  - Age-16+ initial launch gate (or 215 verified users / 50K R$ bypass—prefer organic validation first).
  - Enable **Thumbnail Personalization** (2–5 distinct thumbnails) in `Creator Hub > Configurations > Places > Thumbnails > Home Page`.
  - Use **Creator Events ("Notify Me")** + **Update Announcements** (1 free 60-char push every 3 days) + **Manage Pricing** + **Listed** Dev Products + **Error Report** monitoring.

---

## 9. 2D UI Motion, Béziers & Spring Juice

### Stewiepfing (`h-POiqC120Y`, 16m12s) & PineappleDev (`2z4rebjBnQA`, 8m35s)
- **URLs:** https://www.youtube.com/watch?v=h-POiqC120Y | https://www.youtube.com/watch?v=2z4rebjBnQA
- **Beyond Linear Tweens:**
  - Use **Quadratic Bézier curves** (3 control points: start, arc midpoint, target) for curved coin/projectile/reward arcs.
  - Use **damped Spring physics** (`RunService.RenderStepped`) for interruptible, responsive UI, camera, and hover motion instead of rigid `TweenService` linear curves.
- **Global UI Button Polish (`PlayerGui.DescendantAdded`):** Hook all existing and dynamically spawned buttons (or `CollectionService`-tagged buttons) to automatically apply `Enum.EasingStyle.Back` hover/press scale tweens + hover/click SFX.
