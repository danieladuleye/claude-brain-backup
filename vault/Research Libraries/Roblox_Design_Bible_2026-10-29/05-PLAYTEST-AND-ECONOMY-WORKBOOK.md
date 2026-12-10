# Playtest and economy workbook

These worksheets turn the research into decisions. Numeric examples are hypothetical. No testers were recruited or observed as part of this desk-research edition.

## Concept card

Complete this before implementation:

| Field | Entry |
|---|---|
| Intended player and existing interest | |
| One-sentence promise | |
| First visible opportunity | |
| Repeated hand action | |
| First useful outcome | |
| What changes on attempt two | |
| What survives a session | |
| What becomes desirable later | |
| Why friends make this better | |
| What works in an empty server | |
| Three direct and two adjacent competitors | |
| Our difference in an experienced decision | |
| Main art dependency | |
| Main technical dependency | |
| Ongoing content requirement | |
| Optional purchase that fits the fantasy | |
| Riskiest hypothesis | |
| Smallest test and stopping condition | |

## Twelve-session variation test

List what becomes newly possible, and also what familiar enjoyable action remains. Repetition is allowed. A promise of meaningful variety requires more than renaming the resource.

| Session | Player's goal | Situation or decision that changes | Capability/reward pursued | What persists | New content required |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |
| 7 | | | | | |
| 8 | | | | | |
| 9 | | | | | |
| 10 | | | | | |
| 11 | | | | | |
| 12 | | | | | |

Count how many rows require a new custom model, animation set, level, or writing sequence. Then identify which rows reuse rules while changing decisions. The result is a production map, not proof of retention.

## Ten-attempt observation diary

Record attempts rather than asking only whether the tester liked the game.

| Attempt | Goal understood? | Action completed? | Delay/friction | Decision made | Result understood? | Reason for another attempt | Coaching required? |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |
| 6 | | | | | | | |
| 7 | | | | | | | |
| 8 | | | | | | | |
| 9 | | | | | | | |
| 10 | | | | | | | |

Invite the tester to play as if the developer were absent. Ask what they expected, what happened, and what they would try next. Avoid explaining an unnoticed objective until its absence has been recorded. Do not treat a participant politely agreeing with the developer as a behavioral result.

After a break, ask what they remember owning, creating, discovering, or improving. Let them choose their next action. A player saying “I would come back” is weaker evidence than actually returning and pursuing a goal, though both are useful.

## Four failure diagnoses

| Observation | Working hypothesis | Smallest useful next check |
|---|---|---|
| Never reaches the action | Loading, input, expectation, or navigation problem | Reproduce the exact exit on that device |
| Understands but stops | Weak action or unwanted fantasy | Change the defining interaction or test target audience |
| Enjoys early attempts then stops | Novelty exhausted or future value unclear | Introduce one meaningful change and observe response |
| Wants to continue but cannot | Technical, economy, or availability blocker | Repair the blocker and retest the same flow |

