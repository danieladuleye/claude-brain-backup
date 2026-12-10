---
tags: [roblox, architecture, production, workflow]
aliases: [Roblox Development Lifecycle, Feature Workflow]
---

# Roblox Feature Delivery Workflow

A feature is done when its contracts, failure behavior, player experience, and verification are understood. A file edit by itself is an incomplete delivery.

## 1. Define the player outcome

Write one sentence describing what a player sees or can do. Note which player segment, device, game state, and server size matter. For concept-level decisions, use the [[First Session Design Checklist]] and success-formula skill rather than inventing demand from a mechanic idea.

## 2. Inspect the actual place

Resolve the connected Studio place and project source of truth. Read the hierarchy, existing modules, remotes, state owner, config, shared templates, and all consumers before changing a reusable object. Check output and existing behavior. For external source workflows, read [[Roblox Project Source of Truth and Toolchain]].

## 3. Write the contract before the code

Answer these questions:
- What state exists and who owns it?
- What can the client request, and what must the server validate?
- What is the interface between the new system and existing consumers?
- What happens on failure, retry, duplicate request, disconnect, death, or shutdown?
- Which content and asset permissions does it depend on?
- What is deliberately out of scope?
- Which exact scenario proves the behavior?

Use [[Reusable Roblox Task Briefs]] when the change crosses several systems.

## 4. Build a testable vertical slice

Implement the smallest piece that delivers one complete player-visible loop. Keep calculations and state transitions in testable modules when practical. Use existing project conventions. Do not replace a shared runtime contract with a visually similar object unless all consumers are inspected and migrated.

## 5. Verify in layers

Use static/type checks where the source workflow supports them, then inspect the Studio object graph, run the actual behavior, and test the relevant client/server and device cases. Capture evidence for visuals and compare with the starting behavior. See [[Roblox Engineering Test Pyramid]] and [[Release Test Matrix]].

## 6. Stage and release

Before publishing or changing a live catalog, check permissions, moderation, save compatibility, product IDs, receipt idempotency, rollback, and release notes. Use a private or test place where the feature touches purchasing, persistence, or external services. Only claim a live result after a live check was actually done.

## 7. Observe and write back

After a released feature, watch the relevant errors, save failures, funnel/retention data, and user feedback. Treat analytics as a way to answer a defined question, not as proof of causal improvement. Update the durable vault when a reusable rule was proven; keep transient project detail in that project's own docs.

## Completion report

A useful report contains:
- What changed and exact source or instance location.
- Why this design matches the stated player outcome.
- What was inspected before editing.
- Which verification layers and scenarios ran.
- What remains untested or depends on production access.
- Recovery or migration information if data/schema/contracts changed.

## Related notes

[[Autonomous Roblox Builder System]], [[AI Roblox Development Playbook]], [[Roblox Studio Agent Safety and MCP Workflow]], [[Roblox Engineering Test Pyramid]], [[Roblox Development Golden Rules]], [[Release Test Matrix]]
