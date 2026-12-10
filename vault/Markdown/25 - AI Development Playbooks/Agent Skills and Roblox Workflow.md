# Agent Skills and Roblox Workflow

Reviewed 2026-10-11. These skills are the reusable operating procedures developed for Daniel's Roblox work. They complement this vault; the vault remains the durable source of project-independent notes and research. Skill files live outside the vault and should be read at the point of use.

## Skill routing

| Skill | Use it for | Location |
|---|---|---|
| `roblox-sauce` | Any substantive Roblox implementation, debugging, UI, networking, persistence, performance, Blender, VFX, research, or write-back | `C:\Users\Eriol\.codex\skills\roblox-sauce\SKILL.md` |
| `roblox-build-and-model` | Environments, props, modular kits, Studio/Blender path choice, import, scale, collision, and visual checks | `C:\Users\Eriol\.codex\skills\roblox-build-and-model\SKILL.md` |
| `roblox-build-polished-structures` | Part-based architecture and buildings with footprint, material, hitbox, and view checks | `C:\Users\Eriol\.codex\skills\roblox-build-polished-structures\SKILL.md` |
| `success-formula` | Game concepts, chart comparisons, retention, monetization, launch positioning, or major game decisions | `C:\Users\Eriol\.codex\skills\success-formula\SKILL.md` and its `references\success-formula.md` |

The skill catalog can change as skills are installed or updated. Use the current skill catalog rather than assuming this list includes every system or third-party skill available in a future session.

## Working sequence

1. **Route the task.** Read [[START HERE|00 - Vault Navigation/START HERE]], the topic map, relevant context pack, and the matching specialized note. Apply the relevant agent skill.
2. **Inspect reality.** Identify the exact connected Studio place. Inspect the hierarchy, scripts, shared templates, all consumers, and current runtime behavior before editing.
3. **Set a narrow contract.** Record what must change, what existing contract must survive, and the runtime evidence needed to call it done. Keep a backup for risky edits.
4. **Implement in the proper surface.** For live Studio changes, use the Studio integration and its supported script-edit pathway. For source-heavy work, keep source durable and reviewable; adopt external sync tooling only when it helps.
5. **Verify at the right level.** Inspect the resulting hierarchy and run a proportionate playtest. For UI, capture relevant layouts and input modes; for multiplayer, data, receipts, and replication, exercise failure cases as well as the happy path.
6. **Write back once.** Search for an existing topic first. Add dated evidence to the best note, or put an unresolved source-backed lead in `Markdown/90 - Research Inbox`. Keep guesses, transient progress, credentials, and unnecessary project IDs out.
7. **Report plainly.** Say what changed, where, what evidence supports it, and what remains unverified or blocked.

For current API research, start from the official [Creator Hub code-agent index](https://create.roblox.com/docs/llms.txt), search for the specific concept, and read its exact Markdown page. Do not guess docs URLs or confuse in-experience Engine APIs with external Open Cloud endpoints.

## Reusable operating rules

- Source review is not a playtest. A clean log, source diff, or started session does not establish full gameplay behavior.
- Treat remote payloads, client UI, client-owned state, prompts, and purchase callbacks as untrusted inputs. Server validation and idempotency belong in the implementation plan.
- Inspect shared templates and all consumers before replacing a runtime object. Preserve its hierarchy, type, pivot, sizing, and lifecycle contracts unless the task includes migrating those consumers.
- For visual work, define the target style, camera distance, gameplay scale, silhouette, color/value hierarchy, and platform constraints before adding detail.
- For UI, make one coherent design system for the experience, but do not let a third-party skill override user direction, mobile readability, gamepad navigation, accessibility, or the actual product style.
- For game-design recommendations, apply the Success Formula: evaluate EXPLODE, LAST, EARN, empty-server viability, and current chart comparables using current evidence.

## What belongs in the vault

Write durable reusable rules, current primary-source corrections, verified implementation patterns, and repeatable failure modes. Leave one-off worktree paths and place IDs out unless a note is deliberately project-scoped. Link skill files as operating procedures; do not paste their entire contents into multiple notes.

See [[AI Roblox Development Playbook|AI Roblox Development Playbook]] for the implementation checklist, and [[Roblox Development Toolkit Catalog|24 - Tooling & Workflow/Roblox Development Toolkit Catalog]] before installing external developer tooling.

## Free skills and skill maintenance

No third-party Roblox skill pack was installed during this review. Use [[Free Roblox AI Skills Field Review]] for the audited shortlist, license/activity signals, and import gate. Use [[How We Build and Maintain Agent Skills]] when designing or changing one of our own skills. The official Studio connection and its mutation boundary are documented in [[Roblox Studio Agent Safety and MCP Workflow]].

## Reference-driven capability refresh — 2026-10-12

Community advice suggested regularly searching recent GitHub repositories for Roblox UI, system-building, environment-building, and general agent skills, then preserving useful findings in Markdown. Keep that idea, but use it as a controlled research loop rather than blindly installing or copying whatever ranks highest.

1. Search current repositories and official Roblox sources for the exact missing capability. Record the review date and pin the exact commit or release being evaluated.
2. Check the license, provenance, maintenance activity, dependencies, install scripts, hidden network behavior, and overlap with our existing skills before adopting anything. Treat README claims, stars, and screenshots as leads rather than proof.
3. Give the agent concrete visual references for style and layout: gameplay screenshots, annotated UI references, target device sizes, and licensed or user-owned assets. References communicate goals; they do not authorize cloning another game's map, UI, art, or copyrighted assets.
4. Trial one narrow component in an isolated place or fixture. Verify it against Studio behavior, mobile readability, gamepad navigation, performance, and the project's existing contracts before promotion.
5. Store only the durable result in the vault: source URL, pinned revision, license, evidence, failure modes, acceptance criteria, and whether the candidate was adopted, rejected, or left for research. Put unresolved leads in `Markdown/90 - Research Inbox`.
6. Self-correction is a measured loop: define the expected result, inspect the miss, update the procedure or skill, rerun the same check, and keep the change only when the evidence improves. Do not treat accumulating random repositories as training or improvement by itself.

Use [[Free Roblox AI Skills Field Review]], [[Large Agent Skill Ecosystems and Workflows]], and [[Roblox Source and Asset Trust Review]] as the import gate for this process.

## Claude Code is now the primary agent — 2026-11-01

Daniel is moving Roblox work to Claude Code full-time. The skills in the routing table above were ported to `C:\Users\Eriol\.claude\skills\`: `roblox-sauce`, `success-formula`, `roblox-liveops`, `roblox-thumbnail`, `roblox-resource-scout`, `roblox-project-handoff`, and `ponytail-review`. Claude's own `roblox-build-and-model` and `roblox-build-polished-structures` were newer than the Codex copies and were kept. The Claude copies are canonical from this date. The Codex copies under `.codex\skills` were left unchanged and still point at the vault's old location.

The vault lives at `C:\Users\Eriol\OneDrive\Desktop\Assets\Roblox Sauce`. Its previous path under `Desktop\Roblox Dev Stuff` no longer exists, although Obsidian's vault list still records it.

Standing write-back rule from Daniel, 2026-11-01: anything new found during Roblox development research goes back into the vault. Verified findings go in the best existing note. Anything unverified goes in `Markdown/90 - Research Inbox` with an uncertainty label, so the capture rule does not turn guesses into guidance.

Evidence: file copy, path replacement and a search for leftover references were checked on 2026-11-01. Skill routing in a fresh session has not been tested yet.

