# AI Roblox Development Playbook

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
