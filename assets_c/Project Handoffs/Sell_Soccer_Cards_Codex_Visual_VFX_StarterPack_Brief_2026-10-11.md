# CODEX TASK BRIEF — SELL SOCCER CARDS!

**Owner instruction:** Work on the independent visual/frontend stream while ChatGPT works on data/monetization and release QA. **Start at V01 WORLD MUTATION VFX**; it is a direct user priority.

**Target:** Roblox place `118444757719309`; Slime RNG is a separate READ-ONLY reference world.

**Critical:** Fira Sans, Scale-first, authored gradients, mobile and console, no generic frames, no unneeded excessive VFX. Do not edit Robux receipt processors, card income or the saved economy. Back up scripts, maximum 2 playtests per section, no publishing. Clone an approved starter pack UI from Slime RNG only after inspecting, and do not enable any buy prompt without a verified backend/product ID.

Full master handoff: `Sell_Soccer_Cards_Master_Handoff_Parallel_Roadmap_2026-10-11.md`

## Your assigned work


**Claim/own these paths**: `StarterPlayer.StarterPlayerScripts.Core.WeatherWorldController`, weather VFX asset containers/emitters and their authored visual helpers, `StarterGui.MainHUD.Frames.Shop` **frontend only** for starter card clone, isolated starter UI controller; pack/cutscene VFX and audio/animation scripts after enumerating exact paths; map VFX-only props. Do not alter `CardShopDataStore`, `DevProductService`, `GamepassService`, `MonetizationConfig`, central receipt state, payouts or odds. Coordinate before touching UI shared by others.

**Codex queue, in order:**

1. **V01 P0/P1 — Mutation WORLD VFX rework, owner's explicit priority.** Read-only inspect the soccer game `WeatherWorldController` and Slime RNG weather/VFX examples. Build distinctive, environment-scale states for **Golden Hour, Blizzard/Diamond, Rainbow, Blood Moon and Aurora Borealis**, not just lighting changes. Use credible placement in the full six-plot world, distance falloff, sky atmosphere, environmental motion, modest audio, sparse localized particles/flipbooks and layered sky curtains where appropriate. Remove giant disembodied beam lines and particle spam. Rainbow must visibly affect the WORLD; code currently exits early for RAINBOW district accents. Existing lighting is liked—preserve or gently improve. Implement smooth transitions, cleanup on weather change, server synchronization, respawn, `SetLowEffects` and mobile budgets. Do not change mutation roll odds/economy. Demonstrate screenshots under NORMAL and each mutation from both near/far plots, plus a mobile Low Effects test. No flashing/overstimulation.
2. **V02 P1 — Study Slime RNG STARTER PACK in its separate reference place, copy authorized UI in Edit mode** to the soccer Shop, adapting to the *existing Fira Sans gradient system*, without changing the rest of the shop. Proposed content **$10K + one Gold Pack + one Team of the Week Pack for 9R, one-time**. Real product ID is **not yet supplied**. Show clear, truthful contents and disclosed random pack odds, with **Buy disabled/unavailable until backend/ID ready**. Clone only the necessary UI elements, not scripts or economy. Name clear slot hooks and notify ChatGPT for purchase wiring. No fake countdown, false discount or copy-paste style mismatch. Responsive on phone, desktop and console.
3. **V03 P1 — Pack opening cinematic polish.** Study Slime RNG reference and EA FC-style anticipation, maintain readable three-card reveals, individual foil hits, premium stingers/flip/rustle and correctly centered pack VFX across conveyor, hand and ground. R2 control should interact rather than collapse stages. Skip aborts every delayed callback/sound/tween exactly once. Keep first pull quick; rare pulls spectacular without overstimulation.
4. **V04 P1 — Customer minigame presentation & readability.** Animation, pacing and hitboxes for rapid bargain, timing ring and appraisal, without touching server settlement maths. Fix confusing feedback, overlapping labels, camera recovery and touch/gamepad focus. Notify ChatGPT before editing any `RapidSellController` that ChatGPT is also inspecting; one editor only.
5. **V05 P1 — World ambience/map/staging.** Stylized subtle ground details, atmospheric depth, shopfront environment and unobtrusive soundscape around all six plots. Avoid complex asset-heavy map redesigns, heavy particles or poor mobile performance.
6. **V06 P1 — UI visual QA.** Fix overlaps of global find announcements, Home, weather, player list, menus, hotbar, seller offers and ESC reminder; preserve authored UI and correct layering. Verify viewport scale, Fira Sans, `TextScaled`, stroke scaling and responsive hit targets. Respect tutorial/vote hide-Top logic. Do not alter analytics/controller business logic.
7. **V07 P1 — Rare worker-opened card moments.** Distinct credited notification/reveal for meaningful worker rare pulls (90+ OVR or exceptional mutation), bounded frequency, never commandeer the current player cutscene. Respect reduced effects/notifications setting and coordinate trigger with ChatGPT.
8. **V08 P2 — Badge icon *art only*, thumbnail, game icon suggestions.** Create five badge icons for each day after the owner approves names; **owner uploads**, ChatGPT wires BadgeService. Also visual candidates for launch icon, thumbnails and shop screenshots. Do not use unlicensed real-player photos/logos without approval.



## Return report
Provide exact modified script/UI instance paths, screenshots of Normal and five weather mutations, proof of Low Effects and cleanup, performance notes, a starter Shop UI path and purchase hook name (disabled until backend), and any unfinished issues. Alert ChatGPT before touching shared controllers.
