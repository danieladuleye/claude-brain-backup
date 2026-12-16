# SOCCER CARD SHOP: PRE-LAUNCH POLISH AND SUCCESS PLAN

**Handoff date:** October 9, 2026 (user local time)  
**Experience:** Sell Soccer Cards! (candidate rename: Open a Soccer Card Shop!)  
**Place ID:** `118444757719309`  
**Studio instance used:** `instance:64f-8wm` (do not assume this instance remains connected next session)  
**Purpose:** Clear next-chat implementation plan, exact new requests, evidence, acceptance tests, and practical changes intended to improve the game from its provisional 7.5/10 design assessment.  
**Status:** The six requested Roblox usernames were added to the existing server-side admin username allowlist in Edit mode; other new polishing requests below are **NOT implemented yet**. Do not imply they are finished.

## 0. READ THIS FIRST: USER REQUIREMENTS

- Work on the **actual Studio game**, not a generic implementation or invented substitute. Inspect authored UI, scripts, and screenshots before edits. **Preserve existing design style**.
- Fix **one section at a time**, with backup > change > verify in runtime > screenshot > status. No premature claims of polish.
- Keep the Studio camera `Enum.CameraType.Fixed` when finished, never `Custom`. Stop playtests and clean temporary visual/debug objects.
- Don't publish, change unrelated economy, erase stored player progress, revert the restored V8 aura, or overwrite Codex's uploaded foil-pack textures/mesh without permission.
- Don't create cluttered console hotkey labels or floating GUI overlays. Use the established Home keybind frame for any visible controller hints, and keep movement/jump inputs free.
- In-game text: no vertical `|` separators, unnecessary special characters or all-caps, consistent scale-sized strokes and TextScaled. Follow existing SCS gradient/button styling.
- Avoid adding UI, screen shake, sound spam, and particle bursts just for “dopamine.” Distinct anticipation, escalation, card reveal, and payoff is better than sensory overload.
- Prioritize a working and enjoyable game over increasing the subjective rating by adding a large new feature.

## 1. STATUS BOARD: WHAT THIS CHAT ACTUALLY CHANGED

| Work | Status | Evidence and next action |
| --- | --- | --- |
| Six additional admin usernames | **EDIT APPLIED; RUNTIME VERIFY PENDING** | `ReplicatedStorage.CardShop.Configs.AdminConfig.Usernames` updated successfully through Studio bridge. UserIds not independently resolved; test on a real account and harden with IDs when authorized. |
| Hotbar icon alignment | **PENDING** | All six `StarterGui.CustomHotbar.Hotbar.<slot>.Image` labels have the same Size and Position. Uneven artwork is likely inside source images; fixing label layout alone is insufficient. |
| “New” tag styling | **PENDING** | Current `DiscoveryBadge` has opaque green BackgroundColor3 and a `UIStroke` named `Border`. The cutscene controller resets color every reveal. |
| Card-flip audio increase | **PENDING** | `PackOpeningController` has three CardFlip sound calls with relatively low volume multipliers; don't replace original sound ID. |
| White glow/shadow softness | **PENDING / MUST IDENTIFY CORRECT EFFECT** | `PackOpeningConfig.BlurSize = 10` controls **whole-world Lighting blur**, not necessarily the white card shadow. Do not set it to 65 as a substitute for inspecting the actual glow layer. |
| More intentional shake and looping rustle | **PENDING** | Current intro makes 3 wobble beats and plays one rustle sample; rework synchronization and cleanup as specified below. |
| Practical success-rating improvements | **PLAN RECORDED BELOW** | Measurable improvements; defer new features until proven first-loop enjoyment. |
| Release description, title, icon and thumbnails | **PENDING** | Creative specs provided below. |
| New-document handoff | **COMPLETE** | This Markdown document, plus companion formatted Word document. |

**Important:** The Roblox bridge session ended during an attempted large image analysis, then reconnected. The admin config edit returned `Script edited successfully`. A subsequent identity-resolving/test command was blocked, so do not claim six independently resolved Roblox UserIds or real-account login verification.

## 2. EXACT SIX ADMIN ACCOUNTS FROM SUPPLIED PROFILE SCREENSHOTS

