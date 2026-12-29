# Skill Origins & Tweet Teardowns (2026-12-29) — Context for Claude

This folder preserves the exact X/Twitter research, contact sheets, and design rationale behind the two new global Roblox skills built on **2026-12-29**:
- **`roblox-place-overhaul`** (installed in `~/.agents/skills`, `~/.claude/skills`, `~/.codex/skills`, and pushed to `claude-skills-backup`)
- **`roblox-clean-room-study`** (installed in `~/.agents/skills`, `~/.claude/skills`, `~/.codex/skills`, and pushed to `claude-skills-backup`)

---

## 1. Origin Tweet #1: `@makeitour` (`/make-it-ours` Skill Promo)
- **URL:** `https://x.com/makeitour/status/2136899014821834797`
- **Stats:** `672,571` views on `803` followers (`837.6x` reach), `758` likes, `281` replies, `250` quotes, **`1,476` bookmarks (`1.95` bookmarks/likes)**.
- **Raw archive:** `tweet_makeitour_2136899014821834797/summary.md`, `video_summary.md`, and all 4 video contact sheets (`sheet_01.jpg`–`sheet_04.jpg`).
- **What the video actually showed:**
  - Filtered Roblox Up-and-Coming games under 3 weeks old (*The Bleak*, *Half Ragdoll*, *Truck Driver*, *Thats Not Auntie*, *Be a teacher!*).
  - At `00:10`, showed `Screens: theirs | Art: theirs | Server: missing | Shop: theirs` — the unmistakable signature of a client-side `saveinstance()` dump (since Roblox never replicates server scripts to clients).
  - Demonstrated an 11-step automated skill flow: `Back it up` -> `Read everything` -> `Rebuild the server` -> `Find what isn't ours` (`3,505` flagged asset IDs) -> `Swap it for ours` (`74` new models) -> `Move the map` (`"16 seconds to the fun"`) -> `New name` -> `New store` -> `Prove it's ours` -> `Check everything` (multi-round automated QA critic: `"Critic, second round: 6 more problems. Fixed."`) -> `Make it more fun`.
- **Key reply takeaways:**
  - IP attorney `@AdamStarrLawyer` (`1,848` likes): Ingesting stolen `saveinstance()` place files and outputting a substantially similar game is copyright infringement (up to `$150k` statutory damages + fees) and DMCA/ban territory even after swapping asset IDs.
- **What we legitimately extracted into our two original skills:**
  1. **`roblox-place-overhaul`** (strictly for places Daniel owns, bought templates, or uncopylocked kits — hard-stops on empty-`ServerScriptService` rips):
     - Mandatory backup + `ServerStorage.OverhaulBackup_<date>` before edits.
     - Bundled `scripts/audit_place.luau` — scans **all** asset properties (`MeshId`, `TextureID`, `SurfaceAppearance`, `SoundId`, `AudioPlayer.Asset`, `AnimationId`, `Image`, `ParticleEmitter`, `Shirt/Pants`, `Sky`) + `rbxassetid://` script literals, checks `Creator.Id` via `MarketplaceService:GetProductInfo`, and flags `require(<id>)` backdoors / seller `UserId` bypasses / seller GamePass & DevProduct IDs.
     - Bundled `scripts/critic_pass.luau` — enforces a mandatory **2-round** automated Critic Gate (`loadstring` 100% compile check, zero banned brand terms across scripts/UI/Values/Attributes, zero old monetization IDs, `TextScaled` / fixed-offset UI audit, modals left `Visible=true`, `SpawnLocation` presence, and `Box` doorway collision warnings) plus `Edit`-mode `screen_capture` verification.
  2. **`roblox-clean-room-study`** (100% clean-room competitor study — zero stolen files):
     - Bundled `scripts/fetch_roblox_intel.py` — pulls zero-login public Roblox APIs (`universes`, `games`, `votes`, **`badges` sorted by `winRatePercentage`** for exact player drop-off funnel, **`apis.roblox.com/game-passes/v1/...`** for complete GamePass prices, and downloaded icons/thumbnails).
     - Bundled `scripts/extract_frames.py` — captures live playthroughs at **1 fps** (`live` mode via `ImageGrab`), extracts **1-fps** timestamped 3×3 contact sheets from YouTube/TikTok/X/local playthrough videos (`video` mode via `yt-dlp` + `ffmpeg`), and pulls 2× full-resolution UI crops (`crop` mode) so agents actually open and read **every single UI screen** (HUD states, Shop, Inventory/Backpack, Upgrades, Daily/Playtime, Codes, Quests, Settings, Leaderboards, Trade/Social, GamePass prompts) before designing a differentiated, from-scratch vertical slice graded by `success-formula`.

---

## 2. Origin Tweet #2: `@okkdiv` (Monetization Psychology Thread)
- **URL:** `https://x.com/okkdiv/status/2137152513333768668`
- **Stats:** `93,181` views on `298` followers (`312.7x` reach), `2,045` likes, `110` replies, **`598` bookmarks (`0.29` bookmarks/likes)**.
- **Raw archive:** `tweet_okkdiv_2137152513333768668/summary.md` and `full_top_replies.md`.
- **High-converting legitimate Roblox patterns to apply (feeds directly into `roblox-clean-room-study` Part D & `success-formula` EARN):**
  1. **Server-wide trial + public buyer shoutout (`@Wishtap_`):** When a player buys a permanent boost/pass or triggers a special event, grant the whole server a short free trial AND announce the buyer publicly in chat/banner. Buyer gets instant status/recognition; free players taste the boost organically.
  2. **Milestone-gated exclusivity (`@kashtheking_x`, #1 reply — 198 likes, citing *SCP Roleplay*):** Lock elite/status purchases behind wins/rank instead of blasting noobs at 0 seconds; unlocking the right to buy creates status and desire.
  3. **Post-win low-friction Starter Bundle (`@Teh1Person0`, 42 likes):** Tiny high-value first purchase (`29–49 R$`) shown *after* early dopamine wins, never on Frame 1.
  4. **Free daily claim inside the Shop (`@Annanasyk1`):** Drives organic Shop visits every session without intrusive popups.
  5. **Social comparison & visible flex (`@mm_hypergames`):** Cosmetics, walkouts, titles, and visible gear people talk about or flex in public lobbies.
- **Dark patterns explicitly rejected (violate Roblox policy + `success-formula` Rule 28/53):**
  - Rigged RNG / fake near-misses (`@solana_bandit`, `@iliadesign11`)
  - Hostage rewards / threatening progress deletion (`@HomestarGroyper`, `@mathisflr`)
