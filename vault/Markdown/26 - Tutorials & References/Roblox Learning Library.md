# Roblox Learning Library

Reviewed 2026-10-11. Use this as a launchpad for learning a task, then capture the useful rule in the relevant focused vault note. Creator Hub documentation is the primary source for platform behavior; community tutorials are demonstrations that need version and place checks.

## Official learning paths

| Goal | Start here | Useful next step |
|---|---|---|
| Learn Studio and make a first game | [Get started creating](https://create.roblox.com/docs/get-started/creating) | [Tutorial catalog](https://create.roblox.com/docs/tutorials) |
| Learn UI design | [UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) | [Adaptive design](https://create.roblox.com/docs/production/publishing/adaptive-design), [accessibility](https://create.roblox.com/docs/production/publishing/accessibility), and the vault's [[Responsive Roblox UI|07 - UI UX/Responsive Roblox UI]] |
| Build cross-device interfaces | [Size modifiers and constraints](https://create.roblox.com/docs/ui/size-modifiers) | [Test on hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware) |
| Learn game scripting | [Use-case tutorials](https://create.roblox.com/docs/tutorials/use-case-tutorials/use-case-tutorial-overview) | [Luau documentation](https://luau.org/) and the vault's [[Production Luau Coding Standards|02 - Luau & Programming/Production Luau Coding Standards]] |
| Make and import Blender content | [Blender for Roblox](https://create.roblox.com/docs/art/blender) | [[Blender to Roblox Export Checklist|09 - Blender/Blender to Roblox Export Checklist]] |
| Diagnose performance | [Design for performance](https://create.roblox.com/docs/performance-optimization/design) | [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler) and [[Performance Investigation Workflow|17 - Performance/Performance Investigation Workflow]] |
| Secure server behavior | [Client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) | [[Roblox Remote Security|05 - Security/Roblox Remote Security]] |
| Persist player data | [Data store best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices) | [[Production Data Persistence Checklist|06 - Data & Persistence/Production Data Persistence Checklist]] |

Roblox's tutorial catalog includes short use-case lessons and longer curriculum paths in scripting, UI, environmental art, animation, physics, input, and camera work. Prefer the task-specific lesson over watching a full beginner series when the question is narrow.

## Roblox documentation for coding agents

Creator Hub publishes [`llms.txt`](https://create.roblox.com/docs/llms.txt), an agent-oriented index last updated 2026-10-08. It points to a semantic API search, documentation section indexes, Markdown forms of individual pages, and separate Engine API and Open Cloud indexes. Use it to find the exact current page; fetch only the pages needed for the task. Do not guess documentation URLs or pull the very large `llms-full.txt` into a working context. Keep Engine APIs used inside a Roblox experience distinct from Open Cloud HTTP APIs called externally.

## Free creator and developer communities

- [Roblox Creator Hub](https://create.roblox.com/docs) — official docs, tutorials, API reference, and platform workflows.
- [Roblox Creator Hub Resources forum](https://devforum.roblox.com/c/resources/71) — community tutorials and shared resources. Check the author's update date, replies, place file, source, and license.
- [Roblox Open Source](https://github.com/topics/roblox) — discovery only. Search within focused project topics and audit each repository independently.
- [Luau](https://luau.org/) — language reference and open-source language project.
- [Blender manual](https://docs.blender.org/manual/en/latest/) — authoritative Blender reference; pair it with the current Roblox import documentation.

## Video and channel rule

- [Roblox on YouTube](https://www.youtube.com/roblox) is the official channel Roblox Support points to for Roblox-team tutorials, event trailers, and original videos. Creator Hub embeds its own lesson videos in the official tutorial and curriculum pages.
- For Roblox engineering tasks, start with the matching Creator Hub doc and embedded lesson. Use third-party YouTube videos to see a workflow demonstrated, then verify engine/API behavior in current docs.
- Search for a specific task rather than trusting a permanently “best channel” list. Roblox UI, policy, import, and API workflows change; a popular video can still teach a stale pattern. Prefer creators who show complete Studio files, explain tradeoffs, and have recent updates.

For any tutorial, capture:

- upload or update date and Studio version if shown;
- the exact feature or API demonstrated;
- whether it is a prototype, a reusable library, or a production case study;
- code or place-file availability and its license;
- what was reproduced in our Studio place before treating it as verified.

## Research and source labels

Use these labels in notes:

- **Primary source** — current official Roblox, Luau, or Blender documentation.
- **Maintainer source** — upstream repository docs or release notes for that specific project.
- **Community observation** — forum, blog, or video claim that may be useful but is not platform authority.
- **Studio verified** — reproduced in the relevant Studio place, with the place context and date recorded.
- **Unverified** — useful lead awaiting source review or reproduction.

See [[Verified Source Index|26 - Tutorials & References/Verified Source Index]] for direct links and [[Roblox Development Toolkit Catalog|24 - Tooling & Workflow/Roblox Development Toolkit Catalog]] for tool and package selection.

## Sources

- [Creator Hub tutorials](https://create.roblox.com/docs/tutorials)
- [Creator Hub documentation index for code agents](https://create.roblox.com/docs/llms.txt)
- [Creator Hub UI/UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design)
- [Roblox DevForum Resources](https://devforum.roblox.com/c/resources/71)
- [Blender manual](https://docs.blender.org/manual/en/latest/)
- [Luau docs](https://luau.org/)