**Use Roblox usernames below, never the changing display name.** These are transcribed from the six attached profile images:

| Screenshot display name | Roblox username as shown | Config entry added |
| --- | --- | --- |
| Icey | `@Winthebig` | `winthebig` |
| Daniel (Trusted) | `@Umazuki1245` | `umazuki1245` |
| fcs | `@yfcsrl` | `yfcsrl` |
| stackinnmecury | `@mecury123g` | `mecury123g` |
| Japanese-character display name (Trusted) | `@giakooo19` | `giakooo19` |
| Amai | `@Amai` | `amai` |

**Existing owner:** `yo_aduns` (UserId already present in config). The existing `AdminConfig.IsAdmin` checks `UserIds` and lowercase `player.Name` against `Usernames`, and `ServerScriptService.Core.AdminAccessService` sets the `CardShopAdmin` attribute. Test that each of the six accounts receives the panel in a fresh join and that ordinary players cannot call privileged server remotes. If Roblox username->UserId resolution is possible, pin the six authorized accounts by numeric user ID and remove username-only fallback after confirmation, because usernames can change. Avoid granting production global economic powers by mistake: audit which admin commands can affect **all servers**, and add role tiers if these friends should only test, not manipulate global cash/luck.

**Edit made during this chat:** `ReplicatedStorage.CardShop.Configs.AdminConfig.Usernames` now includes the six lowercase usernames above. **Not yet playtested as those accounts.** Backup before the edit: `ServerStorage.SCS_Handoff_PolishBefore_20261009.AdminConfig_Original`.

## 3. HOTBAR: ALL PACK ICONS ON ONE OPTICAL BASELINE

**User screenshot 1:** Center silver/soccer-ball icon reads as lower and visually smaller than the bronze medallions on the left and right. All icon artworks must look equally centered and share an apparent visual line, not just have identical GuiObject positions.

**Verified Studio structure:** `StarterGui.CustomHotbar.Hotbar`, six numbered slot buttons. Each has child `Image` sized `UDim2.fromScale(0.92, 0.83)` at `UDim2.fromScale(0.5, 0.5)`, anchor `(0.5,0.5)`, `ScaleType.Fit`. The images are set from `PackConfig.Get(packKey).IconImage` inside `StarterGui.CustomHotbar.HotbarController:renderSlot`. Identical labels plus differing appearance strongly suggests transparent image padding / asset-specific artwork crop and visual centroid. Don't move the **entire hotbar** or hand-align based on one screenshot alone.

**Fix plan:**
1. Inspect and normalize transparent bounds of all ten `IconImage` assets in an image editor (or safe one-at-a-time EditableImage analysis; avoid enormous Studio buffers). Prefer cropped **source asset variants** with artwork centered on a consistent canvas and proper consistent perceived size.
2. If reuploading is undesirable, add per-`PackKey` visual-layout metadata (`IconScale`, `IconYOffset`, optionally `IconXOffset`) to `PackConfig`, then apply on `renderSlot` every time. Use the same normalized target box for each visible image; do not use `ScaleType.Crop` if it cuts off the badges.
3. Make any outline/ribbon in an image fit inside the same visible bounds. Keep the `Amt x1` anchored bottom-right and text readable.
4. Test Bronze, Silver, Gold and every other pack, all six hotbar positions, mouse and controller; use screenshots at desktop, narrow phone, and 16:9 to check row alignment. ImageSlot holder geometry and input are not to change.

**Acceptance:** Artwork centers/baselines appear consistent at native game resolution (suggest within ~3 px optical center variance at desktop), no clipping, proper hover/selection, amount stays visible. Do not declare fixed based only on Frame Position being 0.5 for everything.

## 4. CUTSCENE “NEW” LABEL: TRANSPARENT WHITE/GOLD, NO BOX

**User screenshot 2:** Bright green rectangle and heavy border cover top corners of cards and compete with the rating/portrait. User wants ONLY text, transparent background, white lettering with an animated warm-gold sheen, and **no outer border**.

