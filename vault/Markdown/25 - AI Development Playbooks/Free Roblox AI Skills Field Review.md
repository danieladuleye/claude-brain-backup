---
tags: [roblox, ai, agent-skills, research]
aliases: [Roblox Skill Pack Review, Free Roblox AI Skills]
---

# Free Roblox AI Skills Field Review

Research snapshot: 2026-10-11. This is an audit trail and selection guide, not a recommendation to install every pack. Repository status, docs, and APIs drift. Recheck the upstream page and exact revision before importing.

## What this review says

Free skill packs are useful as reference material and sometimes as working agent procedures. A skill is still untrusted input to the agent: review its instructions, scripts, installer, license, update date, and tool permissions before installing it. Multiple overlapping packs can route the same request in conflicting ways.

For our setup, keep [[Agent Skills and Roblox Workflow]] as the local routing layer, keep the vault as the durable reference library, and trial at most one external Roblox domain skill at a time. The strongest candidate reviewed here is MSayib's version-stamped package for API freshness, example auditing, and live Studio safety. EL4CTEO's larger topic coverage and CI are worth comparing against it. Neither should override actual Studio evidence or Creator Hub.

## Shortlist

| Project | License / checked signal | What appears valuable | Limits and adoption call |
|---|---|---|---|
| [Roblox/roblox-studio-agent-plugin](https://github.com/Roblox/roblox-studio-agent-plugin) | MIT; first-party Roblox repo; reviewed 2026-10-11 | Official Codex/ChatGPT desktop connection to Studio's built-in MCP, with a documented split between read-only and mutating tools | This configures a powerful live connection; it is not a general domain knowledge pack. It can change place/account state. Our Studio tools already exist, so adopt its safety model and setup material, not a second bridge. |
| [MSayib/roblox-dev-skill](https://github.com/MSayib/roblox-dev-skill) | MIT; repo showed 35 stars, pushed 2026-10-07; version 2.14.0 says API dump verified for Studio 0.741 / Luau 0.740 on 2026-10-01 | One router plus 14 focused references, explicit agent-to-Studio and player-to-server threat models, worked examples, trigger eval cases, installer tests, local API dump splitter/diff tool, example/API audit | Its exact API snapshot is already stale as Studio advances. README says its monitor is manual, not background auto-update. Installer is PowerShell/curl-based and should be inspected before running. Strongest candidate for an isolated trial or for borrowing its maintenance pattern. |
| [EL4CTEO/roblox-skills](https://github.com/EL4CTEO/roblox-skills) | MIT; repo showed 17 stars, pushed 2026-09-28; README says API checked against Studio 0.740 in September 2026 | 23 separated topic skills, Codex support, small trigger descriptions, CI type-checking Luau examples against API and a weekly deprecated-API check | Coverage overlap with our local skills is high. README claims do not substitute for reviewing CI config, skill bodies, and install script. The declared source snapshot is older than MSayib's October snapshot. Consider for a side-by-side focused trial, not mass install. |
| [AshExplained/roblox-skills](https://github.com/AshExplained/roblox-skills) | MIT; repo showed 16 stars and last push 2026-07-01 | Lifecycle, issue triage, release operations, localization/accessibility, creator store security, economy, analytics, and handoff workflows | README title says 40 skills while repository description says 34, a consistency issue. This is a Claude-oriented pack. Treat as a topic discovery map until individual files and compatibility are reviewed. Its concepts may help fill gaps in our game operations notes. |
| [benhelland/roblox-claude-skills](https://github.com/benhelland/roblox-claude-skills) | No repository license metadata found in this review; last push shown 2026-04-12 | Small workflow examples for Rojo, linting, API lookup, scaffolding, and Studio debugging | Do not copy or redistribute without explicit license terms. Low activity signal. Links are research leads only. |
| [flatbedj/roblox-skills](https://github.com/flatbedj/roblox-skills) | No repository license metadata found in this review; last push shown 2026-09-20 | 19 skill files span core, networking, persistence, UI, MCP, performance, and marketing artwork | Do not install or copy until terms and individual claims are reviewed. The repository itself says zero stars at review time; stars are a weak signal anyway. |
| [Roblox/open-game-eval](https://github.com/Roblox/open-game-eval) | MIT; Roblox-maintained public evaluation project; reviewed 2026-10-11 | Stateful Studio task benchmark with executable checks and play-session evaluations; excellent inspiration for measuring agent behavior | This is an evaluation framework, not a skill pack or normal project test runner. The service requires an Open Cloud studio-evaluations key and model-provider credentials for model runs. Do not send private place content or keys through a test setup without a separate review. |

## Why the first two stand out

The MSayib and EL4CTEO projects describe verifiable freshness and code-example checks rather than presenting a large amount of prose as proof. Those checks do not guarantee that every design choice is right, but they create an update loop: read current API data, flag deprecations, and catch examples that no longer compile.

Their biggest transferable idea is to version every API claim and make stale knowledge obvious. The vault should record the source URL, last checked date, engine or API version when known, and whether the guidance was verified in live Studio. A web page fetch is source research; it is not a Studio reproduction.

The official Roblox Studio agent plugin is the only one in this set that changes how Codex connects to Studio. Its repo separates read-only tools from tools that can change the place, insert assets, or upload content. That distinction should be visible in every workflow that uses a live place.

## Import review gate

Before a skill is installed, copied into our skill folders, or made a default routing rule:

1. Pin an exact commit or release. Record repository URL, commit SHA, date checked, license, and maintainer activity.
2. Read every entrypoint and referenced instruction. Search for install hooks, shell commands, network downloads, credential access, destructive filesystem operations, auto-publish behavior, and requests to ignore higher-priority instructions.
3. Inspect scripts and CI separately from Markdown. An MIT license permits use under its conditions; it does not certify security or correctness.
4. Check the skill name and description against the Agent Skills format. Test likely trigger and non-trigger requests to spot broad routing.
5. Compare with our existing global skills. Prefer a narrow additive reference over duplicate skills that both seize every Roblox task.
6. Run the candidate in an isolated disposable project and compare its changes and verification quality to our normal workflow.
7. Recheck the license and source attribution before redistributing any portion. If terms are missing, link to the source and write an original summary instead of copying it.

## A practical trial scorecard

Score the skill 0–2 per dimension (0 = absent or misleading, 1 = partly useful, 2 = strong and demonstrated). Keep a short example as evidence for each score.

| Dimension | What to inspect |
|---|---|
| Task fit | Does it improve a real Daniel workflow not already handled by roblox-sauce or success-formula? |
| Freshness | Are API/version claims dated, and is the update procedure clear? |
| Source quality | Does it prefer Creator Hub and distinguish official behavior from experience? |
| Safety | Does it warn before Studio, account, filesystem, publishing, or asset mutations? |
| Verification | Does it require runtime evidence and give reproducible scenarios? |
| Retrieval | Are instructions scoped, routed on demand, and linked to focused references? |
| Maintainability | Are licenses, release history, tests/evals, and install/update/uninstall behavior clear? |

A candidate should improve a demonstrated workflow and score well in safety and verification before it becomes part of the default skill set. Popularity is not a proxy for correctness.

## Working source list

- Agent Skills format: https://agentskills.io/specification
- Official Studio agent plugin: https://github.com/Roblox/roblox-studio-agent-plugin
- Roblox Studio native evaluation harness: https://github.com/Roblox/open-game-eval
- Candidate API-aware skill: https://github.com/MSayib/roblox-dev-skill
- Candidate multi-topic skill pack: https://github.com/EL4CTEO/roblox-skills
- Broader production workflow pack: https://github.com/AshExplained/roblox-skills

## Related notes

[[How We Build and Maintain Agent Skills]], [[Roblox Studio Agent Safety and MCP Workflow]], [[Roblox Project Source of Truth and Toolchain]], [[Roblox Engineering Test Pyramid]], [[Verified Source Index]], [[Roblox Development Toolkit Catalog]]

## Source spot-check record

Two candidate skill repositories were cloned for read-only inspection on 2026-10-11. No installer or repository script was executed.

- MSayib/roblox-dev-skill at commit fd4926f093dbdea137f0ed1d38aae4945b714785: reviewed the entrypoint and portions of the Windows/Unix installers and API tools. The Windows script supports a local source path and dry run, moves conflicts into backups, records managed links, and avoids recursively deleting a link target. The documented one-line installer still downloads and executes remote PowerShell with irm/iex, so prefer a pinned local checkout and inspect it before an install. The API dump step downloads about 8 MB; its own readme says refresh is manual rather than an automatic background job.
- EL4CTEO/roblox-skills at commit 11571e0622bb96c0d469e5c688bed7017c6b5cda: reviewed its Studio MCP skill and installer/setup-tools scripts. The PowerShell installer copies selected skills; its Force option recursively removes an existing skill destination before copying. Its Unix helper downloads the latest luau-lsp and StyLua release archives and a raw type-definition file without an integrity hash visible in that script. Pin and review tools before running setup.
- These are spot checks, not a complete source audit. CI workflows, all 23 skill bodies, dependency provenance, and isolated agent behavior still need review before either pack is adopted.


## General-purpose skill systems

Roblox-specific packs are only part of the opportunity. Larger general workflow systems can supply planning, debugging, source control, review, and handoff patterns. [[Large Agent Skill Ecosystems and Workflows]] compares Superpowers, ECC, Awesome Copilot, Awesome Codex Skills, AAS, and a game-development-wide repository.

GitHub warns that community skills are not verified and may include prompt injection or malicious scripts. The impressive catalog size is a search advantage; it is not a quality, safety, license, or compatibility guarantee. We adopt only narrow, reviewed components.

