# Building a game: production method, architecture, QA, publishing and release controls
**Primary:** [Roblox Prototyping](https://create.roblox.com/docs/production/game-design/prototyping), [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox), [Performance optimization](https://create.roblox.com/docs/performance-optimization), [Security tactics](https://create.roblox.com/docs/scripting/security/security-tactics), [Publishing games](https://create.roblox.com/docs/production/publishing/publish-games-and-places), [Rojo](https://github.com/rojo-rbx/rojo), [Wally](https://github.com/UpliftGames/wally), [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore).

## End-to-end stages
**Discovery:** audience, fantasy, competitor research, core-loop hypotheses, vertical-slice risk list.

**Preproduction:** paper/studio prototype to find fun; choose scope; select art language and device plan; design first-action onboarding; write a one-page GDD and objective acceptance criteria. Don't spec 30 systems before proving one.

**Vertical slice:** one genuinely playable loop, one reward/goal, one example upgrade, readable UX, reliable save state, clear failure/retry. Show externally and learn.

**Production:** expand data-driven content, durable economy, quests, social features, monetization, cross-device controls, localization, quality. Add runtime configs, analytics and test coverage before complexity compounds.

**Release candidate:** two full clean-room device playtests; save/load across servers; receipt idempotence; performance budgets, moderation compliance, metadata screenshots, marketing tracking, incident procedure.

**Launch:** small observable audience, monitor error/retention/funnels, prioritized hotfixes, increment distribution only when healthy.

**LiveOps:** operating cadence, economic safety, events, community feedback and growth experiments.

## Scope-control principles
- **One mechanic at a time:** know which design question the implementation answers.
- **Vertical slice before content volume:** 1 good item/tool/map before 100 clones.
- **Reusable data-driven systems:** define content in tables and templates; costly to update every individual prefab manually.
- **Performance as a design constraint:** mobile-friendly interactions and geometry from day one.
- **Source/logic ownership:** clearly distinguish code that lives on the server vs client, authored UI/asset instances, and feature flags.
- **Definition of done:** playable, instrumented, tested on relevant devices, failure paths, no data corruption, rollback documented.

## Client-server trust
Roblox explicitly warns that exploiters can trigger remotes and proximity prompts, alter local state and network ownership. The server must validate prices, distances, cooldowns, eligible items, ownership, trade outcomes, reward RNG, currency deltas and progression. Client is for interaction visuals and prediction, not final truth. Anti-exploit decisions should be threat-modelled per new feature.

**Purchases:** grants must handle repeated receipts safely, check ownership where appropriate, and preserve progress across disconnect/rejoin. Use careful session locking and data migration; ProfileStore is an available community library, not a substitute for actual design and tests.

**Live updates:** don't migrate persistent data with an ad-hoc script and no rollback; keep versioned data schema, test copies, recovery route and a support log.

## Player experience is affected by performance
Roblox documents performance through client FPS, client/server memory and join time; low mobile performance makes control feel less responsive. Test weak devices, not only a fast desktop. Watch first-join time, 30-minute memory accumulation, 60-FPS smoothness when feasible, NPC/server simulation cost, streaming and replication budget. Avoid designing an environment so asset-heavy that users leave before core action.

## Cross-platform QA matrix
| System | Phone | PC | Controller | Multi-player | Rejoin |
|---|---|---|---|---|---|
| First action | Touch target, camera | Mouse/key | Focus/glyph | Multiple spawns | Skip replay appropriately |
| Core action | No text-size overflow | Response timing | Bind/selection | Authoritative sync | State consistency |
| Inventory | Reachable taps | Drag/click | Focus order | Replication | Ownership persists |
| Save/economy | Intermittent connection | Standard | Standard | No dupes | No losses |
| Purchases | Overlay safe | Receipts | UI focus | No double-grants | Idempotent |
| Event | Can see timer | Full VFX | Interact | Server consistency | Missed/replayed reward |

## Regression smoke test for every update
Start with fresh player; complete first action; complete one full loop; buy/test upgrade; exit/rejoin; check saved state; simulate double claim; test lack of currency; check UI and cutscene precedence; check phone/PC/controller; check social interactions with two clients; verify config rollback; confirm basic analytics events occurred; observe error/server metrics. Keep this in a reusable test document, not in someone's memory.

## Studio/source workflow and libraries
- **Roblox Studio:** scene authoring and multiplayer device testing.
- **Rojo:** maps filesystem source to Roblox experience, compatible with VS Code/Git; particularly useful for AI-assisted code review and versioning.
- **Wally:** third-party dependency/package manager; audit pinned versions and licenses.
- **ProfileStore:** third-party session-locked player profile persistence, not for global leaderboards.
- **Git:** commit small testable diffs, avoid two agents overwriting same scripts; use rollback tags before risky data schema changes.
- **Roblox analytics / Experiments / Configs:** operational instrumentation and controlled releases.

## AI-assisted development workflow
Give coding agents a precise brief: current experience architecture, expected files/instances, input behavior, server authority, supported devices, scope exclusions, test cases, rollout flag, definition of done. Require a *before-state inventory* before major restructures. Ask for a focused change log, exact instances modified, migration risk, test results and unresolved issues. Evaluate actual Studio result, not optimistic status updates.

## Production risk register, prioritize by blast radius
Save corruption, paid purchase bugs, broken onboarding, console lockout, impossible progress state, crashing/slow join, unfair exploits, economy inflation, duplicated rewards, confusing UI, content-moderation violations, assets with wrong rights, runtime network incidents. Assign risk owner and rollback plan for every critical category.

## Launch gate: ship only when...
A stranger can complete the intended first loop; returning users keep progress; all advertised features exist; principal purchases work correctly; no known high-frequency stuck-state; supported devices are usable; baseline analytics is validated; game maturity/compliance completed; community support path exists; emergency rollback is possible; the team can monitor initial sessions and fix critical issues.
