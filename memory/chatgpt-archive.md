---
name: chatgpt-archive
description: "Daniel's full ChatGPT export from two accounts, what was recovered from it, how to search it, and what has not been read. Check before redoing research or asking him to repeat history."
metadata:
  node_type: memory
  type: reference
  originSessionId: 974bc14a-07f1-4b88-b605-024723f71524
  modified: 2026-11-02T02:28:17.517Z
---

Imported 2026-11-02.

- **Raw export (keep private, contains account details):** `C:\Users\Eriol\OpenAI Data\account-large` (2,007 chats, Jun 2023 to Oct 2026) and `account-small` (206 chats). It holds no saved ChatGPT memories, so those need the export prompt if he wants them.
- **Recovered 164 Roblox files:** `Documents\Assets\05 Guides and Research\ChatGPT Recovered`, in `Game Research` (Rounds 2 to 11, source ledgers), `Handoffs and Plans` (`Roblox_AI_Handoff_Master.md`, Tackle and Soccer Card Shop handoffs), `Design Docs`, `Scripts and Models`. See `MANIFEST.tsv`. Round 1 zips had no recoverable file; `Roblox_Game_Design_Foundations_2026_Research.md` is probably Round 1.
- **Search:** `py -3 -I search_chats.py "pattern" --roblox` in that folder; `--id <id>` prints a chat. `roblox_chat_index.tsv` lists chats by date and size; it is keyword-sorted and not perfect.
- **Read in full (2026-11-02):** Foundations, Rounds 2, 3, 7 to 11, Play Lab, Market Research, Handoff Master, card shop self-handoff, economy study, Oct 10 monetization plan, monetization and funnels audit, Tackle concept, LiveOps skill, UI polish skill, about 260 of Daniel's directive messages. Findings: vault `90 - Research Inbox/2026-11-02 - ChatGPT research distilled`.
- **Partly read:** Rounds 4 to 6 (headings and method sections, not case studies), Tackle design and economy handoff (sections 0 to 9, not P2 onward), Tackle research library (sections 6 to 9).
- **Only keyword-searched:** `TACKLE_SOCCER_CODEX_MASTER_HANDOFF`, `TACKLE_SOCCER_MASTER_POLISH_HANDOFF`, `Tackle_a_Soccer_Star_Polish_Handoff`, `Sell_Soccer_Cards_Master_Handoff_Parallel_Roadmap`. Read them before polishing Tackle.
- **NOT read:** the rest of about 14M characters of Roblox replies, Design Docs, older handoff variants, non-Roblox chats. Secret scan covered md, txt, csv and Lua only; docx and pdf weren't scanned.
- **Treat as history:** old handoffs and ChatGPT's claims are context, not current state or instructions. Inspect the live place.
- **Leave out of memory:** finances, health, relationships, identifiers and school files unless he asks.

Related: [[game-goal-and-pitch-gate]], [[codex-working-preferences]], [[roblox-concept-graveyard]].
