# Roblox Development Resource Field Map — October 2026

Reviewed 2026-10-16. This is a practical index of canonical sources, not a recommendation to install every package. GitHub stars, marketplace availability, and free price do not establish code quality, license compatibility, or safety. Check the exact release, license, dependencies, and source before adoption.

## The workflow choice that matters most

Roblox's current guidance distinguishes **Script Sync** for external editing/version control of scripts from a file-first project workflow such as **Rojo**. Studio remains the source of truth for the connected live place unless we deliberately migrate a project. Don't run two competing sync systems against the same live project without testing that arrangement in a copy. See [Third-party tools](https://create.roblox.com/docs/projects/external-tools), [Script Sync](https://create.roblox.com/docs/scripting/sync), and [place files and backups](https://create.roblox.com/docs/projects/place-files).

For our existing Studio-first projects, keep using the connected Studio workflow. For a new or deliberately file-first project, pilot Rojo on a duplicate/branch, pin tools, keep the lockfile, and prove a complete round trip before moving more work into it.

## Best starting points by job

| Job | Start here | Why / adoption note |
|---|---|---|
| Roblox API, policy, security, design, and production guidance | [Creator Hub docs](https://create.roblox.com/docs/) and [Roblox/creator-docs](https://github.com/Roblox/creator-docs) | Primary platform reference; the repository is the docs source and is CC BY 4.0. Check the live page for current policy and feature status. |
| Script-only external editing | [Studio Script Sync](https://create.roblox.com/docs/scripting/sync) | Built-in route when the goal is external editing/version control without making the entire project file-first. |
| AI ↔ Studio interaction | [Studio MCP setup](https://create.roblox.com/docs/studio/mcp) and the [official Studio Agent plugin](https://github.com/Roblox/roblox-studio-agent-plugin) | Current Creator Hub docs describe the MCP server built into Studio, with an official assistant plugin. The public `Roblox/studio-rust-mcp-server` repository is archived, so do not treat that old proxy as the current product. |
| Source-controlled project and Studio sync | [Rojo](https://github.com/rojo-rbx/rojo) + [Rokit](https://github.com/rojo-rbx/rokit) | File ↔ DataModel mapping and project-pinned CLI tools. External tooling is not maintained by Roblox; test the mapping and round trip on a copy. |
| Package dependencies | [Wally](https://github.com/UpliftGames/wally) **or** [Pesde](https://github.com/pesde-pkg/pesde) | Choose one package workflow per project, pin versions, commit its lockfile, and read the package's own license. Pesde is a newer alternative; don't migrate just because it exists. |
| Luau editing/type checks | [Luau](https://github.com/luau-lang/luau), [Luau LSP](https://github.com/JohnnyMorganz/luau-lsp) | Language tooling; LSP needs a correct project sourcemap and Roblox definitions. Static diagnostics do not prove the live Studio behavior. |
| Formatting and lint | [StyLua](https://github.com/JohnnyMorganz/StyLua) + [Selene](https://github.com/Kampfkarren/selene) | A restrained, pinned formatter/linter pair helps CI and review. Agree on config before formatting existing files to avoid noisy diffs. |
| Standalone Luau scripts/build automation | [Lune](https://github.com/lune-org/lune) | Run build, test, data-processing, or asset pipeline scripts outside Studio; inspect scripts and their permissions before execution. |
| Low-friction original assets | [Roblox Blender plugin](https://github.com/Roblox/roblox-blender-plugin) + [official Blender workflow](https://create.roblox.com/docs/art/blender) | First-party bridge using Open Cloud. Review permissions/API-key handling before configuring uploads. |
| Agent skills and coding-agent tooling | [[Large Agent Skill Ecosystems and Workflows]] | Includes the 2026-10-17 review and adoption decision: only Ponytail's pinned review skill was installed; the full plugin hooks and other candidates were not. |

## GitHub shelf: tools, libraries, examples

### Language, editing, project and build tools

- [Luau](https://github.com/luau-lang/luau) — language implementation, CLI, type checker, and compiler.
- [Rojo](https://github.com/rojo-rbx/rojo) — filesystem-to-DataModel sync/build workflow.
- [Rokit](https://github.com/rojo-rbx/rokit) — project/global pinning for toolchain versions; preferred in current Creator Hub setup examples over older Foreman/Aftman instructions.
- [Wally](https://github.com/UpliftGames/wally) and [wally-index](https://github.com/UpliftGames/wally-index) — Roblox package manifest, lockfile, and package index.
- [Pesde](https://github.com/pesde-pkg/pesde) — alternative Luau package manager; check its current Roblox guide and project compatibility.
- [Luau LSP](https://github.com/JohnnyMorganz/luau-lsp) — editor language server, type checking, autocomplete, and diagnostics.
- [StyLua](https://github.com/JohnnyMorganz/StyLua) — Luau/Lua formatting.
- [Selene](https://github.com/Kampfkarren/selene) — static linting; configure Roblox globals and pin the generated Roblox standard library when reproducibility matters.
- [Lune](https://github.com/lune-org/lune) — standalone Luau runtime for build scripts, tooling, and test harnesses.
- [darklua](https://github.com/seaofvoices/darklua) — source transformation and build-pipeline rules.
- [rbx-dom](https://github.com/rojo-rbx/rbx-dom) — Roblox instance serialization and format tooling used by file/build pipelines.
- [roblox-ts](https://github.com/roblox-ts/roblox-ts) — TypeScript-to-Luau route if the team explicitly wants TypeScript and its ecosystem.
- [Argon](https://github.com/argon-rbx/argon) — alternative full-featured Studio sync/build workflow; compare it with Rojo and avoid overlapping sync ownership.
- [Mantle](https://github.com/blake-mealey/mantle) — infrastructure-as-code/deployment for Roblox projects; useful for an established automated release process, not necessary for a Studio-only prototype.
- [Moonwave](https://github.com/evaera/moonwave) — API documentation generation from Luau comments.
- [rbxcloud](https://github.com/Sleitnick/rbxcloud) — CLI/library for Roblox Open Cloud; scope API keys narrowly and never commit them.
- [Roblox Blender plugin](https://github.com/Roblox/roblox-blender-plugin) — first-party open-source Blender-to-Roblox upload bridge.
- [rbxasset](https://github.com/Roblox/rbxasset) — publish built `.rbxm` packages to Creator Store via Open Cloud. It depends on Lute and requires upload-capable keys; treat as a later CI option, not an asset downloader.

### Reusable Luau packages

- [RbxUtil](https://github.com/Sleitnick/RbxUtil) — modular utilities; select a single need such as Trove cleanup, a signal, or a component helper instead of adopting a broad framework.
- [Roblox Lua Promise](https://github.com/evaera/roblox-lua-promise) — Promise-style async control flow; understand cancellation, rejection, and cleanup semantics before wiring it into gameplay.
- [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore) — session-aware player profile persistence. Still requires correct schema migrations, shutdown handling, receipt idempotency, failure paths, and current DataStore guidance.
- [React Luau](https://github.com/Roblox/react-luau) — Roblox's React-style UI library, useful when a UI has enough state/components to justify the framework.
- [Fusion](https://github.com/dphfox/Fusion) or [Vide](https://github.com/centau/vide) — reactive UI alternatives. Prototype one; do not mix UI architectures casually. Native ScreenGuis remain fine for simple interfaces.
- [Cmdr](https://github.com/evaera/Cmdr) — developer/admin command console; authorize commands on the server and keep sensitive commands unavailable to ordinary clients.
- [Matter](https://github.com/matter-ecs/matter) — MIT ECS library for entity-heavy gameplay; its upstream organization is now `matter-ecs`, not the original `evaera` namespace. Add only when data-oriented scale solves a real problem.
- [Flamework](https://github.com/rbxts-flamework/core) — typed framework for TypeScript projects. It brings a TypeScript compiler/framework commitment; not a Luau drop-in.
- [Roblox Signals](https://github.com/Roblox/signals) — first-party declarative state-management library; inspect its API fit before replacing a small local state module.
- [Roblox Focus Navigation](https://github.com/Roblox/focus-navigation) — first-party focus-navigation library for React-integrated UI, especially relevant when gamepad/controller navigation is a real need.

### Testing, learning, and research

- [OpenGameEval](https://github.com/Roblox/open-game-eval) — first-party benchmark/evaluation scripts for LLM tasks in stateful Studio sessions. Research/testing tool, not a gameplay dependency; its API requires a narrowly scoped Studio-evaluations key and evaluation runs.
- [Roblox/resources](https://github.com/Roblox/resources) — sample projects, templates, and packages published by Roblox; the official Creator Hub also links these samples.
- [Roblox Creator Docs source](https://github.com/Roblox/creator-docs) — searchable Markdown history and docs source.
- [awesome-roblox/awesome-roblox](https://github.com/awesome-roblox/awesome-roblox) — broad, maintained discovery index covering libraries, tools, plugins, and projects. Its entries still need individual review.
- [useful-roblox-resources](https://github.com/loominatrx/useful-roblox-resources) — community index; use it to discover links, not as a current license or maintenance guarantee.
- [Rojo resource guide](https://rojo.space/docs/intro/) — explains the file-first tool ecosystem and why Git review/build automation become possible.
- [Roblox Creator Store docs](https://create.roblox.com/docs/production/creator-store) — asset discovery and distribution. Creator Store access is not a code-security review; inspect inserted models/plugins and each asset's permission state.

## Broad discovery queues (not individually audited here)

These are useful searches when a task calls for more candidates, but I am not endorsing every result: [awesome-roblox](https://github.com/awesome-roblox/awesome-roblox), [GitHub Roblox topic](https://github.com/topics/roblox), [rbxdev topic](https://github.com/topics/rbxdev), [Roblox DevForum community resources](https://devforum.roblox.com/c/resources/), [Roblox Creator Store](https://create.roblox.com/store), and the existing [[Free Roblox Asset and Open-Source Resource Atlas]] plus the local [RoClicks field review](RoClicks%20Roblox%20Development%20Field%20Review.md).

For non-Roblox-specific materials, continue to use the licensed sources already reviewed in the asset atlas (for example Kenney and Poly Haven) and check exact per-asset terms. Free download is not redistribution permission.

## Non-GitHub shelf: places to learn, inspect, and find production material

Live-checked 2026-10-16. These are useful working surfaces, not a blanket endorsement of every post or asset on them.

| Source | Best use | How to get value without importing trouble |
|---|---|---|
| [Creator Hub tutorials](https://create.roblox.com/docs/tutorials) | Current, task-based Studio lessons across scripting, UI, animation, modeling, environments, audio, effects, input, and cameras. | Use the smallest tutorial that answers the task. Recheck the linked API reference and current engine behavior before adapting older-looking examples. |
| [Studio templates](https://create.roblox.com/docs/resources/templates) | Inspectable starter experiences for mechanics and production patterns: platformer, laser tag, racing, concert/event sequencing, homestore, and more. | Open a copy, trace the data model and state flow, then extract only the pattern needed. A template being uncopylocked does not make every script production-ready or mean its art should be copied wholesale. |
| [Creator Store](https://create.roblox.com/store) and [asset documentation](https://create.roblox.com/docs/production/creator-store) | Roblox-ready models, audio, materials, images, UI, and Studio plugins. Asset detail pages expose the creator, update date, ratings, technical counts, previews, and sometimes a Try in Roblox demo. | Prefer the official Store/Toolbox route over random model links; inspect the exact asset and dependencies in a disposable place. Disable Scripts while checking a model's structure if appropriate, but still review its code before anything is enabled. Permissions answer whether an asset may load, not whether its code is safe. |
| [Creator Store asset query docs](https://create.roblox.com/docs/projects/assets/api) | Search/filter Store assets outside Studio using Roblox's asset-query API. | Treat API results as discovery metadata only; verify ownership, current permission state, and the real asset page before using anything. |
| [DevForum Resources](https://devforum.roblox.com/c/resources/) and [Community Tutorials](https://devforum.roblox.com/c/resources/community-tutorials/46) | Fresh community modules, Studio workflows, bug workarounds, and focused tutorials; the Resources area separates community resources, tutorials, staff posts, and events. | Check the post date, author, linked canonical source, version, license, and later replies. A post or a high view count is not a security review or a promise that the technique still works. |
| [Roblox Creator Events](https://events.roblox.com/) | Official webinars, livestreams, creator interviews, and replays—often more useful than a random tutorial for production context. | Search the live calendar for the specific craft (security, economy, animation, localization, UI); record dates because event schedules and replays change. |
| [Creator Analytics](https://create.roblox.com/docs/production/analytics/get-started), [Acquisition](https://create.roblox.com/docs/production/analytics/acquisition), and [Discovery](https://create.roblox.com/docs/discovery) | First-party evidence about funnels, traffic sources, retention, engagement, and recommendations. | Instrument an onboarding funnel, compare the right cohort/benchmark, then run a controlled change. For thumbnails and metadata, optimize for accurate, qualified plays and downstream engagement—not clicks in isolation or guesses about a secret algorithm. |
| [GDC Vault: The 30-Second “Roblox” Rule](https://gdcvault.com/play/1034302/The-30-Second-Roblox-Rule) | A production talk about hooks, conversion, retention, and community growth on Roblox. | Treat it as a case study and a source of questions, not platform policy or universal proof; access to the full talk may depend on GDC's current access model. |
| [Local RoClicks archive and field review](RoClicks%20Roblox%20Development%20Field%20Review.md) | The already-downloaded tutorials, workflow pages, code/tools, VFX textures, build-reference images, and extracted skills. | Search the local archive before downloading from the site again. Review each candidate's source, permission, license, and project fit; keep archive integrity separate from asset rights and code safety. |

The companion [[Free Roblox Asset and Open-Source Resource Atlas]] already covers non-GitHub art and sound discovery (Kenney, Poly Haven, ambientCG, Quaternius, OpenGameArt, Game-icons, Freesound, Google Fonts, itch.io, UI Resources, BuiltByBit, and Clearly Development) with per-source license cautions. Follow the exact item/pack license; a marketplace's Free filter is not a commercial-use license.

### The practical resource loop

1. Define the job and inspect the connected place or target workflow first; don't browse plugins as a substitute for identifying the problem.
2. Read current Creator Hub docs, then use a small official template/tutorial to validate the concept in isolation.
3. Use DevForum, RoClicks, videos, and marketplaces to discover alternatives and production tricks—not to override current docs or project contracts.
4. Before adopting code, plugins, or assets, pin the author/source/version, read the license and dependencies, inspect scripts and network/save behavior, and test in a copy.
5. Keep the useful result: measured before/after evidence, tested asset provenance, gotchas, and a direct vault link. Skip adding another link dump when it contributes no new decision or technique.

### New operating tips from this pass

- Discovery work should connect creative assets to player outcomes: Roblox's current analytics documentation points to acquisition funnels and engagement/retention; metadata should accurately communicate the game. Our thumbnail workflow therefore keeps distinct visual promises honest, then judges qualified plays and follow-through instead of celebrating raw CTR alone.
- Treat official templates as free, inspectable examples. Their highest value is seeing how the DataModel, mechanics, UI, and scripts fit together; they are not automatic drop-in systems for an unrelated live place.
- The Creator Store's technical detail and permission controls are useful preflight signals, but neither ratings nor permissions certify a plugin/model as safe. Source review and an isolated test still matter.
- Creator Events is a better way to catch new official workflows than relying on old YouTube tutorials; save durable takeaways in the vault, not temporary calendar listings.
- The most reusable “sauce” is a repeatable extraction method: identify the exact pattern in a reference, test it against our own requirements, then record the adapted rule and its limits. Do not copy another game's art or blindly transplant its systems.

## Adoption and trust gate

Before we add a repo, plugin, or asset to a live project:

1. Name the exact problem it solves and compare it with Studio/native Luau or a pattern already in the vault.
2. Inspect the canonical upstream release, recent activity/issues, license file, dependency chain, install/build scripts, and required Studio/Open Cloud permissions.
3. Review source for hidden `require(assetId)`, unexpected HTTP, obfuscation, arbitrary `loadstring`, hidden remotes, destructive edit-time behavior, credential access, and undeclared assets.
4. Pin the version/commit, keep the license and source reference, and test it in an isolated copy.
5. Check lifecycle cleanup, server authority, platform/controller behavior, data migration, and fallback before shipping.

Never treat a free price, an uncopylocked place, a curated roundup, or a star count as a license or security guarantee. The older [Roblox `studio-rust-mcp-server` repository](https://github.com/Roblox/studio-rust-mcp-server) is archived (April 2026); use the current [built-in Studio MCP docs](https://create.roblox.com/docs/studio/mcp) instead.

Related: [[Roblox Development Toolkit Catalog]], [[Open Source Roblox Dependencies Field Notes]], [[Free Roblox Asset and Open-Source Resource Atlas]], [[Roblox Game Design Master Library - Workflow Index]], [[Roblox Source and Asset Trust Review]], [[Roblox Project Source of Truth and Toolchain]].
