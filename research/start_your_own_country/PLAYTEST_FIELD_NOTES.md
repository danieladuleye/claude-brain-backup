# Live Hands-On Playtest Research Field Notes
Started: 2026-12-21 05:01 AM (CST)
Driver: Safe OS-level GDI screen capture + Win32 SendInput hardware scan codes (zero memory access)

---
## GAME 1: Build An Island! (PlaceId: 101949297449238, UniverseId: 7541395924)
Session Start: 05:01 AM

### [05:01] Initial Join Snapshot (`g1_00_start.jpg`)
- Player (`vvv` / `yo_aduns`) starts with 7.5k Gold (`7,566` on leaderboard), 39k Wood, 276 Stone, 41k Gold Ore, 188 Gold Bars, 536 Cactus, 3.7k Corn/Honey, 35k Red Wood, 15k Dark Crystal, 18k Wheat, 460 Hay, 2 Clover.
- Other players on server: `Erioxy` (3.3M Gold), `kendry098gamer` (3M Gold), `GroovyFlea2002` (24,636 Gold) — huge social aspiration gap visible right on leaderboard AND physically visible across the open turquoise water (NO bridges between islands!).
- HUD layout:
  - Left: Floating icon+number resource stack (NO heavy container box, crisp black-outlined text, auto-craft green circular arrows on refined resources).
  - Top-right: `Get Update Notification` + `Free Potions! (12)` pills + Roblox Leaderboard.
  - Right vertical nav: `Shop`, `Upgrades`, `Helpers`, `Merchant`, `Bee Pass`, `Quests`.
  - Bottom-right utility row: Playtime Gifts (`!`), Daily Calendar (`!`), Index/Save, Codes (`!`), Settings.
  - Bottom-center: 10-slot Roblox backpack hotbar (placeable furniture/crates/extractors, potions, seeds, honeycomb).
- Live Event active at spawn: Sparkling blue particle beams falling onto the golden tree (`FROZEN INDEX` text above neighbor / weather mutation aura) + Red Barn (`LIMITED TIME 0/5 Animals`).

---
## GAME 1B: Build An Island! — FRESH ALT TUTORIAL STUDY (UserId: 5235433479)
Session Start: 09:51 AM

### [09:51] Second-0 Onboarding Masterclass (`00_spawn_second_zero.jpg`, `01_starter_island_layout.jpg`)
- **Zero text popups, zero dialog boxes, zero UI walls at Second 0.**
- **Progressive HUD Disclosure:**
  - Left resource stack starts with ONLY `Gold (0)`, `Wood (0)`, `Stone (0)` (+ seasonal token). None of the 12+ late-game refined resources appear until unlocked.
  - Right nav bar shows `Upgrades` with a **padlock icon** (teasing future depth without overwhelming new players).
- **Diegetic 3D World Tutorial:**
  - Stone Axe is ALREADY equipped in the player's hand on frame 1.
  - Glowing animated **red chevron arrow trail** on the ground runs straight from the player's feet to the nearest Palm Tree (3 studs away).
  - Floating **animated white cartoon clicking hand** bounces right beside the character until the player swings the axe — 100% language-agnostic (works for 6-year-olds globally!).
  - After chopping the first tree (gives `4 Wood`), the red chevron trail dynamically re-routes to the next tree immediately!
- **Starter Island Footprint (~36×36 studs):**
  - 1 compact green studded grass square with thin tan sand beach border, 2 fast-regrowing Palm Trees (~40s regrowth, 4 Wood each), 2 Stone Rocks, Merchant Mike + Red Boat right on the pier, and **ONLY 2 White Expansion Pads** (`0/10 Wood` south pad, `0/5 Stone + 0/5 Wood` west pad).
  - Directly in the spawn camera sightline across the turquoise water sits a **developed endgame neighbor island with Big Ben & Eiffel Tower** — instant Day-0 social aspiration!

### [09:53 - 10:07] Fresh Alt Tutorial Progression & Pacing (`02`..`10` screens + `clip01`..`clip06`)
- **Exact Early Progression Chain:**
  1. `0:00` Spawn with Stone Axe already in hand -> red chevron arrow trail -> chop 2 Palm Trees (4 Wood each, ~40s regrowth).
  2. `0:30` Mine 3 Stone Rocks on starter tile (tool auto-switches to Pickaxe on approach, zero hotbar switching!) -> `5 Stone`.
  3. `0:45` Stand on `0/5 Stone + 0/5 Wood` white pad -> **POP!** Entire raised cliff plateau + wooden stairs + **Sawmill** + Pine Tree + 2 new expansion pads (`0/3 Planks + 0/5 Wood` and `0/5 Planks + 0/25 Wood`) rise out of the water!
  4. `1:00` Red arrow directs straight up new wooden stairs to the Sawmill -> craft Wood Logs into Planks -> feed `0/3 Planks + 0/5 Wood` and `0/10 Wood` pads -> unlocks further tiles & Merchant Sell/Buy loop.
  5. **Notice `Upgrades` button** starts **padlocked** on right nav until early milestone reached.
  6. **Even brand-new players immediately experience server-wide Magic Rain Events** (`Collect Magical Resources! 0/800 - EARN FREE TOKENS`) + `SUPER CHEST` countdown timer at top-center!
  7. **Smart `ExperienceNotificationService:PromptOptIn()` Timing (`08_notification_optin_timing.jpg`):** Fires ONLY ~12 minutes into the first session, right after first expansion & during an exciting live Magic Rain event — NEVER at second 0!

---
## GAME 2: Mini City Tycoon by Aurion Games (PlaceId: 117267104715569) — FRESH ALT PLAYTEST
Session Start: 10:08 AM
Account: MelaninPuppy (fresh Level 0 tutorial + progression study)
