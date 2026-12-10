---
name: roblox-sauce-vault
description: The Roblox Sauce Obsidian vault is the binding rulebook for all Roblox dev unless the user explicitly overrides it; anything new found in research gets written back to it.
metadata:
  node_type: memory
  type: feedback
  originSessionId: 974bc14a-07f1-4b88-b605-024723f71524
  modified: 2026-11-01T01:43:40.943Z
---

The Roblox Sauce vault at `C:\Users\Eriol\Documents\Assets\Roblox Sauce` is the rulebook for ALL Roblox development. Follow every rule in it unless the user explicitly gives a different set. Invoke the `roblox-sauce` skill on every Roblox dev request. Obsidian's config still lists a dead path under `Desktop\Roblox Dev Stuff`; ignore it.

**Why:** Stated 2026-11-01 when the user moved to Claude full-time from two ChatGPT Plus accounts: "follow every rule in there unless i explicitly give u a diff set", and "any new thing u find during research for development, always add it back to the vault".

**How to apply:**
- Precedence: the user's current explicit instruction, then the vault, then older memory. Where memory disagrees with the vault, the vault wins and the conflict gets flagged. Known conflict: [[ui-scale-only]] says never Offset, while the vault's Responsive Roblox UI note says Scale for layout with deliberate Offset for borders and touch-target minimums.
- Memory holds what the vault doesn't: per-game state and hard-won engine laws such as [[lua-scope-and-rename-law]]. Keep using those where the vault is silent.
- 29 general Roblox notes (28 copied memories plus one extract of the Handle and camera handoff laws) were added to `Markdown/28 - Field-Tested Laws` on 2026-11-01. When a law changes, update both copies. Per-game state stays in memory only.
- Write-back: verified findings go in the best existing note with date and evidence. Unverified finds go in `Markdown/90 - Research Inbox`, labelled. Search for overlap first. No credentials, no chat recap.
- The vault itself says not to load the whole thing per task: route through START HERE, Topic Map and a context pack, then the focused note. Libraries under `Research Libraries/` are on-demand reference with labelled evidence limits; store-page and chart data are dated snapshots, not proof.
- Evidence labels stay separate: source review, edit-mode inspection, playtest, multiplayer/device, live. Never report one as another. No publishing, spending or live changes without being asked.
- Game-design calls end with explicit EXPLODE / LAST / EARN verdicts and a solo-start check ([[success-formula]]).
- The user goes by Daniel (confirmed 2026-11-01). Eriol is the Windows username and appears in older memories.
- Codex history is on this laptop: `.codex\memories\MEMORY.md` (217KB), `.codex\memories\rollout_summaries`, `.codex\memories_v2`, 307 session files. Distilled on 2026-11-01 into [[codex-working-preferences]], [[tackle-soccer-stars]], [[soccer-card-shop]], [[neon-sign-game]], [[roblox-concept-graveyard]] and [[non-roblox-projects]]. Go back to the originals when a project needs more detail. They're read-only sources, and the raw sessions were not reviewed.
