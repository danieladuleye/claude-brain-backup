# Roblox Development Toolkit Catalog

Reviewed 2026-10-11. This is a decision guide for free, source-available tools and libraries that can improve a Roblox workflow. “Free” describes access, not safety, maintenance, or permission to redistribute. Check the current release, license, dependencies, and supported Studio contract before adding a dependency.

## Start with the Studio-first workflow

Studio remains the source of truth for connected live-place work, hierarchy inspection, asset insertion, and playtests. Keep durable source in version control when practical. Add external tools to solve a real bottleneck, and test the round trip before moving an existing place into a new project format.

| Need | Good first option | What it gives you | Fit and caveat |
|---|---|---|---|
| Script and place source control | [Git](https://git-scm.com/) with a deliberate Studio backup/export routine | History, reviewable diffs, branches, rollback | Git does not automatically capture every Studio instance or asset. Decide how models, place files, and published assets are backed up. |
| Filesystem-to-Studio sync | [Rojo](https://github.com/rojo-rbx/rojo) | Maps files to DataModel instances, syncs scripts, builds place/model files, and supports syncback for supported workflows | Best for code-first projects. Existing places need project mapping and migration checks; it is not a one-click importer for every DataModel feature. Use a branch or duplicate place for the first round trip. |
| Pinning toolchain versions | [Rokit](https://github.com/rojo-rbx/rokit) | Project-local tool versions for repeatable CLI setup | Useful once more than one external tool is adopted. Do not add a manager just to run one formatter. |
| Installing Luau packages | [Wally](https://github.com/UpliftGames/wally) and [its package index](https://github.com/UpliftGames/wally-index) | Versioned package manifests and a lockfile | Read package source and license. Commit the lockfile; avoid floating dependencies for shipped work. |
| Formatting Luau | [StyLua](https://github.com/JohnnyMorganz/StyLua) | Deterministic formatting and editor/CI integration | Agree on one config before bulk formatting existing files, since formatting can create noisy diffs. |
| Luau language tooling | [Luau](https://github.com/luau-lang/luau) and [Luau LSP](https://github.com/JohnnyMorganz/luau-lsp) | Language implementation, type checking, autocomplete and diagnostics | LSP quality depends on a correct Roblox API definition and project sourcemap. An editor warning is not a substitute for Studio runtime evidence. |
| Static analysis | [Selene](https://github.com/Kampfkarren/selene) | Configurable lint checks for Lua/Luau | Configure Roblox globals and project conventions; review and fix findings instead of hiding broad rule sets. |
| Automated Luau tests | [TestEZ](https://github.com/Roblox/testez) | BDD-style test runner for Luau | Apply to logic that can be isolated. Studio integration and live services still need Studio testing. |

## Useful open-source libraries

These are options to evaluate, not a mandatory framework stack. Prefer a small number of well-understood dependencies over adopting all of them.

| Problem | Candidate | When it helps | Review before adoption |
|---|---|---|---|
| Cleanup of connections, instances, tasks | [RbxUtil / Trove](https://github.com/Sleitnick/RbxUtil) | Systems with clear lifetimes such as character, UI, round, or effect lifetimes | Confirm cleanup order and API version; every event connection and task should have an owner. |
| Reactive UI | [Fusion](https://github.com/dphfox/Fusion) or [React Luau](https://github.com/Roblox/react-luau) | Large state-driven interfaces with repeated components and frequent updates | Choose one only after a small representative UI spike. Keep ordinary ScreenGui/Instance knowledge; frameworks do not solve layout, navigation, or accessibility by themselves. |
| Profile/session persistence | [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore) | Player data requiring session ownership and controlled save lifecycles | Still follow Roblox DataStore guidance, handle failed starts and shutdown, test mock/live separation, and review the current upstream docs. Never treat a library as a substitute for receipt idempotency or schema migration design. |
| Engine and language reference | [Roblox Creator Hub](https://create.roblox.com/docs) and [Luau docs](https://luau.org/) | API behavior and language details | Prefer current official docs for platform behavior; check `Last updated` and verify important changes in Studio. |

## A practical adoption gate

Before bringing a tool or package into a game:

1. Name the friction it removes and the smallest place or branch where it can be tried.
2. Check the upstream repository's latest release, recent activity, open issues, license file, dependencies, and installation path.
3. Read the entry points and cleanup/error behavior. Search for hidden network calls, obfuscated code, arbitrary asset IDs, unsafe remote handlers, or unexpected Studio capabilities.
4. Record the pinned version and license. Prefer vendoring reviewed source or a lockfile over a moving `main` branch.
5. Test the full workflow in a disposable place. For sync tools, test both directions and preserve an untouched backup.
6. Keep the fallback path documented. Remove the dependency if it creates more maintenance than it saves.

## Fit for our workflow

- For a live Studio edit, continue to use the connected Studio integration and preserve the live hierarchy contract. External code sync is optional.
- For reusable source-heavy projects, start with Git and backups; pilot Rojo in a copy before migration.
- For scripts that benefit from typed navigation or bulk edits, add Luau LSP and StyLua after the project mapping is correct.
- Add Wally only for a reviewed dependency that earns its place. Record the exact package and version in the project.
- Use a small proof of concept before replacing our current GUI construction, persistence, or architecture patterns with a framework.

## Sources

- [Rojo repository and workflow scope](https://github.com/rojo-rbx/rojo)
- [Rojo getting started](https://rojo.space/docs/getting-started/new-game/)
- [Wally and lockfile documentation](https://github.com/UpliftGames/wally)
- [StyLua](https://github.com/JohnnyMorganz/StyLua)
- [Luau](https://github.com/luau-lang/luau)
- [Luau LSP](https://github.com/JohnnyMorganz/luau-lsp)
- [Selene](https://github.com/Kampfkarren/selene)
- [TestEZ](https://github.com/Roblox/testez)
- [RbxUtil](https://github.com/Sleitnick/RbxUtil)
- [Fusion](https://github.com/dphfox/Fusion)
- [React Luau](https://github.com/Roblox/react-luau)
- [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore)
- [Roblox data store best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices)

## Current status corrections (reviewed 2026-10-11)

The TestEZ repository is archived in the reviewed GitHub metadata, so treat it as a historical test framework, not the default recommendation for a new project. The Knit repository is also archived. RbxUtil, ProfileStore, React Luau, Fusion, and other library activity signals and license notes are tracked in [[Open Source Roblox Dependencies Field Notes]]. Recheck exact release status before adopting a package.

For an end-to-end decision between native Studio, Script Sync, and Rojo, read [[Roblox Project Source of Truth and Toolchain]]. This catalog lists candidates; it does not mean they are installed in a project.

## Studio-first routes and current references (reviewed 2026-10-16)

Roblox's current [third-party tools guide](https://create.roblox.com/docs/projects/external-tools) recommends Script Sync when the goal is external script editing/version control, and a file-first tool such as Rojo when the team wants the project represented as local files. Studio's [built-in MCP server](https://create.roblox.com/docs/studio/mcp) is the current documented AI-to-Studio route; the older public `Roblox/studio-rust-mcp-server` repository is archived. For Blender-to-Studio upload, see the first-party [Roblox Blender plugin](https://github.com/Roblox/roblox-blender-plugin). The current resource map is [[Roblox Development Resource Field Map - October 2026]].

Roblox notes that third-party tools are not maintained by Roblox and can change or stop working. Use a duplicate/branch for a new sync workflow and verify its round trip before connecting it to an existing project.

