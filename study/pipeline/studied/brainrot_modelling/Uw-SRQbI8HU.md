STUDIED 2026-12-14
# Cut Claude token usage 94.6%: 1-hr cache rule, `/clear`, `/rewind`, and Haiku `Explore`
14:31 (871s) long, 30 fps. Updated token-efficiency playbook auditing 30 days of Claude Code JSONL logs and recent Anthropic caching/effort mechanics.

## What the frames show
- **1:49–4:32 (Default `Medium` effort + Interview-first planning):** shows `Medium` effort settings (`1:49.0`) matching `Max` quality on fitness-app benchmarks (`22m vs 79m`) once given an interview-first brief (`4:32.7`: `"Interview me about this first... turn answers into a plan"`).
- **5:54–9:32 (`/context`, `/rewind`, `Concise`, & 1-hr cache cliff):** inspects `/context` overhead from loaded skills/MCPs (`5:54.5`), demonstrates **`/rewind` (`Esc+Esc`)** (`7:16.3`) to undo bad turns cleanly, switches `/config -> Output Style -> Concise` (`9:05.4` cutting output tokens without extra skill bloat), and highlights the **60-minute prompt-cache expiry** (`9:32.7`) where returning after >1 hour triggers a ~20x cache-rebuild penalty (`~290k` tokens for `"keep going"`).
- **10:27 (Usage audit & Haiku `Explore`):** runs `/usage` (`10:27.3`) to catch >10% context/cache leaks and overrides the built-in `Explore` subagent with Haiku (`~90%` savings on codebase reads).

## Technique (my words)
1. **Never walk away for >1 hour mid-heavy-thread; finish or `/compact` BEFORE a break (and run `/loop` in fresh sessions):** avoids cache misses that re-bill full conversation history at 20x cost.
2. **Use `/clear` between unrelated tasks and `/rewind` (`Esc+Esc`) instead of arguing with a bad branch:** strips dead context before quadratic bloat builds up.
3. **Keep default effort at `Medium`, front-load ambiguity with a quick spec interview, turn off idle skills/MCPs, and delegate codebase search to fast cheap models (Haiku).**

## What I take / fix
- Directly sharpens how we drive subagents/workflows: give clear upfront constraints, route search/exploration to `flash`/`flash_lite` when trivial, and keep unrelated jobs in separate sessions.
