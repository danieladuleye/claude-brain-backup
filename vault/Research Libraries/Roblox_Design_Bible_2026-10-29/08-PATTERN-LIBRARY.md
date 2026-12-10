# Practical design patterns to prototype

These are design hypotheses synthesized for a small Roblox project. They explain a mechanism, a useful context, a failure mode, and a cheap experiment. None is a guaranteed success rule. Combine a few that serve the intended fantasy; do not turn the list into a mandatory feature backlog.

## 1. Show value before asking for effort

Let a player see a desirable object, capability, or result before assigning a task. The task then has a reason. In an acquisition game, a visible target can motivate movement. In a creator game, a reachable example can motivate experimentation. The failure is showing an impossible veteran achievement with no understandable next step. Test whether a novice notices the opportunity and initiates the relevant action without an instruction popup.

## 2. Make the first attempt representative

An early safe attempt should include the defining action and outcome. Giving cash without performing the action teaches rewards but not play. An overly simplified tutorial can also misrepresent the real game. Test whether the second attempt feels like a natural extension of the first, rather than a different product suddenly replacing it.

## 3. Put the next improvement next to the current bottleneck

An inventory upgrade is understandable when carrying capacity has become a visible choice. A new movement tool is understandable when the player has seen a route it changes. This can reduce explanation. It fails when the bottleneck is deliberately made irritating just to sell relief. Test an earned improvement first and ask what the player expects it to do.

## 4. Let progress reverse a relationship

A previously threatening obstacle can become manageable; an object too large to interact with can become reachable; a route that once required caution can become routine. This creates an experienced sense of growth. It fails if an invisible level gate is the only difference. Reuse one room before and after a capability unlock and observe whether players describe a changed possibility.

## 5. Give two sensible options

A choice becomes interesting when its value depends on goals or circumstances. One route can preserve safety while another offers a different reward. An option can support expression rather than efficiency. It fails when one answer is transparently superior in every situation. Watch repeated choices and ask whether unused options are confusing, unattractive, or simply intended for a different player.

## 6. Spend limited space on a relationship

Limited slots can create opportunity costs among otherwise positive effects. A portfolio link, loadout item, route tool, or modifier must then justify its place. This is useful when a catalogue should remain relevant. It fails when a tiny slot limit creates constant inventory administration. Prototype a few distinct roles and make swapping easy before increasing the catalogue.

## 7. Put reward information at a deliberate point

Revealing a target before risk supports planning. Revealing it after success supports uncertainty about the outcome. Partial information can support investigation. It fails when players cannot understand the stakes or believe the result is arbitrary. Compare two reveal timings while keeping rewards and hazards the same; observe choice and explanation, not only duration.

## 8. Separate earned value from this attempt's risk

A small unbanked haul can create stakes while preserved achievements support attachment. This is useful when failure should invite another attempt. It fails if a single loss erases the player's main reason to care. Test the first failure deliberately and observe whether the player can identify a recovery plan.

## 9. Make common outcomes fast and rare outcomes distinct

Vary celebration proportionately. This supports contrast and repeated use. It fails when a long reveal accompanies every low-value result or when rare effects hide the item itself. Compare repeat-action pace and comprehension with several presentation lengths. Include sound-muted and reduced-motion observations.

## 10. Show why the result changed

A small before-and-after comparison can teach a system. A result report might highlight one feature, route, or action that mattered. This is useful in management and strategy games. It fails when an explanation is fake or omits a dominant hidden rule. Test whether the player can predict the direction of the next change after reading the feedback.

## 11. Turn a familiar rule into a new problem

Teach a rule, let the player practice it, then combine it with a second known rule. This creates variation without replacing the entire action. It fails when the combination introduces an unexplained exception. Prototype four situations using the same components and record whether each requires a different response.

## 12. Use constraints to make expression legible

A theme, size limit, palette, or limited set of pieces can help players begin creating and let others understand the result. This supports bounded creative toys. It fails when the constraint prevents the fantasy or the editor is too awkward. Test whether the player makes something they recognize as theirs and wants to show it.

## 13. Keep a small visible history

A record of a successful creation, discovery, or personal best can preserve a session's meaning. It fails when a history screen becomes an unreadable archive or records only giant totals. Save a few memorable milestones and observe what a returning player chooses to reopen.

## 14. Change a tool's behavior before multiplying its catalogue

Three tools with different uses can create more decisions than thirty cosmetically different tools. That is useful for a limited art budget. It fails when each new tool requires a new subsystem, animation set, or confusing input. List the shared implementation and the exact new interaction before approving a tool.

## 15. Make a new area change an experienced rule

New terrain can alter visibility, routes, tool effectiveness, or hazard timing. It can also introduce desirable rewards. It fails when the change is only price and color while marketing promises a new experience. Make a small contrasting section of the same map and test whether the old strategy still works unchanged.

## 16. Use authored modules before general procedural generation

A handful of known-good arrangements makes it easier to test pacing and fairness. Randomly choosing among them can still vary a session. It fails when every arrangement is functionally identical. Record what decision each module changes and which combinations should be prohibited.

## 17. Let mastery produce a visible difference

