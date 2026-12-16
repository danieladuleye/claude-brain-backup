# SELL SOCCER CARDS!
## Closed-beta readiness, monetization, badges, launch event and development roadmap
**Working plan | 10 October 2026 | Place ID: 118444757719309 | Owner: yo_aduns**

> **Status legend**: IMPLEMENTED = exists in the current Studio working build; STAGED = configuration/UI scaffold exists but it does not constitute a functioning live product; PLANNED = agreed direction that still requires work; RELEASE BLOCKER = do not open public release until verified. This document is a handoff and implementation plan, not a claim that the project has been published or fully playtested.

## 1. Executive decisions

- Keep the core fantasy **own a soccer-card shop**. The release needs to be fun without the future Ultimate Team mode. Do not pile on unrelated mechanics to address repetition.
- Closed beta comes before the release package. Invite roughly **3–8 trusted friends**, preferably including PC, mobile, Xbox and PlayStation. Gather genuine first-10-second reactions and a 15–25 minute session, not just compliments from informed testers.
- **Auto-Collect Cash** is a **129 R$ draft-price gamepass** that automatically claims money earned by cards every **90 seconds**. It does not open packs, collect cards or sell them. Existing pack-opening/buyer automation is a separate gameplay system.
- **Offline Earnings 2x**, if sold, is **a one-time developer product applied to that offline payout only**, not a 10x payout and not a permanent gamepass.
- The online dealer's Robux pack purchases require **one developer product per pack**. The Upgrades frame requires **one developer product per purchasable upgrade level**, priced by the corresponding tier. The shop has **five separately configured cash pack products**.
- Do **not** publish developer-product IDs merely because a pricing manifest exists. Every paid path needs the correct receipt handler, persistence, policy checks, actual price display and negative tests.
- Admin permissions: only **yo_aduns** can grant/revoke administrator status. All admins must be protected from other admins' ban actions; protection is enforced **on the server**, before `BanAsync` or any kick broadcast.
- Launch day can feature a **controlled 30–45 minute owner-run Admin Abuse launch party**, after a stable public release. Do not allow events to overwrite saves, grant unlimited money or bury new users under UI.

## 2. Changes investigated this session

### Weather UI: cause and correction

**Root cause #1 (confirmed in script)**: `MainHUD.WeatherPrototypeController` used to set `MainHUD.Enabled = TutorialCompleted`. Since the script is a child of MainHUD, this hid the *entire HUD*, not just the weather widgets, while a tutorial was active.

**Root cause #2 (confirmed in script)**: the weather announcement started as `Visible = false` and the non-Sunny transition did not explicitly set it visible when a new weather event began. As a result, the announcement could animate invisibly.

**Other reliability issue**: the old transition state tracked the mutation name only. A weather timer reset or same-key Admin Abuse event could leave the status stale. New logic also watches weather revision and deadline, and re-arms visibility when the tutorial ends.

**Changed in Studio (IMPLEMENTED in current working edit session):** stop toggling the full HUD, hide only the weather banner and status during FTUE, make the event announcement visible before sliding it in, hide it after sliding out, watch `WeatherRevision` and `EndsAt`, and restore status after tutorial completion. A runtime check confirmed the main HUD stayed enabled and Sunny showed a live countdown. A full non-Sunny event transition after the latest edit still needs verification.

**Expected natural cycle:** ten minutes of Sunny followed by five minutes of an active mutation; the server rotates through Gold, Diamond, Rainbow, Blood and Aurora. This design means **not every join shows dramatic weather immediately**. During tutorial, weather chips are intentionally minimized. After tutorial, the right-side chip should remain visible, even when Sunny.

**Required tests:** join mid-Sunny; join mid-Aurora; finish tutorial during another weather; Admin Abuse changes the mutation, overrides and ends it; repeat the same weather; reset the timer; die/respawn; leave/rejoin; check mobile safe areas and console UI. Reject freezes at 00:00 and any case where the entire MainHUD disappears.

### Owner-only Admin Permissions: Edit-mode layout and access

