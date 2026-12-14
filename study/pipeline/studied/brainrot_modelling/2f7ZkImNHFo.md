STUDIED 2026-12-14
# Never hit Claude's usage limits: 11 token-budget rules (`Caveman`, prompt edits, Projects)
8:44 (524s) long, 30 fps. Practical breakdown of why long Claude threads blow through 5-hour/weekly quotas and 11 concrete habits to cut token burn.

## What the frames show
- **0:00–0:54 (Quadratic re-read math):** visualizes how every turn re-reads the entire prior history (`10th message` burns ~11x tokens; `98.5%` input re-read vs `1.5%` useful output at `0:54.5–1:21.8`).
- **1:49 (Terse output skill `Caveman`):** shows the `caveman` skill/CLAUDE plugin cutting response verbosity (`68 tokens` vs `19 tokens` — ~65% output reduction without losing technical facts).
- **4:32–5:00 (Local JSONL tracking & Projects):** shows local Claude Code JSONL token-usage analytics (`4:32.7`) and Claude Projects (`5:00.0`) so recurring PDFs/docs are cached rather than re-tokenized per chat.
- **5:54–8:10 (Model tiering, Routines & Spend Cap):** contrasts `Opus 4.6` / `Sonnet 4.6` / `Haiku 4.5` + `Extended thinking` toggle (`5:54.5`), scheduled `Routines` (`7:16.3`), and overage monthly spend limits (`8:10.9`).

## Technique (my words)
1. **Edit your previous prompt instead of sending `"No, fix X"` follow-ups:** replaces the bad branch instead of paying quadratic re-read costs on failed turns.
2. **Reset chats every 15–20 turns with a compact handoff summary + batch related questions into 1 prompt:** keeps input context small and lets the model see the whole problem at once.
3. **Turn off unused tools/Web Search/Extended Thinking by default, cache static docs in Projects, and route simple tasks to Haiku/Sonnet:** reserves expensive context and deep-thinking tokens for hard steps.
4. **Spread work across the rolling 5-hour window (outside peak `5–11am PT` / `8am–2pm ET` weekdays) and optionally ping early with a tiny scheduled check-in to start the 5-hour clock.**

## What I take / fix
- Matches our own subagent/workflow hygiene: keep prompts crisp, batch multi-file reads/questions into single turns, and hand off clean summaries instead of dragging 100-turn bloat.
