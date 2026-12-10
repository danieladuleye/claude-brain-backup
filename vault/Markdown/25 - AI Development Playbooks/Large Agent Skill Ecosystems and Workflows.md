---
tags: [ai, agent-skills, development-workflow, research]
aliases: [Large Agent Skill Repositories, Vibe Coding Skill Ecosystems]
---

# Large Agent Skill Ecosystems and Workflows

Research snapshot: 2026-10-11. This note looks beyond Roblox-only repositories at the large public skill collections that shape coding-agent workflows. The figures are discovery snapshots, not quality scores. A large catalog does not mean its content, license, installation scripts, hooks, or safety have been audited.

## Big collections worth knowing

| Collection | Snapshot observed | What it contains | Useful ideas and limits |
|---|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | MIT; about 297k stars and 684 commits shown; active on 2026-10-10; supports a Codex plugin | Composable design, planning, implementation, debugging, review, verification, branch finish, and skill-writing workflows | Strong example of a coherent end-to-end method instead of disconnected tips. It makes TDD, subagent development, and some process steps mandatory. Treat those as design choices, not universal rules; check them against the specific task and current execution rules before adopting. |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT; about 276k stars; active on 2026-10-11; current Codex plugin support | A large cross-agent harness with 32 Codex skills, rules, roles, prompts, MCP entries, profiles, and optional hooks | High value as a menu for research-first workflows, skill routing, handoffs, security review, and tooling. It is a system-level framework, not a small skill. The install can affect local or project configuration; review the preview and exact components. Codex hook parity differs from Claude. |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | GitHub-maintained community collection; MIT repository; active 2026-10-09 | Hundreds of community instructions, custom agents, skills, hooks, workflows, MCP examples, and a searchable site | Useful discovery index and learning material. Individual submissions still need their own quality, compatibility, and license check. Most entries are Copilot-specific. |
| [composio-community/awesome-codex-skills](https://github.com/composio-community/awesome-codex-skills) | About 16.8k stars in the snapshot; no repository license metadata found | Codex-focused skill directory spanning development and non-development workflows | A good discovery source; do not copy or redistribute content from the repo until its license and each skill's provenance are clear. |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | About 2,400 skills claimed in its current README; MIT code/tooling and CC BY 4.0 written content; current URL redirects from the older antigravity-awesome-skills name | A large agentic skill catalog, CLI, MCP, and Workbench | Useful to search for a narrow candidate; too large to install blindly. The repository has its own content license split and source-attribution file, and individual upstream content can carry specific terms. Verify every selected skill and its source. |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Apache-2.0; active 2026-10-09; 74 skills advertised | Skills across engines, disciplines, and genres; includes seven named Roblox skills for Luau, DataStores, UI, networking, characters, physics, and Studio workflow | More focused than general lists. Its Roblox subgroup is a starting point for comparison, not a replacement for the Roblox-specific sources and Studio verification in this vault. |

The public repository license may cover its original code and written content in different ways. It does not automatically license copies of upstream material collected inside the directory. Follow attribution and source notices.

## Four agent tools from a social-media shortlist — reviewed 2026-10-17

The screenshot calls all four “Claude plugins,” but they are different kinds of tools. These are research leads for our Codex/Roblox workflow, not installed or Studio-tested dependencies.

| Tool | What it actually is | Roblox/Codex fit and adoption call |
|---|---|---|
| [Ponytail](https://github.com/DietrichGebert/ponytail) | MIT-licensed coding-agent skills/plugin focused on reuse, small solutions, and review. Current upstream tag checked 2026-10-17: `v5.3.2`. | Installed only `skills/ponytail-review` from the pinned `v5.3.2` tag at `C:\Users\Eriol\.codex\skills\ponytail-review`. It is an on-demand, report-only skill. The full plugin was not installed: its Codex adapter registers SessionStart, SubagentStart, and UserPromptSubmit hooks and injects broad rules automatically. Roblox Sauce routes explicit review requests to the narrow skill while preserving Roblox-specific evidence gates. |
| [OmniRoute](https://github.com/diegosouzapw/OmniRoute) | MIT-licensed local AI gateway/router, not a Claude plugin. Its active `release/v3.8.52` roadmap and README claim support for Codex CLI and Claude Code across provider/model accounts. | Not needed for building Roblox features. It changes which provider receives prompts and source, and the project expects users to connect provider accounts/credentials. The screenshot comment that it is broken is anecdotal; current upstream claims compatibility, but we have not tested it here. Do not switch the Codex desktop or route private game code through it without a separate, isolated compatibility and data-flow test. |
| [Graphify](https://github.com/Graphify-Labs/graphify) | MIT/Apache-2.0 licensed Python tool and agent skill for queryable project graphs. Latest release/PyPI version checked 2026-10-17: `v0.9.92`; package `graphifyy` requires Python 3.10+. | Potentially useful for a large exported/Rojo codebase, not the live Studio DataModel. The current upstream skill instructs agents to install the package with `pip --break-system-packages` when missing and mandates semantic-extraction subagent use; that is not a safe fit for this Studio-first workflow. Not installed. Revisit only with an isolated CLI setup and a narrow, reviewed Codex instruction; avoid its current skill prompt by default. |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT-licensed cross-agent library of 25 engineering skills; release page showed v0.6.12 (2026-10-03), and the repo documents native Codex plugin support. | Useful as a catalog for selective planning, test, review, and security ideas—not a Roblox-specific library. Its generic skills substantially overlap Codex's installed engineering skills and our local Roblox skills. Browse/select narrowly; do not install all 25 by default. |

### Takeaway for our Roblox workflow

- Keep [[Roblox Development Resource Field Map - October 2026]] and the existing `roblox-sauce` routing as the source of truth; these add candidates, not new mandatory layers.
- For a code review, use the installed `ponytail-review` skill on demand; simplify only after tracing the affected flow, and never cut validation, safety, tests, or accessibility to chase fewer lines.
- If a future task has a very large source-exported game, consider a Graphify CLI trial on a copy only after setting up an isolated Python tool environment and checking provider/data-residency behavior. Do not activate its current Codex skill prompt as-is.
- Treat OmniRoute as an intentional model-provider/networking change, not a free plugin toggle. Upstream compatibility claims do not prove compatibility with this Codex desktop session.
- Do not mass-install overlapping agent packs. Compare one focused skill against the existing workflow and test it before adding persistent hooks or global configuration.

### Adoption update — 2026-10-17

- Installed the single report-only [Ponytail review skill](https://github.com/DietrichGebert/ponytail/tree/v5.3.2/skills/ponytail-review) from the verified `v5.3.2` tag using the Codex skill installer. It is available on the next Codex turn at `C:\Users\Eriol\.codex\skills\ponytail-review`.
- Did not install Ponytail's lifecycle hooks, OmniRoute, Graphify's skill/CLI, or the 25-skill Addy Osmani pack. The first changes always-on agent behavior, OmniRoute changes provider/data flow, Graphify's [current skill instructions](https://github.com/Graphify-Labs/graphify/blob/main/graphify/skill.md) direct package installation with `pip --break-system-packages` and mandatory subagent use, and the broad pack overlaps existing installed skills. Graphify's CLI may still be reconsidered for a large exported codebase after setting up an isolated Python tool environment.

## A useful workflow distilled for our setup

Borrow these ideas when a task genuinely needs them:

1. **Think before building.** Clarify the player outcome, constraints, and systems in scope. For larger changes, write a brief with [[Reusable Roblox Task Briefs]].
2. **Inspect the real project.** Confirm the connected place, source of truth, current code, consumers, and runtime behavior before planning implementation.
3. **Plan a vertical slice.** Break broad goals into a small sequence where each part has an observable player outcome and a verification condition.
4. **Investigate failures from evidence.** Reproduce the symptom, inspect logs and state, test the hypothesis that best distinguishes likely causes, then change the root cause.
5. **Review the change against its contract.** Check the requested behavior, shared interfaces, security, data, device support, and visual fit.
6. **Verify and report.** Select appropriate evidence from [[Roblox Engineering Test Pyramid]] and clearly state the scenarios not exercised.
7. **Write back reusable lessons.** Update the best vault note with a dated, source-backed finding rather than recording every transient coding step.

This is already covered in focused form by [[Roblox Feature Delivery Workflow]], [[AI Roblox Development Playbook]], [[Roblox Studio Agent Safety and MCP Workflow]], and [[Roblox Engineering Test Pyramid]]. The goal is coherent retrieval, not reproducing another project's entire framework.

## Why we should not install a giant pack by default

A skill pack can add automatic triggers, bootstrap instructions, hooks, environment changes, project configuration, or subagent workflows. A large package can also repeat or contradict our current procedures. Select its smallest useful component and test it in an isolated project.

Before using any item:
- Record the exact repository and commit/release.
- Read its license and any embedded-source attribution.
- Review the skill, linked files, install/update scripts, configuration, hooks, and network behavior.
- Check what paths it writes and what its uninstall/restore process does.
- Run a safe dry run or install preview where available.
- Compare its behavior with our local skills, user direction, and current task constraints.
- Verify its result with a realistic request before it becomes a default.

GitHub's own skill documentation warns that community skills are not verified and may include prompt injections, hidden instructions, or malicious scripts. See [GitHub's skill installation guidance](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills). Our review process is in [[Free Roblox AI Skills Field Review]] and [[Roblox Source and Asset Trust Review]].

## Tutorials and channels

- [Roblox Creator Hub tutorials](https://create.roblox.com/docs/tutorials): first stop for current platform workflows and category-specific lessons.
- [Roblox official YouTube](https://www.youtube.com/roblox): platform videos, feature demonstrations, and webinars.
- [GnomeCode learning library](https://gnomecode.com/learn/help): free tutorials and project files; useful for following along with complete gameplay examples. Older lessons may use older APIs and patterns, so check version and server/client assumptions.
- [AlvinBlox](https://alvinblox.com): broad Roblox scripting and game-development tutorial library; use it to learn concepts and syntax, then verify current APIs in Creator Hub.
- Tutorials show a path, not a production guarantee. Rebuild the smallest system in a fresh place, inspect every included asset, and check current API/security documentation before shipping a pattern.

## Sources

- Superpowers: https://github.com/obra/superpowers
- ECC: https://github.com/affaan-m/ECC
- Awesome GitHub Copilot: https://github.com/github/awesome-copilot
- Awesome Codex Skills: https://github.com/composio-community/awesome-codex-skills
- Agentic Awesome Skills: https://github.com/sickn33/agentic-awesome-skills
- Game development agent skills: https://github.com/gamedev-skills/awesome-gamedev-agent-skills
- Ponytail: https://github.com/DietrichGebert/ponytail
- OmniRoute: https://github.com/diegosouzapw/OmniRoute
- Graphify: https://github.com/Graphify-Labs/graphify
- Addy Osmani's Agent Skills: https://github.com/addyosmani/agent-skills
- GitHub skills caution: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills
- [[Free Roblox AI Skills Field Review]], [[How We Build and Maintain Agent Skills]], [[Roblox Feature Delivery Workflow]]