**Built in StarterGui Edit mode (IMPLEMENTED):** `MainHUD > Frames > Admin > Inside > Main > AdminRolesSection`. It is not a detached screen or runtime-only UI. The new segment uses an existing Admin title treatment, heavy Fira-style typography, gradient green Grant and red Revoke controls, existing border/stroke language, a username or numeric User ID field and a scrollable administrator roster.

**Responsive polish this session:** the section is now approximately 72% of the Admin scroll viewport height, with Scale-first positions and sizes. The member list scrolls independently rather than compressing all names into tiny type. A screenshot review found the prior tall section clipped under the fixed Admin header; it was shortened and the list/Status gap tuned. The final 72%-height authored layout is in Studio Edit mode. Final short-screen gameplay verification is still required.

**Server authority (IMPLEMENTED but needs live-cross-server test):** numeric User IDs, immutable owner, server-side grant/revoke, persistent override store, recheck before banning an administrator and admin access attributes refreshed after changes. Current configured static administrator roster contains seven users, including yo_aduns. Do not run live BanAsync tests on friends. Test ban *rejection* in Studio and test persistent grant/revoke with dedicated tester accounts in a safe environment.

**Closed-beta UI rule:** hide Admin Permissions entirely for non-owner administrators; never rely on the hidden button as the security barrier. Make revocation remove permissions, not merely hide the UI. If cross-server permission data cannot be verified, fail closed on destructive actions.

## 3. Monetization: finalized categories, wiring required

### A. Four permanent gamepasses (STAGED, not sale-ready)

| Pass | Draft price | Benefit | Guardrail |
|---|---:|---|---|
| Auto-Collect Cash | 129 R$ | Claim accrued cash from owned cards every 90 seconds | Does **not** collect/sell cards or open packs. Separate from free manual Claim All. |
| 2x Cash | 199 R$ | 2x applicable cash earnings | Clearly define what is doubled; prevent payout duplication. |
| Fast Packs | 149 R$ | 25% faster pack timers | Server-enforced, persistent ownership, no free-purchase bypass. |
| VIP | 299 R$ | 2x cash, better customer deals and more bargaining patience | Define interaction with 2x Cash before selling. Recommended: **do not** silently stack VIP+2x into 4x. |

**Price labels are proposals in the current config**, not verified regional customer prices. All PassIds are still zero. The ownership script and shop presentation need end-to-end testing before enabling.

### B. Repeatable developer products (85 staged SKU slots)

| Store/feature | Product count | State and intended implementation |
|---|---:|---|
| Online dealer: Bronze, Silver/Street, Rising, All-Star, World Class, Ultimate, Golden, Legend, Icon, Immortal | **10** | Individual product ID for each of the **10 actual PackConfig keys**. Dealer cash pricing is separate; buying a pack with Robux is a paid-random-item path. Manifest exists but purchase fulfillment and odds gating are not production-ready. |
| Upgrades UI | **66** | Ten upgrade categories with 66 total purchasable levels. Each level needs its own product ID; buying must target the *current, next* level only. Server checks costs/ownership and grants once. |
| Cash packs | **5** | Individual amounts and prices aligned to economy progression. `CashAward` and product IDs are currently placeholders, not live grants. |
| Open Now | **1** | Single targeted pack timer skip / saved credit. Pending receipts and restoration must be tested. |
| Open All | **1** | Open owned placed packs. Prevent double-open or cross-owner pack interaction. |
| Personal 10x Luck, 15 min | **1** | Personal boost only, not server luck. Do not activate until real final outcome odds with active modifiers are accurately displayed and paid-item eligibility is checked. |
| **2x Offline Earnings** | **1** | Multiplies only the away-time payout once; the current handler is intentionally disabled until receipt-safe offline credits and claim logic exist. |
| **Total** | **85** | Product IDs are still 0: **not live or confirmed purchasable**. |

**Important count correction:** The game currently has **10 configured pack types, 150 card catalog entries and 66 upgrade levels**, not fifteen packs in the current config. The earlier release ambition was **15 packs with 10 possible cards each**. We need to decide whether to create and test five additional pack types, or ship the current 10-pack structure with 150 collectible cards. Never announce 15 existing packs until they are really implemented and balanced.

