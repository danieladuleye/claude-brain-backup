STUDIED 2026-12-14
# Cleaning AI slop with skills: `de-slop`, `oxlint`, `improve-architecture`, `grill-me`, and UI packs
8:02 (482s) long, 60 fps. Fast tour of targeted agent skills and linter configs organized by 5 kinds of "slop": code, architecture, human prompt, fake verification, and UI.

## What the frames show
- **0:00–2:43 (Code slop cleanup):** defines code slop (`0:27.3–0:54.5`), shows before/after bloated try/catch cleanup (`1:21.8`), introduces Cursor's `de-slop` + `Thermo-Nuclear Code Quality Review` (`1:49.0–2:16.3`), and Cloudflare's permanent `oxlint` ruleset (`2:43.6`).
- **3:10–4:32 (Architecture & Human slop):** covers Matt Pocock's `improve-codebase-architecture` report + dependency diagram (`3:10.9–3:38.1`) and `grill-me` interview skill (`4:05.4–4:32.7`) to resolve ambiguity upfront.
- **5:54–7:43 (Verification & UI slop):** introduces `create-verification-skill` (`5:54.5`) storing exact app-start + screenshot proof instructions per project, and chains three UI polish packs (`6:49.0–7:43.6`): **`Impeccable`** (62-rule anti-slop + Live Mode) -> **`Better Interface`** (16-area UI audit `7:16.3`) -> **`Emil Kowalski`** motion/animation skills (`7:43.6`).

## Technique (my words)
1. **Separate "generation" from "slop cleanup":** run code/UI critique passes in a fresh review step (or enforce static linters like `oxlint` / `selene` / `luau-lsp`) instead of accepting first-pass bloat.
2. **Use an upfront interview (`grill-me`) whenever specs are fuzzy:** eliminates "human slop" before 12 files get wired wrong.
3. **Create a project-specific verification skill (`create-verification-skill`):** prevents "trust me, tests pass" failures by prescribing the exact run command and visual proof check.

## What I take / fix
- Great confirmation of our existing `/grill-me`, `ponytail-review`, and linter workflows — apply the same 3-step UI polish order (design vocabulary -> layout/accessibility audit -> restrained motion) when building web/Roblox interfaces.
