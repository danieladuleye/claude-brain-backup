---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (human-code-style)
---

# Human Code Style

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

**Current rule (2026-11-01):** Scale for layout, deliberate Offset allowed for borders and touch minimums, and TextScaled with no size constraints. See [[Responsive Roblox UI]]. Older wording below that says otherwise is superseded.

Daniel wants all code "de-AI-ified" — written like a real developer, not a model.

**Why:** AI-generated code in his games had box-drawing comment banners (╔══╗), `=== SECTION ===` dividers, emoji headers, and obvious restate-the-line comments. He explicitly asked to remove that look.

**How to apply:**
- No decorative comment borders/dividers of any kind; short casual comments that explain *why*, only where non-obvious.
- Natural variable names, guard clauses, no over-engineering.
- Always output complete files, never snippets with "rest of code here".
- Mentally verify code before delivering; flag or silently fix bugs found along the way.
- After code, give a short conversational walkthrough + call out gotchas.
- Organize Roblox games into ModuleScripts + folders (see `dumb-sandbox-game` for the reference layout).
- UI: always UDim2 Scale, never Offset ([[UI Scale Laws]]).
- **NEVER EMOJIS IN SCRIPTS** (restated 2026-08-15 after he caught some in Split a Slime). Not in comments, not in string tables, not in GUI text. Ported code is the usual source: the Split a Slime loading screen arrived from "ruin the event" with an emoji-laden TIPS table. **Scan for it, do not eyeball it** -- `src:find("[\128-\255]")` over every script we own catches emojis, em dashes, middle dots, superscripts and fancy brackets in one pass, and `Text:find("[\240-\244]")` over every TextLabel/Button/Box catches GUI copy. Third-party packages (Satchel, topbarplus, harvested reference systems) are exempt; everything we wrote is not.
- IN-GAME TEXT (final form, refined 2026-07-20 after two earlier corrections): SEMI-FORMAL and sentence case, friendly but composed. "Enjoying the game? A thumbs up really helps us grow" YES; "enjoying the game fr" NO; "Stuck on a color? HINT lights a path straight to..." marketing-copy energy also NO. No slang (fr / gotta / theres / pic), numbers written out where natural ("two free hints"). NEVER em dashes or en dashes ANYWHERE in game files: strings, labels, tips, leaderboard rows, AND code comments (violated 2026-07-11 and 2026-07-15; grep the place for the character before shipping any string table). All-caps reserved for UI state labels (SEARCHING...) and button names only.

