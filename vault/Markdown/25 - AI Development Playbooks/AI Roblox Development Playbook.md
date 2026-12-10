# AI Roblox Development Playbook

For Daniel-specific agent autonomy, scope, quality bars, cross-domain work, and evidence expectations, start with [[Autonomous Roblox Builder System]]. Use this short lifecycle alongside it; do not load the entire vault by default.

## Before modification
1. Inspect Explorer/project tree and identify the actual live implementation.
2. Locate the state owner, entry points, remotes and dependencies.
3. Read relevant context pack/notes and current official docs for unfamiliar APIs.
4. Identify the smallest safe change, potential impact on saves, UI and clients.

## During modification
5. Implement in one coherent subsystem; don't clone managers or silently replace user-created assets.
6. Use existing styles, component primitives, folders, names and conventions.
7. Add validation on every privilege-bearing client-to-server path.
8. Preserve interface contracts or document migrations.

## After modification
9. Run syntax/lint checks when available, Studio playtests and scenario-specific regression cases.
10. Report what changed, what was tested, what remains unverified and the next smallest task.

## Production attitude
A compile/launch is not a gameplay test. Screenshots alone don't confirm event logic. Never report fixes as verified without an actual relevant test.

## Expanded operating references

For live place work, follow [[Roblox Studio Agent Safety and MCP Workflow]]. For source-control and sync decisions, follow [[Roblox Project Source of Truth and Toolchain]]. Use [[Roblox Feature Delivery Workflow]] to move from player outcome to staged release, then select verification from [[Roblox Engineering Test Pyramid]].

When researching a current API, use [[Roblox API and Documentation Freshness Workflow]]. Before importing a public skill, package, model, or plugin, use [[Free Roblox AI Skills Field Review]] and [[Roblox Source and Asset Trust Review]]. Reusable briefs live in [[Reusable Roblox Task Briefs]].


For fast orientation, use [[AI Workflow Context]], [[Asset Production Context]], or [[Release and LiveOps Context]] as appropriate. They route to the focused notes without loading the whole vault.