**Tier pricing:** the current manifest converts the reference cash price to a suggested Robux bracket. This is a starting point, not an automatic profitable/fair price. The player must only see their currently relevant upgrade level. A bought tier cannot be replayed to skip ahead or replayed after reconnect to grant another level.

### C. Server Luck (PLANNED addition; not included in the 85)

Keep the launch-day **owner/admin-activated server luck** separate from paid server luck. Later add **one** clearly labeled repeatable *2x Server Luck for 15 minutes* product if testing shows this is worthwhile. Announce who boosted the server, show the multiplier and countdown in a compact weather/luck widget, and explain whether boosts extend, add or replace. **Proposed rule:** extend an existing 2x server boost rather than multiply it indefinitely. Personal and server boosts must have a documented cap and mathematically correct displayed odds. No purchase prompt during tutorial.

The comparator game Slime RNG has a distinct server-luck concept in its luck-ladder/admin systems. That is inspiration, not proof that its exact price or formulas suit this shop. Do not copy undocumented probabilities.

### D. Non-negotiable purchase engineering

- Developer products must be fulfilled through a **single server-side `MarketplaceService.ProcessReceipt` owner**, with a durable receipt journal and idempotent grants. Retries and reconnects cannot grant twice or lose the item.
- Every one of the 85 SKU mappings needs the correct real creator-dashboard ProductId; do not infer IDs or silently cross-wire pack types. `PassId = 0` / `ProductId = 0` disables a paid path.
- Show **actual user-visible Robux prices at runtime**, compatible with managed/regional pricing. Never promise that the configured draft price is what the user will be charged.
- Paid random pack products, including indirectly purchased random items and paid luck modifiers, need pre-purchase **final numerical outcome odds**, accessible disclosures, and `PolicyService` eligibility handling. Boosted odds displayed must update when modifiers change.
- Cash packs should give a useful but non-economy-breaking amount at each progression tier. Free players must be able to progress; avoid coercive popups, essential controls behind paywalls, or relentless offers in the first session.
- Reconcile VIP/2x Cash, offline awards, Server Luck versus Personal Luck, pass ownership updates, returning customers, refund/failed purchase messaging, and duplication/exploit simulations before sales go live.

## 4. Badges: initial batch and roadmap

**Current state:** the code search did **not** find an implemented `BadgeService:AwardBadge` award path. These badges are PLANNED until Creator Dashboard badge IDs, icons and server achievement triggers are wired.

### First five release badges (priority batch)

| Badge | Exact condition | Purpose |
|---|---|---|
| Shop Owner | Join and load a valid shop profile for the first time | Immediate identity / collectible. |
| First Pack | Successfully open your first pack | Early action and onboarding completion. |
| First Sale | Complete the first actual customer trade | Teaches the shop fantasy. |
| First Upgrade | Buy your first permanent upgrade | Introduces investment and progression. |
| Lucky Pull | Obtain a card from the defined rare-or-higher tier | Early anticipation and sharing. |

### Later free achievement badges (additional waves)

- **10 Packs Opened**: meaningful repeat engagement without AFK farming.
- **50 Unique Cards**: collection breadth, not repeated copies.
- **First Mutation**: receive any non-Normal mutation.
- **Legendary Pull**: obtain a card flagged Legendary or above.
- **Full Set**: complete any 9/9 index set.
- **100 Customers Served**: prove shop mastery.
- **Aurora Hunter**: receive an Aurora-mutation card during an Aurora weather event (if event tagging is available and auditable).

All badges must be awardable for free play, never exclusively from a Robux purchase. Avoid retroactive inaccuracies, award on the server after committed data changes, and check whether the user already has a badge before repeated requests. Create badge icons as 512x512 artwork with important imagery within the circle. Roblox currently allows **five free badge creations per owned game per 24-hour GMT period**; batch the rest on later days to avoid unnecessary fees. See official references below.

## 5. Release-day Admin Abuse event: controlled launch party

**Plan, not a scheduled automation:** start only when public servers, saving and analytics are stable. Suggested event duration **30–45 minutes**, owner-operated, with a moderator present. Announce event timing beforehand. Do not schedule until the release date and time are decided.