These are hypotheses, not automatic diagnoses from one metric. Retention does not tell you which row applies. [Roblox funnel events](https://create.roblox.com/docs/production/analytics/funnel-events)

## First-session event plan

Use server-confirmed outcomes where appropriate. Record loading and UI readiness through a validated reporting flow rather than assuming a server join means the player can act.

| Event | Question it answers |
|---|---|
| Joined | Did acquisition produce a session? |
| ControlsReady | Could the player begin? |
| OpportunityReached | Did navigation expose the defining action? |
| FirstAttempt | Did the player try it? |
| FirstOutcome | Did the attempt resolve? |
| FirstUsefulReward | Did progress reach the player's state? |
| FirstChoice | Did the player use a decision system? |
| SecondAttempt | Did the loop repeat? |
| ChangedStrategy | Did the player use the intended variation? |
| FirstUpgradeUsed | Did buying an upgrade change actual play? |
| ReturnAction | What did a returning player do after claims? |

Choose stable event names and planned fields. Log the build/config version, progression stage, device category, and cohort/source where supported. Keep event volume proportional to the question. Logging every frame adds cost without explaining behavior. [Event types](https://create.roblox.com/docs/production/analytics/event-types), [custom events](https://create.roblox.com/docs/production/analytics/custom-events)

## Economy worksheet

| Source or sink | Unit | Rate/cost | Limit | Intended player action | Edge case |
|---|---|---|---|---|---|
| Main action reward | | | | | |
| Milestone grant | | | | | |
| Offline grant | | | | | |
| First upgrade | | | | | |
| Optional route/equipment | | | | | |
| Repeatable sink | | | | | |
| Late goal | | | | | |

Model at least four paths: a slow or confused player, a typical player, an optimizer, and an unlucky player. Include travel, menus, failed attempts, and competing purchases. The first useful upgrade should survive a reasonable suboptimal decision.

Hypothetical example: a loop awards 30 cash, takes 20 seconds of action and 10 seconds of travel, and succeeds 80% of the time. Its expected gross rate is 48 cash/minute if failure yields zero. An upgrade costing 240 is about five minutes at that expected rate, before other overhead. The expectation does not describe each individual path. If failure also loses accumulated cash, model the full state rather than multiplying a success rate.

Observe balance growth and purchase distribution in real tests. A player holding cash may be saving for something desirable or may have nothing worth buying. Ask which is happening before adding a sink. [Economy event guidance](https://create.roblox.com/docs/production/analytics/economy-events)

## RNG worksheet

For each table, record probability, useful duplicate value, attempt time, expected attempts, drought percentiles, targetability, and pity behavior. Verify probabilities sum to one in the actual roll implementation. Distinguish displayed rarity, conditional rarity, and event-specific odds.

At a constant independent 1% success probability:

| Attempts | Chance of at least one success, rounded |
|---|---|
| 10 | 9.6% |
| 50 | 39.5% |
| 69 | 50.0% |
| 100 | 63.4% |
| 299 | 95.0% |

An expected 100 attempts does not mean the reward arrives by attempt 100. For a paid system, current policy checks and per-player restrictions are additional requirements. These calculations describe the free reward experience too.

## Interaction matrix

List every item/ability against every supported hazard or condition. Mark: no interaction, clear benefit, useful tradeoff, dominant exploit, confusing result, or unsupported case. Begin with six or eight meaningful components; do not promise 100 before estimating the test surface.

A hypothetical 8-item system has 28 unordered distinct pairs. Three-item combinations add 56 sets, before considering order, levels, timing, or multiple targets. Combinations generate both gameplay and QA work.

## A test card for one change

| Field | Entry |
|---|---|
| Observed problem and evidence | |
| Proposed cause | |
| Alternative explanation | |
| Exact change | |
| Eligible audience | |
| Primary outcome | |
| Guardrails | |
| Assignment method or observation plan | |
| Duration/sample rationale | |
| What would count as inconclusive | |
| Keep/revise/revert condition | |

For a small prototype, use recordings and exact counts. For an appropriately sized live test, use randomized assignment and the current experiment workflow. Do not stop a test because one lucky hour looks favorable. [Roblox Experiments](https://create.roblox.com/docs/production/experiments)

## Early prototype decisions

For an initial batch of roughly ten target players, a practical qualitative warning is repeated failure across several people, not a magic percentage. Write the criterion beforehand: for example, if most participants who understand the action decline a second attempt and cannot identify a desired alternative, revise the action/variation. If most fail to reach the action, repair the opening before judging replayability.

These sample sizes diagnose obvious usability and interest problems. They do not establish D1, payer conversion, or a commercial success probability. Preserve the distinction when reporting results.

## Empty-server and returning-player test

Start alone with a new profile. Confirm movement, first action, useful reward, next goal, failure recovery, and a complete loop. Then test with existing progress. Disconnect at a transaction boundary, rejoin, and verify that saved progress and grants are correct. After a realistic absence, observe whether the return flow leads into play.

Only after that, add another player and examine whether the social feature improves the same activity. Test decline/ignore behavior as well as enthusiastic participation. A social mechanic that works only when everyone cooperates may behave very differently in public.

## Weekly decision review

Review the earliest weak stage in the chain: expectation, acquisition, loading, action, repetition, return, commerce, technical reliability. Record one main decision for the week and the evidence behind it. Avoid a long backlog of unrelated systems masquerading as iteration. [Analytics overview](https://create.roblox.com/docs/production/analytics/analytics-dashboard)
