---
tags: [playbook, game-feel, juice, polish, agent-prompt]
added: 2026-11-19
source: Community-shared prompt (ChatGPT's analysis of a Tap video, generalized). Daniel shared it 2026-11-19. Unverified source, but the principles match our Success Formula laws 22, 26 and 77 and the 2026-11-19 psychology note.
status: Reusable agent prompt. Run it on a game AFTER its core loop exists, never on a pitch.
---

# Game Feel Polish Prompt

**When to use it:** once a game has a playable loop. Point an agent at the place and paste the prompt. It polishes ONE loop completely and doesn't spray effects everywhere.

**How it fits our rules:**
- Playtests still need Daniel's go-ahead. Our rule overrides the prompt's "verify" step: use Edit-mode checks until he says play.
- It reuses existing owners (MenuButtonFXController, PurchaseGlow, NotificationController, the Empire sound bank). Don't create competing managers. The prompt says the same.
- Economy, odds and monetization stay unchanged during a polish pass.

**First target for Build a Treehouse:** the place-a-plank / finish-a-stage loop.
- Plank snap: a light thunk.
- Rising pitch while placing a run of planks: bounded, and it resets after a short gap.
- A stage-complete reveal with a tunable anticipation beat.
- The tree-grows-overnight reveal on login.

## The prompt (verbatim)

Improve this game's feel so that its core actions are responsive, understandable and satisfying, and players can recognize their contribution and progress. Adapt the principles below to the game's genre, pacing, audience, artistic direction and technical architecture.

Inspect the actual project first, then implement a focused improvement to one complete gameplay loop. Proceed through implementation and verification within the authorized scope. If project access is unavailable, produce a concrete implementation specification and clearly identify what remains unverified.
1. Understand the existing game
- Read project instructions, design notes, code conventions and relevant implementation before editing. Preserve existing work and make changes recoverable.
- Identify the core loop, frequent actions, meaningful milestones, failure states and exceptional moments. Distinguish intentional tension or ambiguity from missing feedback.
- Trace relevant actions from input through validation, state changes, presentation and analytics. Identify existing owners for audio, effects, camera, UI, rewards and persistence.
- Play or inspect the current loop. Record specific friction: unclear input response, silent success, weak impact, confusing progress, repetitive noise, excessive interruption or unreadable effects.
- Establish a comparable baseline. State which behavior you observed, which you inferred, and which you could not verify.
- Reuse and improve existing systems. Do not create competing feedback managers, camera controllers, notification stacks or reward pipelines.
2. Give actions clear, coherent feedback
For each selected action, define what the player should understand: input registered, action underway, success, failure, consequence and recovery.
- Acknowledge input promptly through appropriate local animation, motion, highlighting or sound.
- Synchronize success feedback with the authoritative outcome. If prediction is appropriate, distinguish provisional feedback and reconcile rejected actions.
- Combine suitable channels: animation, sound, object response, particles, UI, camera motion or haptics. Use only the channels that serve the action and fit the game's style.
- Match intensity to importance. Routine actions should stay light; milestones should feel distinct; exceptional events may receive stronger emphasis.
- Give failures readable reasons and useful next steps. Avoid repeating intrusive errors for a held input.
- Keep collision, damage, resource grants, scoring and other gameplay consequences separate from cosmetic effects.
Do not apply a uniform spectacle to every interaction. A quiet puzzle confirmation, heavy weapon impact and farming pickup need different treatment. Preserve aiming precision, readability and player control.
3. Make contribution and improvement visible
- Show meaningful consequences in the world, character, tools, collection, objectives or interface where appropriate.
- Make upgrades understandable through accurate before/after information and actual changes in capability or presentation.
- Highlight genuine mastery or progress only when a real mechanic supports it. Do not invent perfect-hit labels, fake damage increases or misleading progress.
- Where suitable, let the player's work remain visible after the immediate effect fades: a constructed structure, changed environment, solved puzzle, completed route or developed collection.
- Preserve the game's intended reset rules, competitive information boundaries and narrative tone. Not every action needs a permanent world change.
4. Make repeated actions satisfying without fatigue
- For suitable collections or action streaks, consider a short rising musical sequence, rhythmic variation or progressive visual response.
- Define the sequence, reset interval, maximum intensity and behavior for long chains. Keep progression bounded.
- Advance only on the relevant successful action. Failed actions and duplicate notifications must not advance a success chain.
- Treat batch rewards intentionally; do not create dozens of simultaneous sounds or messages for one grant.
- Limit overlapping audio and effects, aggregate repetitive notifications, and distinguish ordinary feedback from discoveries or milestones.
- Use appropriate variation without sacrificing semantic consistency. A familiar sound should continue to mean the same thing.
Use musical escalation selectively. Do not force it onto actions where it conflicts with tension, accessibility, realism or competitive clarity.
5. Build anticipation where it improves the experience
- Identify suitable moments such as opening a reward, completing construction, revealing a discovery or finishing a transformation.
- Shape a brief sequence of acknowledgment, anticipation, reveal and resolution. Specify tunable timing rather than inserting arbitrary waits.
- Use sound and motion to support the reveal, then return control cleanly. Ordinary repeated results should remain brief.
- Where compatible with the game, provide skip, reduced-motion or shortened-repeat presentation. Respect existing cinematic settings.
- Keep cosmetic completion separate from reward eligibility and delivery. Disconnects, interruptions, repeated requests and skipped animations must preserve the correct outcome.
- Do not reveal hidden competitive information through premature feedback. Do not pause a shared simulation for one player's celebration.
- Avoid fake near-misses, misleading rarity cues and delays whose only purpose is to inflate session length.
6. Protect reliability, comfort and performance
- Follow the project's authority model. In networked games, clients request actions and present results; trusted game logic decides consequential outcomes.
- Prevent duplicate rewards and duplicate presentation at their respective owners. Cosmetic deduplication is not a substitute for transactional reward safety.
- Handle cancellation, respawn, scene changes, missing objects, unloaded assets and failed audio gracefully. No effect may permanently capture input or camera control.
- Clean up temporary instances, audio voices, animations, callbacks, subscriptions and frame-update work.
- Respect existing volume, visual intensity, camera-shake, haptic and accessibility settings. Important information must remain available with sound or optional motion disabled.
- Use readable text, symbols or shapes alongside color where needed. Preserve the project's UI language and input support.
- Set and profile sensible concurrency, distance and quality limits. Reduce decorative effects before removing essential information.
- Verify on representative target devices and realistic multiplayer load where applicable. Label emulator-only checks and untested hardware.
- Use properly licensed assets with the required playback permissions. Treat reference games as inspiration for behavior and timing, not a source of assets to copy.
7. Preserve scope and measure the result
- Keep progression costs, reward probabilities, combat balance, saving rules and monetization unchanged unless the task explicitly includes them.
- Make early goals and progress understandable. Do not introduce artificial frustration or purchase pressure as part of a polish pass.
- Reuse existing analytics. Choose one primary outcome relevant to the problem, such as first-loop completion, fewer misunderstood failures or successful task execution.
- Include guardrails for performance, readability, interruption frequency and player comfort. Longer animation time alone is not improved engagement.
- Compare equivalent scenarios and record relevant differences in device, build, load and player experience. Distinguish observations from causal conclusions.
- If running a live experiment, define stable assignment, exposure, success criteria and rollback before rollout. Do not claim a guaranteed retention, revenue or discovery improvement.
8. Implementation order and completion criteria
1. Audit the current loop and establish the baseline.
2. Select the highest-impact presentation problem and implement one complete, coherent slice.
3. Verify ordinary success, failure, rapid repetition, batching and interruption. Add latency, simultaneous users, disconnect/rejoin and duplicate-delivery cases when relevant.
4. Check accessibility settings, supported controls, cleanup and performance.
5. Refine milestone and exceptional-event presentation after routine actions work reliably.
6. Keep presentation changes reversible without undoing or replaying gameplay outcomes.
Deliver the working changes with a concise handoff covering:
- The original player problem and resulting behavior.
- Actual files/systems changed and the authoritative trigger for each effect.
- Tunable parameters and how existing settings apply.
- Verification results, before/after evidence and performance measurements.
- Remaining limitations, unverified cases and rollback instructions.
Completion means the selected loop is clearer and more satisfying while remaining accurate, reliable and appropriate to this game. Report evidence for that result; do not equate a larger number of effects with better game feel.