**Verified structure:** `StarterGui.PackOpeningUI.Root.Cards.Card1/2/3.DiscoveryBadge` are `TextLabel`s with green opaque background, `UICorner`, `UIStroke` child `Border` (0.08 scaled). `PackOpeningController.showDiscoveryResults` lines about 440-468 sets `Text`, `Size`, `BackgroundColor3` for `New`, `New variant`, and `Discovery bonus`. **Fix both the authored template AND the controller's dynamic styles**, or the green comes back at runtime.

**Implementation:**
- `BackgroundTransparency=1`, no badge border UIStroke, corner not needed. `TextScaled=true`. Text baseline white, warm gold moving highlight with a `UIGradient` on the **text label** only.
- Suggested palette: ivory `#FFFFFF`, light champagne `#FFF4C9`, deep gold `#FFBD30`, ivory `#FFFFFF`; no opaque box. Animate `UIGradient.Offset.X` slowly across the text using TweenService (approx. 1.5-2s, reverse/repeat or loop with reset). Build ONE shared clean helper for all three cards; don't create tweens every frame.
- Consider a modest dark **text-only** readability shadow, but do not re-add the rectangular stroke. If any UIGradient affects text outlines badly, use a duplicate back-shadow label and keep the gradient on the foreground glyphs only (Roblox warns about UIGradient + text strokes). 
- Keep text labels above the card within a safe area; they must not obscure top-left OVR and position. Move their Y a bit higher or reduce height/angle if necessary; ensure no overlap with `DiscoverySummary` at top or the card odds at bottom. `Discovery bonus` and `New variant` variants must get the same styling.
- Only show after a successful card reveal; skip should clean all ongoing gradients/tweens.

**Acceptance:** No green, blue or gold RECTANGULAR fill, no visible badge outline. White-to-gold animated letters only. Three cards including a 2-New result and rare/new-variant cases are readable without occluding OVR, nationality flag, player name, top summary or odds. Test touch/mobile clipping.

## 5. CUTSCENE AUDIO, SHAKE, AND WHITE GLOW

**A. Increase the card-flip sound, preserve identity.** Current sound is `SoundService.SFX.PackOpening.CardFlip` (`rbxassetid://7457080717`, Sound.Volume ≈ 0.76). `PackOpeningController` plays it around lines 835/940/977 at multipliers 0.58, 0.46, and ~0.48-0.60. Increase the local flip multiplier conservatively (~0.72-0.85, audition against other sounds) without changing the asset ID, overpowering the rarer reward hit, or flooding with three overlapping flips. Use headphones and mobile speaker to check.

**B. Make the first pack shake have intentional cadence.** `ReplicatedStorage.CardShop.Configs.PackOpeningConfig.PackIntro` currently has WobbleCount=3, WobbleBaseDuration=0.115, Duration=0.36, WobbleStartIntensity=1.35 and WobbleIntensityStep=0.95. Instead of random harsh wobble, do a brief, readable build: subtle first shake, stronger second, strongest third, then a clean rupture. Try X/Y/Z rotational sway plus slight upward anticipation, avoiding constant camera shake; keep total intro close to current, ideally not over 1-1.5s before first reveal. Preserve reduced-motion and Skip.

**C. Rustling sound while shaking, reliably stopped.** Existing sample `SFX/PackOpening.PackRustle` = `rbxassetid://6636232274`, duration about 1.204s, Sound.Volume ≈ 0.68. Controller currently calls `playSound("SFX/PackOpening", "PackRustle", 1.0, 0.74)` once before the wobble loop (around line 1340). User requests a little louder and looping **only while the pack is shaking**. Clone or allocate one dedicated, client-local rustle Sound (not a server-global track), `Looped=true`, volume slightly louder (e.g. effective ~0.78-0.9, audition). Start exactly before shake; stop/fade at rupture, on Skip, when cutscene is disabled, and in every cleanup branch. Never leave loops playing or stack copies if a new cutscene begins. Verify interrupted animation and rapid open presses.

**D. Increase the WHITE card glow/shadow's perceived blur radius.** User requested something like 20 -> 65. **Do not confuse this with `PackOpeningConfig.BlurSize=10`**, which tweens `Lighting.PackOpeningBlur` and blurs the entire world/background. First inspect the white card-local glow effect layers (ImageLabels/soft image shadows) in `PackOpeningUI` and scripts. If they actually use a custom blur radius, test 35/50/65 to find the intended soft halo; if instead they use scaled glow sprites, increase softness by choosing an appropriate existing glow texture/spread, not by increasing world Lighting blur to 65. Maintain clear card faces, readable text, and no washed-out portraits. Screenshot from actual game at each setting.

