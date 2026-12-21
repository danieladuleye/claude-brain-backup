# *Start Your Own Country!* â€” Release v1 Game Design Document

> **Status:** Locked Core Loop (v1 Release Scope)  
> **Grounded in:** Live hands-on playtest teardown of *Build An Island!* & *Mini City Tycoon* ([hands_on_playtest_bible.md](./HANDS_ON_PLAYTEST_BIBLE.md))  
> **Platform Priority:** Mobile-first, seamless PC & Console parity. 6 players per server, each on their own island plot across open stylized turquoise ocean (no bridges â€” other players' progressed countries sit visibly across the water as social aspiration).

---

## 1. High Concept (One Page)
**You are the ruler of a tiny island country.** Build roads, homes, workplaces, and services; welcome quirky citizens off boats (and hire an Immigration Clerk to automate check-ins); pass ridiculous laws that everyone visibly obeys; react to live citizen tweets on `CountryBook`; survive weather & live mutation events; and grow a bare starter plot into a towering custom metropolis visible across the sea.

- **What nobody else combines:** *Mini City Tycoon*'s effortless road/building placement, clean HUD, living-world toys (Giant â†” Tiny scale, driving, weather/snow/night glow, citizen social feed) **+** *Build An Island!*'s Second-0 diegetic onboarding, 5-minute Merchant urgency, server-wide mutation events, and stacked playtime/offline retention loops.
- **Playable solo from second 0; louder with other players** (visiting other plots across the ocean, Co-Op Friend Helpers, server-wide Merchant stock & Parades, rare-drop broadcasts).

---

## 2. Finalized Core Loop (3 Nested Timers)

```mermaid
flowchart LR
    A["1. Build Country<br/>(Roads + Homes + Workplaces + Services<br/>with Auto-Face Road snap)"] --> B["2. Citizens Arrive & Work<br/>(First 3 checked in by YOU -> then<br/>Immigration Office Clerk automates!)"]
    B --> C["3. Pass Silly Laws & React<br/>(Citizens visibly obey + post live<br/>on CountryBook citizen feed)"]
    C --> D["4. Auto Tax Ticks + Live Events<br/>(+$X every 5s + 5-min Merchant Boat<br/>+ 10-15 min Weather/Mutation Events)"]
    D --> E["5. Expand 5x5 Plots & Town Hall<br/>(Cinematic 3D fly-over camera +<br/>new building tiers + Rare/Mythic Citizens)"]
    E --> A
```

### Micro-Loop (Every 30â€“60 Seconds)
1. **Place** Roads, Homes, Workplaces, Services, or Special Rare-Attractor buildings (snapped to grid, auto-facing nearest road).
2. **Welcome Citizens** arriving at your Dock on boats (manual 1-tap `âœ“` for the first 3 citizens â†’ then build the **Immigration Office** next to your dock so a Clerk NPC automates regular check-ins; you only get a shiny alert when a **Rare+ VIP citizen** docks).
3. **Earn & Reinvest:** Citizens walk your roads into homes and workplaces. Tax ticks automatically every 5 seconds (`+$X in 5s` right under your Cash pill â€” no tedious coin-chasing required, though bonus event/mutation drops can be collected).
4. **Pass Silly Laws:** Pick from 3 laws in your Law Book (60s cooldown). Every citizen visibly obeys within 1 second and posts hilarious reactions on **`CountryBook`**.
5. **Grow:** Spend Cash on higher-tier buildings (duplicate price scaling encourages tier diversity), unlock adjacent **5Ã—5 island plots**, and upgrade your **Town Hall (Levels 1 â†’ 6)**.

### Meso-Loop (Every 5â€“15 Minutes â€” Drives 30â€“45+ Min Sessions)
- **5-Minute Synced Merchant Boat:** Same stock for the whole server (`Merchant has restocked!` banner). Sells discounted basics + **rare Special Buildings** (Magic Tower, Alien Pad, Stage, Dojo, etc.) that attract Epic/Legendary/Mythic citizens. Includes **Rewarded Video Ad Restock**, **visible out-of-stock Robux buy** (100% policy-safe, zero blind gacha), and **Gift-to-Friend**.
- **10â€“15 Minute Server-Wide Live Events** (preceded by a 3-min countdown banner):
  - **Golden Tax Rain / Mutation Storm:** Beams strike buildings & citizens, applying `Golden`, `Frozen`, `Neon`, or `Giant` mutations (bonus tax multipliers) while filling a `0 / X Event Tokens` bar for a free **Event Crate** (visible odds).
  - **Dynamic Weather & Disasters:** Sunny, Rain, **Snow** (snowflakes + cozy winter lighting), Night (warm glowing windows & streetlamps), and **Mini Tornado / Festival Parade** events (pure visual spectacle + bonus drops â€” never destroys player buildings).
- **Playtime Rewards (12-slot 3Ã—4 grid)** + **Free Boost Charge every 4 minutes** so there is always a pulsing reward 2â€“5 minutes away.

### Macro-Loop (24 Hours & 7+ Days â€” Drives D1/D7 Retention)
- **Daily Free Crown Wheel â†’ World Wonders:** Free daily spin (`+3` to `+100 ðŸ‘‘ Crowns`) spent on iconic monuments (`Pisa Tower`, `Eiffel Tower`, `Colosseum`, `Pyramids`, `Giant Statue of You`, `Space Launchpad`).
- **Daily Quests with Scaling % Buffs:** Quests pay percentage multipliers (`+150% Tax 5m`, `+200% Tax 10m`, `"Play with a friend for 20m"`), and completing 3/3 grants **`2x Offline Tax (12 hours)`** â€” directly pulling players back tomorrow.
- **Offline Tax + Co-Op Friend Helpers:** Your Immigration Clerk and citizens keep earning while offline (capped at ~20â€“30 min equivalent so overnight doesn't skip whole levels). Friends toggled as **Helpers** can visit your plot across the sea and earn Cash for helping boost/manage your country.
- **Citizen Book Collection:** Silhouettes for undiscovered citizens with Crown/Cash rewards per completed rarity row.

---

## 3. Exact First 3 Minutes (Second-0 Onboarding â€” Zero Walls of Text)

| Time | Beat | Presentation & Juice |
| --- | --- | --- |
| **0:00** | Spawn directly **ON your own island plot** (pre-filled fun country name, 1-tap rename later). | **Zero popups.** Progressive HUD: only `$ Cash` (`+$5 in 5s`), `â˜… Lv 1 (0%)`, and oversized `Build` button visible. Other buttons hidden or padlocked. Maxed-out players' countries visible across open turquoise water. |
| **0:10** | **"Build your first road & cottage"** | Animated red ground chevrons + bouncing tap hand. Auto-Face Road snaps Cottage cleanly to the road. |
| **0:25** | **First Boat docks at your pier** | 1-tap `âœ“ Let In` on 2 starter citizens â†’ they walk your road into the Cottage, a tiny starter car spawns on the road, and income jumps `+$5` â†’ `+$50 in 5s`. |
| **0:45** | **"Give your citizens a place to work"** | Place first Workplace (`Farm` or `Bakery`). Citizens commute on your roads â†’ tax doubles. |
| **1:10** | **Law Book unlocks â†’ Pass `"Everyone Must Hop"`** | Every citizen hops within 1 second + funny **`CountryBook`** tweet pops (`@TinyBob: "My legs are on fire why did the mayor ban walking ðŸ˜­"`). |
| **1:45** | **Build Immigration Office next to Dock** | Clerk NPC moves in and automates regular boat check-ins (you only get alerted for **Rare+ VIP arrivals**). Tutorial banner clears cleanly (`"Now build the country of your dreams!"`). |
| **2:30** | **Town Hall Level 2** | Celebration card shows newly unlocked buildings + unlocks **Services** (`Water Tower`, `Wind Turbine`, `Park`, `Clinic`), **Merchant Boat**, and **5Ã—5 Plot Expansion** (cinematic 3D fly-over camera onto Plot #2). |
| **~10:00** | **Notification Opt-In** | Fire `ExperienceNotificationService:PromptOptIn()` ONLY after Lv 2 + first live World Event (never at second 0). |

---

## 4. Living-World Toys & Personality (Clipability Engine)
1. **Giant â†” Tiny Citizen Scale Toggle:** One tap shrinks your giant ruler avatar down to miniature citizen size so your own houses, streetlamps, and hopping citizens tower around you.
2. **Sprint + Drivable Vehicles:** Unlock vehicles with Cash/Crowns (starter hatchback, sports car, royal limo, police car). Unlocked cars both **populate AI traffic on your roads** AND can be **driven by you** around your country.
3. **`CountryBook` Citizen Feed:** Smartphone panel next to City Stats/Mood showing live citizen tweets reacting to:
   - Active silly laws (`"Tall hats for all!! ðŸŽ©ðŸ”¥"`, `"Walking backwards to work again ðŸ˜©"`),
   - Missing services (`"We have NO water!! ðŸ’§"`, `"Power is out in my house âš¡"`),
   - Live weather/events (`"IT'S SNOWING IN BLOXLAND â„ï¸"`, `"TORNADO OUTSIDE MY BAKERY ðŸŒªï¸"`).
4. **Full Weather & Day/Night Cycle:** Sunny, Rain, **Snow**, Cozy Night (warm lit building windows & glowing streetlamps), plus timed Mutation Storms & Mini Tornadoes.

---

## 5. Progression: Town Hall Levels 1â€“6 & 5Ã—5 Island Plots

| Town Hall Level | Land Plots | Citizen Cap | Key Unlocks |
| --- | --- | --- | --- |
| **1 â€” Settlement** | 1 | 12 | Roads, Cottage, Farm, Immigration Office, Law Slot #1 |
| **2 â€” Village** | 2â€“3 | 30 | Merchant Boat, Bakery, Services (Water, Power, Park, Clinic), Plot Expansion, Rare Citizens |
| **3 â€” Town** | 4â€“6 | 60 | Townhouse, Market, Gas Station, Cafeteria, Special Rare-Attractor Buildings, Epic Citizens |
| **4 â€” City** | 7â€“11 | 95 | Law Slot #2, Apartments, Factory, School, Fire/Police, Legendary Citizens |
| **5 â€” Metropolis** | 12â€“17 | 135 | Manor, Office Tower, Stadium/Funfair, Mythic Citizens |
| **6 â€” Empire** | 18â€“25 (full 5Ã—5) | 180 | Law Slot #3, Skyscrapers, Grand Bank, Space Launchpad |

### Economy Guardrails
- **Two currencies:** `$ Cash` (earned every 5s from citizens/workplaces + bounties/events; spent on buildings, roads, plots, vehicles, Town Hall upgrades) and `ðŸ‘‘ Crowns` (earned from Daily Wheel, Quests, Citizen Book rows, Live Events; spent on iconic World Wonders & prestige vehicles).
- **Duplicate Building Price Scaling:** Each extra copy of the same building increases in price (e.g., `Ã—1.15â€“1.25` depending on tier) so players naturally build diverse, higher-tier neighborhoods instead of spamming 100 cheap cottages.
- **Mood / Services Multiplier:** 4 core services (`Water`, `Power`, `Health`, `Fun/Parks`) + Laws drive Mood (`0â€“100`): `0.5Ã—` tax at 0 mood, `1.0Ã—` at 50, `1.5Ã—` at 100. Citizens never permanently leave.

---

## 6. Release v1 Scope (In vs. Post-Launch Updates)

| Release v1 (Ship Tight & Polished) | Post-Launch LiveOps Updates |
| --- | --- |
| Infinite stylized 3-part swimmable ocean (already built & verified in Studio!) + 6 open-sea player plots (no bridges) | **Update 1 â€” Military & Raids:** Guard Posts, Barracks, Troops, Pirate Raids, Friendly Army Battles |
| 5Ã—5 expandable island plots (cinematic 3D fly-over buy) + 6 Town Hall silhouettes | **Update 2 â€” Biome Maps:** Snow Island, Volcano Island, Desert Island |
| ~35â€“40 cohesive low-poly/stylized pieces (Roads, Homes, Workplaces, 4 Services, Special Attractors, Decor) | **Update 3 â€” Transit & Air:** Trains, Bridges, Planes, Helicopters |
| Boats + Immigration Office Clerk + 18â€“24 distinct animated Citizens (Common â†’ Mythic) | **Update 4 â€” Prestige / Founding a New Country** + Extra Save Slots |
| 8â€“10 Silly Laws + `CountryBook` citizen feed + Day/Night + Rain/Snow/Mutation/Tornado events | Pickpockets / Crime minigames (only if players ask for more manual dock work) |
| Giant â†” Tiny scale toggle, Sprint, 3â€“5 Starter Vehicles, Visiting other players' plots, Co-Op Helpers | Trading / Auction House |

---

## 7. Monetization Blueprint (Proven High-Conversion Stack)

| Category | Item | Price (R$) | Why It Converts |
| --- | --- | --- | --- |
| **Impulse (<100)** | `2X Level Speed` | 99 | Fast Town Hall & unlock progression |
| **Impulse (<100)** | `Season Country Pass` | 69â€“99 | Free vs Premium side-by-side 3Ã— reward track |
| **Impulse (<100)** | `Double Offline Tax` | 29 | Offered once on welcome-back modal |
| **Core Mid-Tier** | `2X Tax` | 249â€“299 | Core economy multiplier |
| **Core Mid-Tier** | `Super Clerk` | 149 | 2Ã— boat frequency + boosted Rare/Epic citizen chance |
| **Core Mid-Tier** | `Pro Builder` | 149â€“199 | Paint any building + Disable Grid + Disable Collision (surfaced right inside Build Mode!) |
| **Core Mid-Tier** | `VIP Ruler` | 299 | Custom Flag/Name, Crown/Cape, VIP Chat Tag, VIP Cars, Extra Save Slots |
| **Whale Creative** | `Sandbox Mode` | 799â€“999 | Toggleable Infinite Cash & All Buildings Unlocked in Settings |
| **Repeatable / Ads** | `Server Parade (1.5x Tax 5m)` | 49 | Social flex for the whole server |
| **Repeatable / Ads** | `Merchant Out-of-Stock Buy` / `Restock [AD]` | 29â€“499 / Free Ad | Exact visible item (100% policy-safe, zero blind paid RNG) |
| **Social & EBP** | `Gift-to-Friend` on every pass + `Roblox Premium (2x Offline Tax)` | â€” | Multiplies viral gifting & Engagement-Based Payouts |

---

## 8. UI / UX & Technical Standards
- **Clean Icon-Only Perimeter HUD** (steal *Mini City Tycoon*'s layout):
  - Top: `â˜… Country Lv %`, `$ Cash [+]` (`+$X in 5s` beneath), `ðŸ‘‘ Crowns [+]`, `Day X | Clock + Weather icon`.
  - Left rail: Toy-box toggles (`Scale Giant/Tiny`, `Sprint`, `Drive Car`).
  - Bottom rail: `Stats / CountryBook`, `Vehicles`, `5Ã—5 Plot Map`, oversized `Build`.
  - Right rail: `Laws`, `Merchant` (also teleports you back to your dock!), `Shop`, `Quests`, `Playtime/Daily`, `Settings`.
- **Zero Clutter Rules:** Opening Build Mode hides all side rails; opening any modal softly blurs the 3D background; max 1 optional promo per session and **nothing sold in the first 5 minutes**.
- **Performance Targets:** 60 FPS PC / 30+ FPS low-end mobile; client-side citizen rendering with LOD beyond nearest 120â€“150 citizens; server-authoritative cash, placement, plots, boats, and purchases.

---

## 9. Next Ordered Studio Build Roadmap (When We Resume)
1. **Island Plot Foundation & Spawn:** Re-enable/rework the 6 open-sea player plots (irregular stylized shorelines over our verified infinite 3-part ocean, zero bridges, player auto-spawns directly on their own plot).
2. **Core Placement Engine:** Road + Building placement with 2-stud grid snap, **Auto-Face Road**, green/red ghost preview, move/rotate/sell, and server validation.
3. **5-Second Tax Ticker + Boats + Immigration Clerk:** First 3 manual check-ins â†’ Immigration Office Clerk automation â†’ citizens walking roads between Homes & Workplaces.
4. **Laws + `CountryBook` Feed + Services/Mood:** 8 launch laws with instant visible citizen obedience + live `CountryBook` tweets + 4 Services (`Water`, `Power`, `Park`, `Clinic`).
5. **Town Hall Lv 1â€“6 + 5Ã—5 Plot Expansion Fly-Over + Clean HUD:** Progressive HUD disclosure, 3D fly-over plot buy, and polished UI.
6. **Retention, Events & Toys:** 5-min Merchant Boat, Day/Night + Rain/Snow/Mutation/Tornado events, Daily Crown Wheel + World Wonders, Giant â†” Tiny scale toggle, Vehicles, Playtime/Daily/Quests, and Gamepasses.

