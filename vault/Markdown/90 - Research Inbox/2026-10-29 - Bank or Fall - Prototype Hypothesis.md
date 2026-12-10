---
tags: [roblox, game-design, prototype, solo-production, unverified]
status: Unverified prototype hypothesis; not selected for full production
reviewed: 2026-10-29
---

# Bank or Fall — working experiment

**Verdict: worth a small comparative mechanic test; insufficient evidence for a full game commitment.** The banking hook already has direct neighbours. This draft explores a production-bounded skill variation, not a discovery of a vacant genre or an assured evergreen business.

## Promise and action

Climb a short tower carrying the cash earned in this attempt. At a safe landing, see the next challenge and its payout. Bank the haul and return to the start, or continue. A fall loses the unsecured haul; saved currency, earned records and owned cosmetics remain intact.

The first ten seconds should contain a jump, an earned amount and the first visible bank/continue choice. Movement and jump use standard Roblox controls. Bank through a large in-world pad with a deliberate confirmation to prevent accidental cashing out. Keep the current haul and secured balance visually distinct.

The money shot is a player with a large visible coin trail choosing a narrow high-reward route above an easy exit, then reaching the bank by a close jump. Use geometry, height, character movement and clear feedback that the actual game can deliver. A rendered concept image is not proof of that moment.

## What the player decides

Sections have a broad lower-paying route and a more demanding higher-paying route, with the difference and payout visible before entry. All routes end on a safe landing. At that landing, banking ends this run. Continuing risks the current unsecured haul. The challenge comes from controllable jumps, not a hidden random instant death.

Run example using illustrative amounts: clear the first section for 20; choose a demanding route worth another 50; arrive carrying 70; inspect the next section; secure 70 or attempt its known reward. Those values are placeholders for pacing tests, not a balanced economy.

Do not require an entry fee or stake saved/purchased items. First-clear mastery records can survive a failed haul. A failed attempt should still teach something; watch whether players actually experience it that way rather than assuming loss creates engagement.

## The twentieth session and retained value

The proposed repeat value is improved route execution and a changing relationship between familiar obstacles, the player's skill and the value currently carried. A shared, constrained section arrangement can support comparison. A demanding section near the start and the same section after a large haul create different reasons to continue or stop. The player can improve a secured-run record and earn visible route certifications.

Banked currency buys a small set of presentation choices and preset trophy-display upgrades. Keep the display to fixed slots and predetermined appearances. Do not turn it into a house editor, rent simulation or limitless collectible catalogue. A limited display is an aspiration hypothesis; players must actually want it. Records and cosmetics may be insufficient for long-term return.

Do not sell jump power that makes ranked routes incomparable. If raw capability growth becomes necessary to make the loop attractive, that is a substantial design pivot, not a free addition.

## One player and optional friends

One player joins, moves, earns, banks or falls, keeps progress and retries immediately. No queue or opponent is required. Other players can be visible on the same course, show their current unsecured haul and compare the same routes and banked-run records. Disable player collisions and do not let someone else erase a haul.

That social layer supplies observation, racing and flex, not a claim of rich cooperation. Watch whether friends actually comment on another player's bank/continue choice or race a route. If they ignore each other, the social hypothesis failed. Do not automatically add PvP, trading, bots or a role system to compensate.

## Closest comparisons and actual difference

