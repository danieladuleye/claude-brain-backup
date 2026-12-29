---
tags:
  - roblox
  - skills
  - tweet-study
  - monetization
  - clean-room
status: processed
date: 2026-12-29
---

# 2026-12-29 — New Roblox Skills (`roblox-place-overhaul`, `roblox-clean-room-study`) & Tweet Teardowns

## Summary
Built and TDD-verified two new cross-runtime Roblox skills (`~/.agents/skills`, `~/.claude/skills`, `~/.codex/skills`, backed up in `claude-skills-backup` and `claude-brain-backup/skills/`):

1. **`roblox-place-overhaul`**: Legitimate overhaul, foreign asset ownership audit (`scripts/audit_place.luau`), and 2-round automated Critic Gate (`scripts/critic_pass.luau`) for owned places, bought templates, and uncopylocked kits. Hard-stops on `saveinstance()` rips.
2. **`roblox-clean-room-study`**: Live-play + **1-fps frame-by-frame capture** (`scripts/extract_frames.py` in `live`, `video`, and `crop` modes) + mandatory complete UI walk + zero-login public Roblox API badge-funnel & GamePass intel (`scripts/fetch_roblox_intel.py`) + online playthrough/clip mining -> 6-part Clean-Room Dossier & `success-formula` vertical slice.

## Source Tweets Archived
Full summaries, untruncated top replies, and all 4 contact sheets live in `research/skill_origins_2026-12-29/`:
- **`@makeitour` (`/make-it-ours`, `2136899014821834797`)**: `672.5k` views, `1,476` bookmarks (`1.95` bm/like). Video revealed `Server: missing` (`saveinstance()` client dump risk flagged by IP lawyer `@AdamStarrLawyer`). Extracted only the legitimate engineering pieces (asset ownership scan, 2-round Critic QA, seconds-to-fun audit) into clean-room / owned-place workflows.
- **`@okkdiv` (Monetization Psychology, `2137152513333768668`)**: `93.2k` views, `598` bookmarks (`0.29` bm/like). Key Roblox plays worth keeping: server-wide boost trials + public buyer shoutouts (`@Wishtap_`), milestone-gated exclusivity (`@kashtheking_x` / *SCP Roleplay*), post-win cheap starter packs (`@Teh1Person0`), daily free claim inside the Shop (`@Annanasyk1`), and visible social flex (`@mm_hypergames`). Rejected rigged RNG and hostage-reward dark patterns.