| Moment | Planned activity | Safety conditions |
|---|---|---|
| 0–5 min | Welcome announcement and short 2x server luck | No forced tutorial skip or pop-up flood. |
| 5–12 min | Golden Hour + modest dealer restock | Weather modifiers affect packs, not already owned cards. |
| 12–20 min | Community vote: next weather or shop boost | Filter text; prevent duplicate votes and excessive chat. |
| 20–30 min | Rainbow or Aurora event, optional 4x *admin* luck for a short window | Do not stack uncapped multipliers; disclose live odds. |
| 30–40 min | Finale with rare-but-balanced pack spawns and another short global message | No economy-breaking cash drops, no pack spam or giant fullscreen UI. |
| End | Weather returns to Sunny, boosts expire cleanly, clear end message | No restart unless an incident requires it. |

**Admin privileges:** friends with admin can help host, but cannot ban other admins, grant/revoke roles, wipe saves, or permanently override the owner. Owner-only permission section lives inside the regular Admin panel. Keep a written log of grants/revocations and impactful global actions. Prefer a simple preapproved event sequence to improvised commands.

**Backups and contingencies:** snapshot critical game configuration before launch, use a kill switch for every timed boost/event, rehearse once on test servers, and have a rollback plan for server errors. Avoid manually giving rare cards to selected friends during launch: it undermines the collectible economy.

## 6. Closed-beta acceptance checklist

**Core progression:** start with nothing -> one truly free starter pack -> place -> wait -> open -> claim -> build front desk -> sell -> upgrade/order -> leave/rejoin. No paid restart tax, lost cards, unrecoverable debt, duped cash or infinite free-pack exploit.

**Selling:** server-approved alignment at Trigger, first-person camera above the desk obstruction, customer in frame, free cursor, subtle parallax, accessories hidden, clean exit/respawn restores camera and movement. Yes/No glyphs appear only during decisions and match each controller.

**Input:** Xbox B and PlayStation Circle both skip pack cutscenes, and close menu screens. A/Cross remains Jump. R2/RT is physical aim-and-claim, place pack and designated pack interactions. No reused X/Square keybind implied for unrelated actions. Close keybind badges centered outside buttons with enough safe-area space. No controller select trap or overlapping glyphs.

**Mobile/tablet/PC:** test at small phone, tablet, common laptop, and a large desktop display. TextScaled without unreadable 8px labels, safe areas respected, UI strokes scaled, no offscreen close icons, text boxes remain visible when keyboard opens, no flicker or infinite screen shade.

**Weather:** Sunny chip stays visible after tutorial; new weather's banner visibly slides from top and status slides into the right; timer updates; state recovers after reconnect/respawn and Admin Abuse resets.

**Security/multiplayer:** plot isolation, server-side purchases, no unauthorized cash/pack grants, server-protected Admin BanAsync, owner-only role writes, cross-server grant/revoke synchronization and no client-trusted permissions.

**Performance:** mobile-first render test, cosmetic FX quality setting, avoid UI over-stimulation, NPC/worker pathfinding under load, update loops without high per-frame allocations. Target simple gameplay legible without audio.

**Data safety:** save before/after selling, delivery and opening. Stop beta expansion on any reproducible card loss, receipt double-grant, negative balance without recovery, or tutorial state corrupted by rejoining.

**Beta test:** 3–8 trusted friends, two short rounds of testing, one after fixes. Ask each to write the moment of first confusion or boredom, first 10-second comprehension, whether they return tomorrow, and 1–10 enjoyment. Use the separate closed-beta test protocol in the handoff.

## 7. Prioritized roadmap