Efficiency, precision, or smart planning should be observable. This can support personal goals without adding models. It fails when better results depend mainly on purchased multipliers but are presented as skill. Separate raw equipment power from a comparable performance metric.

## 18. Give a low-stakes experiment early

Cheap reversibility can encourage trying an alternative configuration. This fits product builders, loadouts, and puzzles. It fails when every decision is reversible so freely that no choice matters. Let the player try one meaningful change and observe whether they explore voluntarily.

## 19. Use a clear stopping point

A completed run, banked haul, finished creation, or achieved milestone provides closure. It can also make a future goal understandable. It fails when a game disguises incomplete rewards to prevent exit. Ask what the player expects to do in a later session after the natural endpoint.

## 20. Let offline work prepare a decision

A completed assignment can enable an action on return. This connects continuity with active play. It fails when the return consists only of collecting cash or when absence is punished. Test several absence lengths and record the first active decision after the report.

## 21. Make another player observable before requiring interaction

A nearby creation, record, route, or achievement can spark interest without demanding cooperation. It suits a game that must work alone. It fails when veterans dominate every comparison. Show an achievable adjacent goal and allow players to ignore the social surface.

## 22. Add cooperation around a real task

Two players can coordinate complementary roles, compare solutions, or share a short objective. This is stronger than an unexplained friend multiplier when interaction is the goal. It fails if one person becomes a passive accessory. Test both players' actions, waiting, and sense of contribution.

## 23. Make public competition optional when loss is costly

A protected home can preserve investment while a shared activity adds tension. It fails if entering public play unknowingly exposes hours of progress. Prototype the recoverable stake and communicate it before participation. Watch how a newcomer and a stronger player experience the same rule.

## 24. Use personal bests before global rankings

A previous result supplies a reachable benchmark and a reason to retry. It can be cheap to implement. It fails if improving requires mindless repetition or incomparable paid power. Record a fair measurement domain, and show what action could improve it.

## 25. Expose a possibility without exposing every menu

A preview can make the next unlock desirable while postponing its detailed interface. It fails if the preview creates confusion or implies immediate access. Test what the player thinks is available now versus later. Hide irrelevant navigation, not information necessary to make a current decision.

## 26. Give help in response to hesitation

A timed hint can preserve exploration while preventing dead ends. It fails when hints interrupt players who are already acting or when a timer is treated as a universal optimum. Observe hesitation first, then test a narrow hint at that point. Permit explicit help for players who want it.

## 27. Restore control promptly after an outcome

A short settling moment helps the player understand a result; then return them to a meaningful action. It fails when celebration repeatedly steals the camera or blocks input. Measure action-to-ready time and watch whether players attempt inputs during the block.

## 28. Preserve the intended fantasy through the first purchase

An earned first upgrade should intensify the attraction the player came for. It fails when the game switches from a promising activity to a long shop tutorial. Put the upgrade near the action, make its change readable, and observe whether the player immediately wants to use it.

## 29. Turn duplicates into a chosen target

Conversion toward a desired objective can preserve progress during bad luck. It fits collection systems with bounded supply. It fails if conversion economics make the original reward meaningless or require confusing administration. Model both lucky and unlucky paths before changing the table.

## 30. Bound the systems that generate variety

Set explicit limits on active objects, modifiers, save records, and concurrent effects. This makes a combinatorial design supportable. It fails when limits destroy the fantasy or are invisible. Choose the smallest limits that allow interesting play, then test stress and recovery paths.

## 31. Let a creator show the actual moment

Readable action, a brief surprising outcome, a visible player reaction, and an artifact can support clips. It fails when the advertised moment is absent from ordinary play. Capture the playable build with its actual assets and compare the expected first session to what viewers receive.

## 32. Make a small content addition change an old decision

A new constraint, interaction, or optional objective can revive existing components. This is efficient when the original rules are strong. It fails when the addition only creates another currency or a mandatory daily chore. Before producing the asset, write the old decision and the new decision side by side.

## 33. Keep feedback proportional to its informational value

Use an immediate input response, a clear state change, and an appropriate value confirmation. Add effects where they clarify or enrich the event. It fails when every action produces so much visual noise that meaningful outcomes disappear. Test a busy scene on a small display and low settings.

## 34. Compare the expected and actual audience

A surprising bounce can come from attracting people who expected a different game. This is useful when acquisition changes. It fails if the developer blames all players instead of observing the opening. Ask unfamiliar viewers what they predict, then watch their first action in the actual game.

## 35. Make later complexity optional until it earns attention

An advanced detail panel can serve optimizers while a simple headline serves casual players. This supports broad accessibility. It fails when essential tradeoffs are hidden in the advanced panel. Test a novice's comprehension and an experienced player's ability to make informed choices separately.

## 36. Use one counterexample for every favored rule

For any confident design rule, ask where it would fail. Social competition can harm a relaxing creator game. Detailed choices can overwhelm a player seeking a routine. A finite story need not have prestige. Counterexamples improve fit; they do not imply that no useful design knowledge exists.

## Using the patterns in a concept review

Select one pattern for immediate action, one for variation, one for investment, and at most one social addition. Name the observed problem each addresses and the smallest test. Check **EXPLODE**, **LAST**, and **EARN** explicitly. If the feature has no connection to the intended promise, leave it out of the first slice.
