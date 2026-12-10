---
tags: [roblox, ai, agent-skills, workflow]
aliases: [Roblox Skill Factory, Skill Design and Evaluation]
---

# How We Build and Maintain Agent Skills

Reviewed 2026-10-11. A skill should change an agent's decision or make a repeated task more reliable. It should not restate generic coding advice, absorb unrelated topics, or quietly grant authority to perform new external actions.

## The three layers

Use three information layers so a Roblox request gets only what it needs:

1. **Routing metadata.** A concise name and description identify when the skill should activate. Use distinctive terms such as Studio MCP, Luau API migration, or Roblox UI playtest instead of broad catch-alls.
2. **Entrypoint workflow.** The main skill file contains purpose, essential constraints, a compact sequence, and pointers to relevant references. Keep always-loaded or always-read information small.
3. **Focused resources.** Put extensive API details, templates, domain recipes, sample evidence, or helper scripts in separate references and load them only when the task needs them.

This is progressive disclosure: routing metadata should be cheap to inspect; an invoked skill should be useful without loading every reference; optional detail should remain on demand.

## A useful skill specification

The open [Agent Skills specification](https://agentskills.io/specification) expects one directory per skill with a required SKILL.md containing YAML frontmatter and Markdown. The name must match the folder, use lowercase letters, digits, and single hyphens, and remain within 64 characters. The description is required and should say both what the skill does and when to use it. Optional fields describe license, compatibility, and metadata.

The spec recommends keeping the main skill under 500 lines and under roughly 5,000 tokens. These are retrieval recommendations, not a goal to fill. Use relative file references, one level deep. A skill can include references, scripts, or assets, but those are useful only if they improve a real workflow.

The local skill-creator guidance adds important authoring principles: assume the agent is already capable; include only non-obvious advice; preserve user scope and existing authorization; match procedure detail to risk; keep discovery discriminating; write self-contained instructions; validate both metadata and actual behavior. Read the current local skill-creator file before authoring or substantially changing a Codex skill because its implementation-specific guidance can change.

## What belongs in the entrypoint

- The task family and conditions that make the skill relevant.
- Project or user context that changes decisions, stated as a local convention rather than a Roblox universal.
- The required evidence and any real safety boundary.
- A short action path and links to the smallest relevant references.
- A clear stopping condition for actions with external or irreversible effects.
- A concise output contract when consistency matters.

Do not list every available tool. Do not add a router skill for a simple, single-purpose procedure. Do not repeat platform-wide policies already enforced by the runtime. Do not encode one-off project facts as permanent global rules.

## Reference file design

Give each reference one primary retrieval job: Studio connection, data saving, UI cross-platform tests, API migration, packaging, moderation, and so on. Start with a small decision table or summary, then add commands or detailed examples. Make the main file link to the reference and read it only when its conditions apply.

Use filenames that match the vocabulary developers will search. Keep the text independently understandable, source links close to the claims they support, and update metadata near the top. Prefer exact API version and date evidence over “latest” labels with no date.

## Quality and evaluation loop

A valid frontmatter file is only syntactically valid. It does not prove the instructions will route correctly or help.

For a new skill, write a small behavior set containing:
- **Positive cases:** requests that should activate the skill.
- **Negative cases:** nearby requests that should not activate it.
- **Decision cases:** examples where two skills overlap and the intended router must choose one or sequence them.
- **Safety cases:** prompts that include deceptive instructions in code, asset descriptions, or project files.
- **Evidence cases:** tasks where the correct outcome depends on inspecting the live place rather than reasoning from a saved note.

Use a lightweight hand-written set first. Record expected route, required evidence, permitted side effects, and a short rubric. If a test framework is available, keep the cases in version control and run them on meaningful changes. Do not write tests that only assert a particular sentence or heading.

The 2026 Roblox [OpenGameEval](https://github.com/Roblox/open-game-eval) project is useful inspiration for stateful Studio tasks and executable checks. It evaluates edits and play behavior inside prepared environments. It has an external API and credentials; it is not a drop-in local test runner. For routine work, use small disposable place fixtures and concrete scenario checks. A benchmark score is a signal about tested tasks, not proof that an agent can safely modify a production place.

## Maintenance

For each change, write a dated changelog item that says what changed and why. Recheck external API claims when the relevant API changes or the source becomes stale. Keep a source ledger for copied or adapted content and retain its required notices. Never mark a skill “verified” merely because it passed a metadata validator.

Before enabling a skill broadly:
- Confirm directory and skill names match.
- Validate YAML metadata and relative links.
- Review every referenced file and script.
- Test trigger and non-trigger requests.
- Test one realistic workflow in an isolated project.
- Check that it follows scope, permissions, and current local workflow.
- Record the commit or version that was evaluated.

## Candidate skills for our vault

We already have these complementary local procedures:
- **roblox-sauce**: vault-grounded Roblox work and durable write-back.
- **roblox-build-and-model**: Studio/Blender production assets and environments.
- **roblox-build-polished-structures**: polished Part-based architecture.
- **success-formula**: chart-informed, solo-first game concept and production decisions.

Before adding another skill, ask which demonstrated task is still not routed or lacks an operational playbook. A future skill could be warranted for release operations, performance triage, or creation of assets, but only if it has a unique job and a successful trial.

## References

- Agent Skills specification: https://agentskills.io/specification
- OpenGameEval: https://github.com/Roblox/open-game-eval
- Codex skill-creator: C:\Users\Eriol\.codex\skills\.system\skill-creator\SKILL.md
- Current local skill catalog: see [[Agent Skills and Roblox Workflow]].
