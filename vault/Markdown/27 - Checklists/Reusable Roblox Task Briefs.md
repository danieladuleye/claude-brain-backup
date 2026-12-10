---
tags: [roblox, templates, ai, workflow, checklists]
aliases: [Roblox Task Templates, AI Build Briefs]
---

# Reusable Roblox Task Briefs

Use only the parts that matter to the request. These are working prompts and note templates; they do not grant authority to publish, spend, upload, or modify unrelated systems.

## Feature build brief

### Goal
What should the player be able to do or understand after this change?

### Target
- Place/session/project:
- Current source of truth: Studio, Script Sync, or Rojo:
- Relevant scene, scripts, shared template, and consumers:

### Existing contract
- What should stay working?
- Who owns authoritative state?
- Which UI, assets, remotes, stores, and modules are involved?

### Scope
- Requested behavior:
- Out of scope:
- Visual style/platform constraints:
- Assets and permissions:

### Implementation plan
- Smallest safe vertical slice:
- Interfaces and data changes:
- Failure cases:
- Recovery point:

### Evidence
- Static checks:
- Studio edit-mode check:
- Playtest steps:
- Multiplayer/device cases:
- Expected output and screenshot:
- Explicitly unverified cases:

## Bug investigation brief

### Symptom
- Expected:
- Actual:
- How often:
- First known occurrence:
- Reproduction steps:

### Evidence to inspect
- Exact place and Studio session:
- Server/client role:
- Relevant source and runtime objects:
- Output, warnings, and timestamps:
- Input/data payload:
- Recent changes or configuration:

### Hypotheses
For each hypothesis, list evidence for/against and the cheapest check that can distinguish it.

### Fix and verification
- Root cause:
- Minimal change:
- Regression risk:
- Reproduction before fix:
- Same steps after fix:
- Related scenario:
- What still needs testing:

## External skill/library/plugin review

- Repository or asset URL:
- Exact version/commit and review date:
- License and attribution requirement:
- Runtime and tool permissions:
- Install/update/uninstall scripts reviewed:
- Network, dynamic loading, filesystem, upload, or publish behavior:
- API freshness:
- Tests/evaluations:
- Overlap with our existing stack:
- Isolated trial and observable result:
- Decision: use / trial / reference only / reject:
- Revisit trigger:

For the candidate scorecard, see [[Free Roblox AI Skills Field Review]]. For asset/plugin inspection, see [[Roblox Source and Asset Trust Review]].

## Research note front matter

Each reusable technical note should state its research date and status. For high-impact engine details, add:
- Official source checked:
- Engine/API version:
- Local Studio reproduction:
- Confidence:
- Conditions and unresolved questions:

Use Research Inbox only for focused questions with a source or reproduction lead. Preserve durable answers in the relevant subject note after verification.

## Release handoff

- Changed system and file/object paths:
- Source-control or Studio recovery point:
- Verified scenarios and roles:
- Client/server or device coverage:
- Output/errors/warnings:
- Data/receipt/purchase safety:
- Publish/live status:
- Remaining risks and next action:

## Related notes

[[AI Roblox Development Playbook]], [[Roblox Studio Agent Safety and MCP Workflow]], [[Roblox Engineering Test Pyramid]], [[Release Test Matrix]]
