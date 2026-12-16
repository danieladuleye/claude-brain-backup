# Production Luau Coding Standards

## Principles
Prefer focused modules and descriptive names. Use `--!strict` when practical, annotate public APIs and non-obvious union types. Keep dependencies acyclic. Put all cleanup near the creation of listeners/tweens/tasks. Never silently swallow persistence or purchase failures. Avoid work in `RunService` every frame if an event will do.

## Review
- Are resource owners explicit?
- Are all connections and player-specific tables cleaned on leave/respawn?
- Does any client-supplied value grant a privilege?
- Are asynchronous callbacks generation-checked to avoid applying stale results?
- Is the interface to this module documented?

Status: engineering guidance; additional current Luau language/API verification queued in [[RESEARCH BACKLOG]].
