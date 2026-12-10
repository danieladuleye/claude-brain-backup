# The science and practice of enjoyable gameplay: player needs, variation and playtests
**Evidence:** [MDA](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/), [PENS](https://selfdeterminationtheory.org/player-experience-of-needs-satisfaction-pens/), [PENS/GEQ scale validation](https://doi.org/10.1016/j.ijhcs.2018.05.003), [Roblox prototyping](https://create.roblox.com/docs/production/game-design/prototyping), [Roblox core loops](https://create.roblox.com/docs/production/game-design/core-loops), [Sakurai game design channel](https://www.youtube.com/@sora_sakurai_en).

## One emotion, one action, one challenge
Define the primary emotion: triumph, suspense, absurdity, serenity, curiosity, pride, teamwork, creativity. For that experience list the observable player action, the changing world state, the tension point, and the feedback that confirms an outcome. MDA's insight is that code doesn't directly deliver emotion; it permits dynamics players experience as emotional outcomes. Example: a tight chase is not 'NPC follow()'; it requires fair pursuit, readability, meaningful escape paths and a clear near-miss.

## Player need test, not a fake 'dopamine' formula
**Competence:** controls responsive; objectives legible; failure causal; skill can improve. **Autonomy:** meaningful strategy/goals; multiple plausible routes or expressive decisions where genre calls for them. **Relatedness:** shared achievement and recognizable identity. Need satisfaction research is evidence of motivation and enjoyment, not proof that one exact reward schedule guarantees 'dopamine' or virality. Designers should not frame coercive engagement as a scientific necessity.

## Variable rewards vs meaningful uncertainty
Random rarity can create anticipation, but is only one form of variety. Alternatives: skill result, route outcome, social choice, opponent behavior, crafting combinatorics, creation showcase, procedurally rearranged obstacles, challenges to personal best. A game that is nothing but an expensive random reveal may sustain some collectors and bore players seeking agency. **Ask: if you remove the rare reward, can the player still enjoy the action?** This is a useful hypothesis test, not a law: incremental and pure-gacha audiences sometimes enjoy accumulation primarily.

## First-session affordances
The first affordance should read with little text: glowing interactable, obvious motion, a nearby safe first action, feedback after correct attempt. Stage additional teaching at points of need. A huge tutorial obscures the fantasy and hurts early play. Use progressively disclosed complexity for RPGs and creators, where 30-second comprehension of *all systems* is unrealistic.

## The 10-loop diary
With tester consent, record loops 1–10 and mark: time to beginning, action duration, involuntary waiting, meaningful choice, difficulty, clarity of consequence, visible reward/progression, emotional reaction, next voluntary attempt. Classify one of four failure causes: *never understood*, *understood but boring*, *had fun but exhausted novelty*, or *fun but blocked by bugs/performance*. These require different fixes.

## Playtest facilitation: do less talking
Tell players: 'Play as if I am not here. Please say what you expected and what surprised you. There are no right answers.' Avoid explaining objectives mid-test. Ask neutral questions: 'What do you think you can do here?', 'What happened?', 'Why did you choose that?', 'What would you try next?', 'Would you return tomorrow, and for what?' Don't ask 'Wasn't that cool?' or 'Should I add 100 new eggs?'. Observe actual behavior and record exact moments of uncertainty.

## Test across 3 cohorts
**Total novice:** doesn't know genre/UI conventions. **Genre player:** knows the loop but not the game. **Returning player:** has unlocked content and knows how to win. These players can disagree correctly. A veteran may crave speed while a beginner wants clarity; solve by paced disclosure or optional skip, not by treating one cohort as definitive.

## Playtest-to-decision worksheet
For every observed problem capture: user segment, reproducible timestamp, expected action, observed action, probable design cause, alternative hypotheses, smallest intervention, owner, test method, confidence. Prioritize **frequency × severity × confidence × expected cost**. A spectacular edge-case video bug may be less urgent than a silent common confusion affecting half of first-session testers.

## When simplicity wins
A cozy idle game may deliberately avoid high cognitive load; a pet collector may derive joy from anticipation and display; a roleplay sandbox may depend mostly on player-authored stories. Adding complex tactical choices because a designer read 'gameplay needs decisions' can hurt target audience. Evaluate an idea relative to its chosen emotional promise.

## Why polish still matters
Animations, camera, sound, UI, latency and physics are often *part of the action-to-feedback loop*. A tackle that should feel powerful but triggers 0.5 seconds late is design broken by execution. Distinguish decorative polish (shiny menus) from experiential polish (controls, readable threat, timely payoff). The latter is not optional even in a greybox.
