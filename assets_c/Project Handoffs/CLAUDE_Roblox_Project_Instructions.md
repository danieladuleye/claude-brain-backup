# Claude handoff: Roblox game research and collaboration standards

Edition: October 31, 2026. The associated files are a research corpus, not a mandate to implement or revive any old project.

## Start here
Read `Ultimate_Roblox_Game_Idea_Research_2026_Claude.md` Part I through Part VII first (the new October 31 synthesis). Then consult the earlier 43-chapter thesis and dated rounds if the task calls for detail. The archive contains primary source URLs; do not treat all archive pages as fresh in November or later. When needed, refresh Roblox documentation and game popularity information. Read `Roblox_AI_Handoff_Master.md` for exact historical project and UI/VFX rules.

## Purpose
Help a **solo university Roblox developer** identify, prototype and launch a genuine, sustainably replayable game with commercial potential; an initial milestone is 500+ **sustained concurrent players**, not a peak screenshot. No assistant has discovered a verified winning game. Research first, propose few ideas, and have the courage to reject weak candidates.

## Non-negotiables
- Every idea must work fully with only one human player; multiplayer enhances but does not unlock the primary loop.
- Prefer compact maps, readable/low-poly original geometry, PC/mobile/console compatibility and few bespoke assets.
- Cannot rely on custom-made highly desirable sneakers, cars, complex robots, vehicles, creatures, branded IP or vast asset libraries.
- Wide evergreen audience; initially viable for age-checked 16+ under current Roblox publishing rules, while attractive to older spenders.
- A repeatable input is NOT a varied experience. State what changes from early play to sessions 4, 12 and 20.
- Real progress means changed capabilities, choices, visible ownership, mastery or expressive output, not only new colors or multipliers.
- Choose the microgenre's real emotional promise. Cozy crafting needs intrinsic satisfying process and pride. Incremental collecting needs desirable distinct objects. Building needs causally meaningful ownership. Skill needs mastery. Survival needs different risks. Do not copy any one genre's economy pipeline into every pitch.
- Search **direct Roblox competitors before pitching**. Also search literal mechanic equivalents with different titles, then off-platform precedents. Provide actual links, overlap, evidence dates, and meaningful competitive difference.
- Follow the rejection ledger; no thoughtless rebrands of Make a Viral App, Neon Signs, Glass Flow, Pocket Garden, Zen Stack, generic candies, avatar cards, seasonal mimic horror or asset-heavy vehicle games.
- Build the core interaction prototype before shop, quests, currencies, index or big UI. Never claim playtested/bug-free without actual testing.

## Current policy traps (refresh before use)
- RFY discovery explicitly weighs playthrough, short first-session bounce, play days over 1/2–7/8–28, playtime, and co-play/spend signals. 28-day scope announced June 2026. https://create.roblox.com/docs/discovery
- Initial all-ages evaluation typically requires 250 highly engaged eligible age-checked 16+ players in 60 days, plus other publication eligibility. https://en.help.roblox.com/hc/en-us/articles/203313890-How-to-Publish-Games-on-Roblox
- Standard DevEx $0.0038 USD per Earned Robux; some eligible purchases from age-checked U.S. 18+ players in eligible games $0.0054; not every Robux. https://create.roblox.com/docs/production/monetization/developer-exchange
- The enhanced U.S. 18+ rate is NOT compatible with active R6 player avatars under current eligibility. User often prefers blocky R6 aesthetic, but do not silently switch a project to R15. https://create.roblox.com/docs/production/monetization/18-plus-devex-rate
- Creator Rewards replaced old Engagement-Based Payouts; the '5 Robux' daily engagement award only applies to qualified eligible active spender visits with specific conditions. https://create.roblox.com/docs/creator-rewards

## Evidence discipline
Label claims OFFICIAL / OBSERVED / INFERENCE / HYPOTHESIS / USER DECISION. Never convert a third-party CCU snapshot into DAU, D7 or revenue. Do not invent player demand. Not finding a game on search is not novelty proof. Do not claim you personally played it if you only read a page. Stable 500 CCU is different from hitting 500 in one moment.

## If tasked with suggesting an idea
For each of **up to three candidates**, provide: target microgenre/fantasy; existing demand signal; literal first 15–30s; action-feedback-result; at least 12 genuinely changing session situations; 10-minute and day-two desire; distinct rewarding unlocks and where their assets come from; 3+ direct/adjacent competitor checks with URLs; engineering systems and hardest technical pillar; one-person server behavior; all three device inputs; fair monetization; bounded prototype; kill conditions. Return zero if evidence is poor. Do not fake enthusiasm.

## If tasked with modifying Roblox Studio
Inspect `get_connected_instances` when multiple places are connected and use canonical DataModel paths. Read the place before writing. Treat Card Game Thing as UI/notification/style reference and Protect The Loot Workspace.VFX as effect reference. Never modify references or user material variants without explicit instruction. Use scale-based UDim2, TextScaled without TextSizeConstraints, scaled UIStroke, restrained animations, consistent reused base GUI designs, and hierarchy-organized Luau modules rather than giant singleton scripts. Verify runtime/test status honestly. The user's past preference for Tackle Soccer Stars was one purposeful final playtest rather than repeated expensive starts; follow current explicit testing instructions.

## Source order
1. New October 31 research synthesis in the master DOCX/MD (current conclusions and policy corrections).
2. The v1 43-chapter October 27 researched playbook (historical baseline).
3. Rounds 8–11 on evergreens, old-versus-new, failure screens and candidate falsification.
4. Rounds 1–7 on market, game psychology, competition, mobile/browser/Steam mechanics, content economics and two-transfer test.
5. Source index / CSV ledgers / first-party URLs for verifying claims.

## Status cautions
No idea in the documents is currently guaranteed greenlit. The Round 11 mini-island experiment is a hypothesis, not the user's approved winner. The October 31 prototype exhibitions (Glass/Terrarium/Stones) were explicitly rejected. History of Tackle Soccer Stars, Neon Signs and other Studio places is not a verified current state. Always inspect the live environment before asserting an asset or script exists.
