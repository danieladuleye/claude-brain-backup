# Research Backlog

## Active research

- [ ] Build a reusable Studio benchmark place with starting-state fixtures and observable acceptance cases; compare it with Roblox Open Game Eval and MCP playtest capabilities.
- [ ] Turn the official gameplay scripting curriculum into project-specific safe patterns for round state, hit detection, replication, and empty-server gameplay.
- [ ] Audit the current modular Audio API against our actual target places before recommending migration away from legacy Sound objects.
- [ ] Add a dated teardown case study from a current top chart experience, recording player flows and labeling visible facts separately from analytics.
- [ ] Finish a Roblox-wide acceptance/evaluation suite that samples scripting, UI, building, persistence, and visual regressions without falsely passing source-only checks.

- [ ] Complete a source, installer, CI, and isolated-trial audit of the reviewed community Roblox skill packs before recommending installation. Review `MSayib/roblox-dev-skill` and `EL4CTEO/roblox-skills` at pinned commits; do not run installers from an untrusted checkout.
- [ ] Compare current Roblox test runners and decide whether a maintained TestEZ fork or another runner fits our Studio-first workflow; TestEZ upstream is archived.
- [ ] Audit ProfileStore releases, issues, session-locking semantics, and migration paths before recommending live adoption.
- [ ] Verify licensing and maintenance for packages with unclear repository metadata, including TopbarPlus; check current Creator Store terms for assets.
- [ ] Build an IAS (Input, Accessibility, and Safe-Area) reference with current Roblox docs and device checks.
- [ ] Add animation and Blender/mesh import walkthroughs using current official docs and timestamped video lessons.
- [ ] Add mobile, console, VR, controller-focus, safe-area, and cross-device UI QA recipes.
- [ ] Add multiplayer persistence failure drills: retries, session locks, shutdown, duplicate receipts, version migrations, and rollback evidence.
- [ ] Add a source-backed tutorial index for VFX, animation, Blender, lighting, audio, networking, pathfinding, and UI.
- [ ] Capture verified case studies from our own shipped or playtested Roblox projects; distinguish observed evidence from hypotheses.
- [ ] Review official Studio MCP and Open Cloud changes as they evolve, recording dates and capability limits.

## Priority 1 foundations

- [ ] Deep research: Luau strict typing, modular patterns, connection cleanup, and runtime profiling.
- [ ] Deep research: current UI constraints, safe areas, controller focus, CanvasGroup behavior, and modal camera ownership.
- [ ] Deep research: secure purchase receipts, session locking, retry/versioning, and DataStore error handling.
- [ ] Collect current Roblox Creator Hub documents for animation, VFX, Blender mesh import, and current lighting APIs.
- [ ] Compare production pathfinding approaches and NPC cost on target mobile hardware.

## Priority 2 practice library

- [ ] Build a source-vetted Blender R15 pipeline with real, timestamped tutorials.
- [ ] Add examples for gameplay loops, balancing, and analytics without making ungrounded retention claims.
- [ ] Add source-backed tutorials and visual references with license review.
- [ ] Add specific testable implementation recipes: modal manager, pack opening, placement, and odometer UI.
- [ ] Deep dive networking, exploit defenses, camera/input, audio, collision, and physics.
- [ ] Create per-domain maps of content and audit their links.

## Validation and maintenance

- [ ] Recheck current APIs, dated citations, broken links, duplicate coverage, and source-index completeness after each research batch.
- [ ] Schedule a quarterly freshness pass for fast-changing docs, packages, skill repositories, and Studio tooling.

## Completed research and vault additions

- [x] Added an autonomous Roblox operator contract with user-specific scope, live-place, scripting, UI, art, design, verification, and writeback completion bars.
- [x] Added professional experience teardown and evidence-driven iteration method with current Creator Hub analytics and onboarding sources.
- [x] Added UI art-direction and interaction-state rubric, environment-art production pipeline, and debugging/incident workflow.
- [x] Added animation, VFX, and audio production loop, including project-specific mutation-aura constraints and current modular-audio docs.
- [x] Added official Studio AI workflow, environmental-art, gameplay-scripting, and UI-design curricula to the learning map.
- [x] Updated the globally used roblox-sauce skill to route future sessions through the autonomous operator system and domain-specific notes.

- [x] Reviewed the supplied Check-UI Clean Roblox repository and recorded its source-grounded findings in [[Markdown/07 - UI UX/Check-UI Clean Roblox Review]].
- [x] Expanded the toolkit catalog, verified source index, AI development playbook, agent skill workflow, and Roblox Sauce skill vault map.
- [x] Reviewed free Roblox AI skill repositories and recorded pinned source revisions, license signals, installer/CI observations, and adoption gaps in [[Markdown/25 - AI Development Playbooks/Free Roblox AI Skills Field Review]].
- [x] Added guidance for reusable agent-skill design, Studio MCP safety, API freshness, source-of-truth choices, test layers, dependency review, task briefs, and feature delivery.
- [x] Mapped larger cross-industry agent skill ecosystems and reusable workflow ideas in [[Markdown/25 - AI Development Playbooks/Large Agent Skill Ecosystems and Workflows]].
- [x] Added free learning channels as discovery sources with an official-docs-first calibration rule in [[Markdown/26 - Tutorials & References/Free Roblox Workflow Learning Path]].
- [x] Added AI workflow, asset production, and release/LiveOps context packs and linked them from [[Markdown/00 - Vault Navigation/START HERE]].
- [x] Scanned vault wiki-links after the expansion and corrected the known broken skill-name link.