**E. No gratuitous replacement effects.** The original pack-open sound was restored in the previous session (`rbxassetid://116393804286896`). User specifically disliked later sound substitutions. Keep the original pack opening assets except the requested relative CardFlip/Rustle volume adjustments. Existing cutscene haptics trigger pack open, card flips, and rarer reveal; preserve and test their throttling.

**References / design rationale:** Roblox Sound supports `Looped`, `Play`, `Stop`, and controlling when a loop is active; avoid a loop that extends beyond the corresponding animation. Official sound docs: https://create.roblox.com/docs/reference/engine/classes/Sound . Official UIGradient docs recommend animating Offset rather than recreating ColorSequence every frame: https://create.roblox.com/docs/reference/engine/classes/UIGradient . The design principle is anticipation -> reveal -> payoff, not simply louder/longer audio.

## 6. HOW TO ACTUALLY RAISE THE GAME'S RATING: SPECIFIC FIXES

The previous honest estimate was 7.5/10 **design** and about 6/10 **launch readiness**. These are subjective, not retention measurements. Do not manufacture data or claim 90% launch readiness. The practical path is below.

### P0: launch blockers / biggest expected impact

**P0-1: Fresh-user FTUE trial, then fix the actual stalls.** Clear progress on a NEW TEST ACCOUNT (don't reset production user data). Have at least five external players attempt buy -> place -> open -> collect -> front desk -> upgrade without explanations. Record seconds to first meaningful action, first pack reward, tutorial complete, first service, exact confusion and quit time. Fix every stop-the-loop issue and rerun. Proposed internal success test: 5/5 can complete first pack and 4/5 can complete first customer without developer coaching; first instruction visible immediately. Targets need to be calibrated from reality, not promised as live retention metrics.

**P0-2: Make first several pulls feel rewarding WITHOUT fake odds.** Improve first pack card clarity and positive progression (three distinct useful footballers, immediate visible passive income, readable payout). Provide one aspirational preview of later tier and next affordable goal. Don't secretly rig misleading RNG, and don't guarantee rare pulls if not disclosed. Test a 5, 15, and 30-minute first session with actual save copies; adjust pack wait and starter income so users aren't idle.

**P0-3: Simulate economy properly.** Use the 10 active pack prices from 100 to 100M, timers 22s to 108s, all 150 cards, incomes, mutations, workers, active vs idle selling, offline, deliveries, luck. Monte Carlo at e.g. 200 simulated profiles per segment across fresh 5m, 20m, 1h, 4h. Export time to every unlock, purchase frequency, median income, stall times, best/worst-case RNG, high-tier access, and cash inflation. Add appropriate sinks (unlockable shop deco, cosmetics, QoL) only after identifying imbalance. No abrupt last-minute economic rewrite.

**P0-4: Configure or hide Robux commerce.** Studio `MonetizationConfig` currently has 3 dev products, 3 gamepasses, and Open Now with ID 0. These are NOT sale-ready. Create real product/pass IDs, test receipts, duplicate callbacks, idempotent fulfillments, datastore failures, and regional paid-random restrictions/odds disclosures, OR intentionally launch with purchases disabled and visible offers hidden. Never sell unready 10x luck without correct outcome-odds disclosure.

**P0-5: Device and multiplayer stress.** Test Android low-memory, iPhone narrow aspect, PC, Xbox/PlayStation (actual controller). Matrix: join, jump, ProximityPrompts E/X vs worker F/Y, R2 click, D-pad selection, card wall claim/navigation, front-desk Yes/No, pack ghost/raycast, mobile carried pack size, 3-person and 6-person concurrent plots, save/rejoin. Verify no mouse/keyboard focus trapping, card trading stuck state, NPC routing queues, 30m of continuous operation, stable cleanup. Measure client FPS/loading/memory and input latency, not simply no red Output errors.

### P1: differentiate the game and grow retention

**P1-1: One-screen clear upgrade objective.** After opening a pack, show a nonmodal, short next-goal prompt only when the user lacks direction, e.g. `Next: Buy Silver pack` or `Upgrade pack opener`. No giant permanent quest banner; avoid overlapping UI. Use existing tutorial/GoalsService, not a second tutorial system.

**P1-2: Build a compelling human-vs-auto selling choice.** Make active negotiation/timing noticeably more profitable or interesting than Auto Seller, but keep automation safe and convenient while the owner is away. Verify the queue routes toward the Auto Seller when front desk is empty, immediately switches to manual on return, and never sells protected/unique favorites. Track voluntary manual sale rate. Make skillful sales feel distinct (rare perfect deal sound/visuals, short premium animation) without 10+ repeated SFX.

**P1-3: Social flex from within existing mechanics.** Use the physical collection board to show a rare card prominently, let visitors inspect another owner's impressive card with a simple prompt, and keep rare server/global announcements readable. Later consider a small friend co-op multiplier or two-player pack reveal, not forced PvP or stealing. Validate that friends can see each other's rewards and there are no fake global announcements.

**P1-4: Make daily/weekly return loops feel different.** Nine quest types exist (place, open, discover, claim, serve, skilled sale, upgrade, delivery, buy); rotate a balanced mixture instead of the same passive delivery objective. Keep natural weather and pack mutation bonuses fair, with an opt-in 15-minute special shop event 1-2 times/week as live-ops. Use existing mechanics before expanding content.

**P1-5: Endgame recognition.** Current 10 pack families x 15 cards (150) x 6 mutations (900 combinations). Make each new mutation legible/collectible, ensure Index progress and family rewards accurately update, and show an achievement-style display when a rare tier is reached. The RebirthConfig `Enabled=false`; keep it off until economy and reset UX are proven, don't expose broken buttons.

### P2: storefront and update discipline

**P2-1: Storefront packaging.** Test `Open a Soccer Card Shop!` versus `Soccer Card Shop!` against the existing `Sell Soccer Cards!` by CTR/play-through and first-5-minute bounce, not aesthetics alone. Icon: 512x512 readable foil pack revealing one remarkable (original/licensed-safe) football card, strong silhouette; thumbnail A: owner + entire card shop/NPC + rare showcase, B: dramatic three-card reveal; use 16:9 1920x1080 and check 160-pixel readability. Release a concise truthful description of 10 packs/150 cards, not the previously planned 15 packs.

**P2-2: Analytics that explain what to fix.** Existing `FTUEAnalytics` logs onboarding, packs, customers, upgrade/build and deliveries. No `LogEconomyEvent` detected: instrument committed cash in/out and paid conversion; track median time to pack 2, first upgrade, first customer, manual/auto ratio, first session length and retention by device. Avoid sending high-cardinality PII to analytics.

**P2-3: Establish sustainable LiveOps.** Week 1 hotfixes/FTUE, Week 2 minor card spotlight, Week 3 quest/weather variant, Week 4 collection-oriented update. Do NOT promise weekly 50-card drops with solo development. Use a repeatable postrelease retrospective: measurement -> hypothesis -> small change -> observe cohort impact -> keep/revert. See the previously generated `ROBLOX_GAME_DESIGN_LIVEOPS_SKILL_2026-10-09.md` and `SCS_PRELAUNCH_SUCCESS_FORMULA_AUDIT_2026-10-09.md`.

## 7. WHAT THE PREVIOUS AUDIT ACTUALLY VERIFIED

- Physical shop progression and 6 plots, conveyor, pack opener/buyer, customer queue, front desk, display wall, online delivery, weather and daily rewards exist in Studio.
- 10 pack definitions: Bronze, Silver, Gold, Team of the Week, Ones to Watch, Destined for Glory, Hall of FUT, Base Hero, Icon, Team of the Year. Pack prices $100 -> $100M. Open timers 22 -> 108s.
- 150 base cards, 15 per category, six mutation states including Normal, 900 combinations. Existing rarity/odds UI and announcements.
- 7-day daily rewards and 9 diverse daily goals in server config. Weather: Sunny 10m / active mutation weather 5m.
- StarterGui had all 786 text elements TextScaled enabled in prior audit. Doesn't prove text clarity on all device sizes.
- Saved developer test account already completed tutorial, thus no independent novice-first-session verification.
- Six plot models had ~1,817 descendants each, whole workspace ~12,873 descendants, requiring actual mobile performance measurement.
- No configured developer product IDs or gamepass IDs (all 0), paid luck odds disclosure ready flag false.
- `AscensionConfig.Enabled=false`; rebirth deliberately excluded from launch scope.
- Studio is not automatically published; stop playtests and restore CameraType.Fixed at end.

## 8. HANDOFF ACTION CHECKLIST: PRIORITIZED, NO FALSE COMPLETION CLAIMS

### Section A: immediate screenshot-driven polish (complete ONE section before moving on)
- [ ] A01 Hotbar: measure/crop/normalize optical content of the 10 icons; align silver ball and others with bronze medal line.
- [ ] A02 Test hotbar selection/empty/reorder and `xN` count at desktop, mobile and gamepad; screenshot acceptance.
- [ ] A03 Remove green `DiscoveryBadge` backgrounds and `Border` strokes from all three templates.
- [ ] A04 Update `showDiscoveryResults` runtime variant logic so it cannot restore green/blue boxes.
- [ ] A05 Add white-to-gold moving text gradient; preserve only legible glyph shadow if needed.
- [ ] A06 Verify badges avoid OVR, portrait, odds and `DiscoverySummary`; test New, New variant, Discovery bonus.
- [ ] A07 Raise card-flip volume at actual three reveal sites; same sound ID, no music imbalance.
- [ ] A08 Identify WHITE card glow UI effect, test blur/softness up to about 65. **Do not change global Lighting blur 10 blindly.**
- [ ] A09 Refine 3-beat pack-shake: anticipation + escalating rustle synced to beats + clean burst.
- [ ] A10 Loop rustling ONLY while pack shakes; fade/stop on completion, skip, early exit and cancel; never stack sound clones.
- [ ] A11 Test original pack-open SFX and haptics unchanged, no clipping, no extra irrelevant UI.

### Section B: admin authorization
- [x] B01 Studio Edit-mode: add the six lowercase usernames to `AdminConfig.Usernames`.
- [ ] B02 Resolve/pin the intended six **numeric UserIds** using verified usernames (no accidental display-name matches).
- [ ] B03 Verify all six can open panel on new sessions, existing owner retains access, ordinary player denied.
- [ ] B04 Verify privileged remotes and global events require admin rights on SERVER; consider tester vs global-admin permissions.
- [ ] B05 Confirm no username transcription errors with the six screenshots; ask user if any account was renamed.

### Section C: protect recently completed functionality with a regression sweep
- [ ] C01 Buy pack, place, ghost, plot floor/no falling-through, open while world UI hidden, store/rejoin.
- [ ] C02 Confirm saved foil pack 3D geometry, textures, all ten variants and size 3.9 x 5.3 x 0.6, no SurfaceGui logos.
- [ ] C03 Held pack remains phone-friendly and original holding animation plays.
- [ ] C04 V8 aura remains as restored; proper visual alignment on conveyor/held/ground, no new effects during this polish.
- [ ] C05 NPC Pack Opener stays grounded; worker settings F/Y and primary E/X prompts don't collide.
- [ ] C06 Front-desk customers redirect automatically when owner is absent, protected cards remain unsold.
- [ ] C07 No `formatCash(tip)` nil failure on a successful Perfect Deal; verify all three sell minigames.
- [ ] C08 Card money-claim and cutscene skip use intended UI and haptics, no overlay/glitch.
- [ ] C09 Studio camera Fixed after all tests; clean temporary lab and stop playtest.

### Section D: raise game design from 7.5/10 toward an evidence-based 8.5+/10
- [ ] D01 Five new players, no coaching; observe FTUE and apply top 3 friction fixes.
- [ ] D02 Record baseline metrics: onboarding completion, first session lengths, time to first purchase/reveal, early bounce.
- [ ] D03 Simulate 10 pack tiers, mutations, customer income, offline earnings, workers, gamepasses (when configured).
- [ ] D04 Balance 5-10m first session so first rewards and next upgrades are obvious and feasible.
- [ ] D05 Configure developer products/gamepass IDs or fully hide sales; audit odds/eligibility and receipts.
- [ ] D06 Physical mobile/console tests, 2p/6p server stress; fix crashes, FPS drops, queue freezes, saving.
- [ ] D07 Make skilled manual selling meaningfully distinct from automation, but never punish AFK players excessively.
- [ ] D08 Verify 9 quest objectives rotate and save/reload correctly; avoid repetitive delivery-only dailies.
- [ ] D09 Add/readable rare-card inspect or owner-flex opportunity to physical collection wall.
- [ ] D10 Accurate Index displays all 150 cards and 900 mutation states; do not enable unfinished Rebirth.
- [ ] D11 Instrument monetary sources/sinks and device-specific tutorial drop-offs.
- [ ] D12 Post closed beta: revise subjective rating from actual data, not promises.

### Section E: discovery and launch
- [ ] E01 Final clickable experience title tested/selected.
- [ ] E02 512x512 icon using actual pack/card design, shrink-test 160px.
- [ ] E03 At least 2 polished 1920x1080 thumbnails (shop fantasy + revealing 3 cards).
- [ ] E04 Honest short game description: 10 packs, 150 base cards and rare mutations.
- [ ] E05 Actual Roblox dashboard asset upload/metadata configuration, platform policies reviewed.
- [ ] E06 Small controlled beta after checklist P0 completion, measure real players before promotion.
- [ ] E07 Sustainable first 4-week LiveOps roadmap, analytics review after each update.

## 9. REFERENCE LOCATIONS (USE ACTUAL STUDIO PATHS)

```
ReplicatedStorage.CardShop.Configs.AdminConfig
StarterGui.CustomHotbar.Hotbar.1..6.Image
StarterGui.CustomHotbar.HotbarController
ReplicatedStorage.CardShop.Configs.PackConfig
StarterGui.PackOpeningUI.Root.Cards.Card1/2/3.DiscoveryBadge
StarterPlayer.StarterPlayerScripts.Cards.PackOpeningController
ReplicatedStorage.CardShop.Configs.PackOpeningConfig
SoundService.SFX.PackOpening.CardFlip
SoundService.SFX.PackOpening.PackRustle
SoundService.SFX.PackOpening.PackOpen
ServerStorage.SCS_Handoff_PolishBefore_20261009
ServerStorage.PackTextureAndScaleBefore_20261010
ServerStorage.PackPlacementRaycast_Before_20261010
ServerStorage.PlacedPackFloorFix_Before_20261010
```

**Existing image references:** first uploaded screenshot is uneven hotbar; second is `2 new players: 12/150 collected` with green badges. The six additional attachments are the prospective admins' Roblox profile screenshots. In the formatted `.docx`, the first two are included as reference figures.

## 10. NEXT AGENT START SCRIPT

> Continue the Soccer Card Shop release-polish handoff at place `118444757719309`. Read `SCS_RELEASE_POLISH_HANDOFF_2026-10-09.md` fully. Confirm Studio connection first, inspect actual HotbarController and PackOpeningController and screenshot references, back up each section, fix hotbar image optical baseline, then DiscoveryBadge transparent white/gold moving text, then pack flip/rustle/shake/white glow. Verify the six admin accounts' access without confusing display names and user IDs. Follow the P0 playtesting/economy/commercial readiness plan instead of making unrelated features. One section at a time, capture playtest screenshots, never publish without request, end with Studio CameraType Fixed and an honest completed-vs-pending report.

---

### Primary official documentation used

- Roblox Sound lifecycle and looping: https://create.roblox.com/docs/reference/engine/classes/Sound
- Roblox UIGradient behavior/performance: https://create.roblox.com/docs/reference/engine/classes/UIGradient
- Roblox UI appearance modifiers/UIStroke: https://create.roblox.com/docs/ui/appearance-modifiers
- Roblox onboarding/funnels: https://create.roblox.com/docs/production/game-design/onboarding
- Roblox retention guidance: https://create.roblox.com/docs/production/analytics/retention
- Roblox experiment/analytics: https://create.roblox.com/docs/production/analytics/get-started