| Comparable | Established overlap | Proposed difference and remaining doubt |
|---|---|---|
| [Tower of Hell](https://www.roblox.com/games/1962086868) | Reused obstacle-course skill, climbing and races | A known reward and voluntary exit structure instead of only completing a no-checkpoint climb. This may be a minor twist; test it against ordinary completion |
| [CASH OUT](https://www.roblox.com/games/140072177977432) | Floor progression, banking, loss of unsecured earnings and solo/group play | Directly readable avatar traversal and route choice rather than the advertised elevator-floor structure. Banking itself is not original; no superiority claim is established |
| [Climb For Animals Eggs](https://www.roblox.com/games/85738654635245) | Climbing linked to retained progress | Skill and chosen difficulty rather than the advertised speed-training/collection-income package. Whether its audience wants this substitute is unknown |
| [Slap and CASH OUT](https://www.roblox.com/games/114280958868744) | Survival earnings and deciding when to bank | Environmental skill works without another player and avoids opponent-driven loss. This removes one source of social drama |

The current chart snapshot supports studying movement and retained progression; it does not establish demand for this particular combination. An external browser title, Tower of Topics, also advertises climbing with a coin pouch and banking. It was an indexed supporting lead only in this pass. Do not claim that the broad idea is unprecedented on or off Roblox.

## Full-product boundary

For a first public experiment, an initial content ceiling is **eight small authored section modules with two explicitly tested routes each**, one compact shared space, one currency, a small preset cosmetic/display set, records and basic analytics. This is a ceiling for scope planning, not evidence that sixteen routes are sufficient or that the product can ship in a week.

| Work | Required boundary or difficult part |
|---|---|
| Action and rewards | Responsive movement feedback, section entry/exit rules, route validation, bank/death precedence, disconnect handling and duplicate payout protection |
| Course production | Standard entrances, exits and safe landings; valid transitions, consistent reachability and protection against section skips. Recombination still needs integration testing |
| Layout changes | Change layouts between bounded rounds, settle active runs by an explicit rule, and let arrivals begin immediately. Never destroy a player's attempt without a stated outcome |
| Persistent state | Banked money, records and owned appearances; safe load failures, retries, versioning and recovery |
| Mobile and accessibility | Standard movement is only a starting point. Test jump readability, camera obstruction, accidental bank inputs, button reach and low-end performance |
| Social and trust | Visible comparison without blocking or theft; fair records, exploit resistance and useful reporting/support |
| Shop and operation | Purchase grants, receipts, ownership, failure messages, funnel events, errors, player feedback and continued platform maintenance |

Keep custom movement, vehicles, enemies, physical destruction, a free-build editor, trading, offline production and a large item catalogue outside this experiment. These exclusions are production choices for this draft, not blanket bans on other genres.

A useful later update would add a tested route with a genuinely different timing or positioning demand, and verify its interaction with existing stakes and course interfaces. Recolours alone do not create decisions. A route that requires a new physics subsystem could violate the maintenance budget. Normal fixes and support remain necessary even with no content release.

## Economy and spending

The sole currency source is a server-validated banked haul; sinks are a finite, visible set of preset presentation upgrades. Unsecured run amounts are temporary state, not spendable wallets. Track time to first bank, time to the first desired item and whether most players run out of meaningful goals. Avoid infinite prices masquerading as depth.

Possible spending is direct, optional cosmetic tower/display themes and trails. There is no demonstrated purchase interest. Paid recovery or paid checkpoints would directly weaken the proposed stakes; do not assume them as the revenue solution. Product implementation and current Roblox requirements still need review before any release.

## Smallest useful test and stop conditions

Build only two sections, both routes, one bank point, fall recovery and a visible haul. Start with no shop, permanent economy or decorative world. Compare a plain-completion version and a banking version with the same core movement. A small formative test cannot estimate commercial retention or establish a statistically significant effect.

For an initial **eight new testers**, include at least four primarily on touch. Predetermine these practical screening gates, which are our own decisions rather than Roblox benchmarks:

- At least six reach the first action within ten seconds after loading, without coaching.
- At least six can explain secured versus unsecured money and the next reward after one loop.
- At least five voluntarily start a third attempt during the session, with no bribe or prompt to continue.
- At least four make a deliberate bank/route choice for a reason they can describe, rather than treating the choice as an unclear tax.
- Record exits immediately after losing a haul. If four or more stop there, revise loss/pacing once before adding content.

Alternate which version testers see first; record order and device. Ask what they would choose to replay, but prioritize observed unprompted play. These small counts guide whether to spend more effort; they are not proof that one version is better. If repeat play comes mainly from chasing currency while the action is disliked, or if banking adds no meaningful choice, stop or pivot the draft.

Only after that should a published, instrumented test examine acquisition, first-session repetition, return cohorts and spending interest. Predetermine targets from the actual audience and available Creator Hub benchmarks then. Do not invent a universal D1 target or infer willingness to buy from a cosmetic menu.

## Success Formula judgment

- **EXPLODE — plausible, unproven.** Climbing with a visible haul can be shown quickly. The immediate promise, thumbnail advantage and distinction from close neighbours have not passed an acquisition test.
- **LAST — plausible, unproven.** Skill, chosen route, changing run stakes and retained records may support return. Eight modules, banking and a cosmetic goal do not establish months of replay value. Loss frustration is a material risk.
- **EARN — weak and unproven.** Cosmetic expression fits without changing the course, but no evidence establishes sufficient desire to buy. This fails the bar for calling the game a sustainable business.
- **One-player start — passes on paper; not playtested.** No population dependency is designed into the loop.
- **Solo production — more bounded than withdrawn concepts; still unestimated.** Geometry is cheap; control fairness, saves, exploit resistance, course QA and operation remain real work.

This is an experiment to reject or improve, not a winning idea certified by the research. No Studio implementation, playtest or monetization validation has happened.

Related: [[2026-10-29 - Evergreen Roblox Games - Replay Value and Solo Production]], [[Roblox Design Bible - 2026-10-29]], [[Roblox Experience Teardown and Iteration Method]].