| Phase | Priority | Deliverables | Gate to move on |
|---|---|---|---|
| A. Safety and clarity | NOW | Fix/show weather widgets; verify Admin Permissions on all screens; camera/controller glyphs; eliminate tutorial dead ends; save/load and exploit QA. | Two clean internal runtime passes plus specific regression checks; no P0/P1 issues. |
| B. Closed beta | NEXT | Give 3–8 friends a normal new-user experience and bug reporting template; test first 10s, first 10m and reconnect. | Fix all blockers and high-severity issues; repeat tricky cases. |
| C. Release foundation | AFTER BETA | Balance conveyor pack mix for wealthy players, packs and timers, NPC selling variety, customer personalities, collection indexing and accessibility; decide 10-versus-15 release pack scope. | Gameplay is enjoyable and understandable without developer explanations. |
| D. Paid products and trust | AFTER CORE | Real 4 pass IDs; 85 product slot IDs; per-product receipt handlers, dynamic pricing, purchases and probability policy checks; test pass stacking and economy simulations. | No unfulfilled charges or duplicate rewards; odds and eligibility compliant. |
| E. Launch package | BEFORE PUBLIC | Experience icon, 2–3 honest thumbnails, concise description, screenshots, categories, promotional text, social/invite/favorite UI, initial 5 badge IDs and server triggers. | Assets and badges truthful to gameplay; platform approval complete. |
| F. Launch-party operations | RELEASE DAY | Moderated 30–45 minute Admin Abuse event with luck/weather/restocks/vote, alerts, and rollback switch. | Servers healthy; save errors zero; end of event restores default state. |
| G. First 72h | POST-LAUNCH | Track first action, tutorial completion, average first 10-minute session, rejoin saves, crash/errors, purchase funnel and abandoned steps. Fix top friction before adding features. | Stable sessions and measurable retention trends, not guesswork. |
| H. Regular improvements | WEEKS 1–4 | More interesting customer types, differentiated sales, quests beyond deliveries, collection flex, polished social announcements, scheduled weather variations, targeted pack updates. | Repeat loop stays fun without flooding screens. |
| I. Major updates | LATER | Ultimate Team built from best cards; fantasy Premier League-style PvP matches; extra collectible categories; deeper social competition and seasonal events. | Prototype each feature independently, mobile-first, and do not break shop loop. |

## 8. Current risk register

**P0 / release blocker**: saving/card loss or duplicate grant; product receipt granting twice; admin banning another admin; user unable to get through free tutorial; lost interaction after cutscene; wrong player's plot affected. These require reproductions, code fixes and repeat tests.

**P1 / beta blocker**: weather UI missing or hiding MainHUD; admin role section overflowing; controller glyphs obscuring buttons; first-person camera obstructed; no audible failure feedback; Shop/Upgrades promise purchasable products with ProductId zero.

**P2 / post-beta polish**: UI microalignment, cosmetic VFX restraint, quest breadth, audio mixing and customer-dialogue variety. Prioritize by how often testers notice a defect and whether it causes session abandonment.

**Verified this session:** the connected working build's `WeatherPrototypeController` had the full-HUD toggle and invisible-banner bug; both were edited. The sunny status timer and HUD-enabled state were checked in a runtime test, without new errors in the log inspected. The owner-only Admin Permissions panel was built in Edit mode and visually checked; after a viewport-clip issue, its size was reduced and its list/status spacing was retuned. **The final non-Sunny banner, final admin panel spacing, real console hardware, cross-server admin synchronization and full beta run have not been fully verified. No publish action was taken.**

## 9. Reference notes

- Roblox Creator Hub, Paid random items policy guidelines: https://create.roblox.com/docs/production/monetization/paid-random-items
- Roblox Creator Hub, Developer Products: https://create.roblox.com/docs/production/monetization/developer-products
- Roblox Creator Hub, Regional pricing: https://create.roblox.com/docs/production/monetization/regional-pricing
- Roblox Creator Hub, Passes: https://create.roblox.com/docs/production/monetization/passes
- Roblox Creator Hub, Badges: https://create.roblox.com/docs/production/publishing/badges
- Roblox Creator Hub, Retention analytics: https://create.roblox.com/docs/production/analytics/retention

### Next-chat handoff

Open **Sell Soccer Cards!**, place ID **118444757719309**. Prioritize confirming the weather announcement `Visible` fix and the 72%-height owner-only Admin Permissions layout on small/large screens. Verify that the Admin Authority module refuses admin-on-admin bans and persists grants/revokes across server changes. Then execute closed-beta protocol. Maintain 2-playtest maximum per work cycle, avoid publishing before verification, preserve Fira Sans and the authored UI style, use Scale-first layouts, and keep monetization disabled until every purchase path is receipt-safe and policy-compliant.
