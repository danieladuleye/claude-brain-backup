# Reusable design review: assistant ↔ developer/Codex handoff

Use this file when dividing roles between **game designer/researcher** and **programmer/artist** on any game. This is not the implementation backlog of a particular project.

## 1. What the designer provides

- A 1-sentence fantasy and a **player-controlled** first 20-second sequence.
- A complete core loop with inputs, world state, reward, consequences and next goal.
- The **experience goal** of each interaction (e.g., 'risky but fair', 'short anticipation and strong result').
- A list of meaningful decisions and where players can master the mechanic.
- Progression/economy rules with exact formulas and reset criteria where known.
- Failure, recovery, fairness and soft-lock behavior.
- Target device, sound-off and solo/co-play expectations.
- Metrics/events and test criteria by milestone.
- Source evidence for borrowed design principles, with claims distinguished from hypotheses.
- Explicit out-of-scope items to prevent feature creep.

## 2. What the developer implements and verifies

- Input, camera, animation and state transitions reliably in every supported mode.
- Server-authoritative rewards, persistence, currency changes, validation and purchases.
- Cross-device UX with smoke tests and accessibility safeguards.
- Instrumentation of important funnel, failure and economy events.
- Reusable systems rather than duplicated ad hoc templates.
- Performance/latency thresholds based on target devices.
- Versioned release, rollback and defect tracking.

## 3. Avoid untestable 'polish' requests

Bad: "Make the reveal more dopamine."  
Better: "Player chooses to reveal, result is server-confirmed, anticipation lasts no more than [testable target], object remains fully visible, outcome label becomes readable after landing, input is available again, animation is skippable, and 3/5 novice users understand they received the item."

Bad: "Make the chase intense."  
Better: "In 10 trials, players recognize chase start visually without audio; loss has a clear visible reason; after a loss they can retry; the pursuer cannot remain in an invalid physics state; two viable routes create different choices."

Bad: "Make shop easier."  
Better: "New touch and controller testers can find, open, understand the cost, cancel and reopen the shop without help; currency and product outcome remain correct after a failed purchase."

## 4. Feature acceptance card

```text
System:
Why it should exist (fantasy + player choice):
Entry condition:
Core player input:
Server validation/state transitions:
Success feedback:
Failure feedback/retry:
Expected new behavior:
Dependencies / economic interactions:
Desktop test:
Mobile test:
Controller test:
Audio-off test:
Rejoin / save test:
Instrumentation:
Acceptance threshold (playtest observation, not just visual opinion):
Relevant sources:
Known assumptions:
Out of scope:
```

## 5. Prioritizing design work vs implementation work

**Designer's immediate job:** identify the single user-behavior uncertainty with the largest downside. For example, whether 70% of beginners can perform the advertised action, whether a core loop remains fun after 10 repeats, whether a progression upgrade actually changes choice.

**Developer's immediate job:** build the smallest system allowing that uncertainty to be tested without confounding bugs. Avoid assigning developers dozens of cosmetics before the experiment they are supposed to enable.

## 6. Reusability principle

Take research patterns, audit templates, economy math and instrumentation standards from game to game. **Do not blindly reuse a core loop, UI hierarchy, currency curve, loot table or monetization strategy** without revalidating the new audience and fantasy.
