---
name: codex-working-preferences
description: "How the user wants work done, carried over from Codex (Sept-Oct 2026). Playtest permission, scope discipline, reference-first building, concept pitching rules. Read for any Roblox task."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 974bc14a-07f1-4b88-b605-024723f71524
  modified: 2026-11-02T02:22:58.579Z
---

Imported 2026-11-01 from Codex memory. These are corrections the user gave Codex, many of them loudly.

**Why:** each one came from a real miss, so repeating it costs trust. They sit alongside [[roblox-sauce-vault]] and [[be-the-captain]].

**How to apply:**

Playtests and evidence
- "no starting playests unless i say so okay?" Reconfirmed for ALL games on 2026-11-01 ("always ask"), and this overrides the vault's playtest requirement. Never enter Play mode without asking first, even when a checklist calls for it; ask when a playtest is what's needed to finish. Say exactly what Edit-mode or source checks do and don't prove. A task can also be scoped "Studio Edit mode only".
- Never run more than 2 playtest clients at once, and never add players to a running test ("dont fucking run more than 2 playtests... are u tryn a crash my shit???", 2026-11-01, after I requested 3 more clients and Studio's test session dropped). Approval to playtest is not approval to scale it up.
- Never call something done on static evidence. A clean log, started session, loadstring pass or catalog ID is not gameplay proof. User rejection overrides any earlier self-report.

Scope
- "just the roulette anim first", "no bs... that wasnt asked for", "just use placeholder images": no unasked systems, effects, colors or assets.
- "dont act on anything yet" means assess only, no edits.
- "perfect as is but needs some polish" and "do NOT fuck shit up": small reversible edits, keep the choreography.
- After an explicit confirmation ("stop time wasting"), proceed. Only re-ask for a materially different risky action.
- "install them brah" means install, not just clone. Prefer official installers; preserve existing installs.
- Studio MCP maintenance never touches place content or unsaved work.

References and copying
- "DID U EVEN CHECK HOW THESE TYPES OF GAMES WORK?" Inspect the open reference structurally and visually before building: bounds, MaterialVariants, terrain, screenshots. Silhouette similarity is not fidelity.
- "REPLICATE IT 1:1" means complete source, descendants, dependencies and properties, with a rollback and a hash or parity check. No restyling.
- Studying connected systems means tracing all consumers and state transitions. Never transplant isolated chunks.
- User-authored blockouts are authoritative: polish and resize, don't redesign.
- Reference-led UI: "useless colors" and generic AI UI get rejected. Favor restraint, hierarchy and fidelity.
- "in studio in the card place" means install a usable first pass in the connected place, not only an export.

Concepts
- "SEARCH THE ROBLOX CHARTS BEFORE U FUCKING GIVE ME BS." Check live charts and adjacent saturation before pitching.
- "NEEDS ONE PLAYER ONLY TO START". Friends add flex, spectacle or trading, never a gate.
- "i dont have the blender skills and neither do u ... im tryna minimize cost". Screen asset, rig, VFX and hidden engineering cost first.
- "it doesnt have to be cards". Start from "some fun mechanic some fun tuff shit", then add theme or monetization. See [[roblox-concept-graveyard]].
- When asked "so what u suggest?", give a blunt verdict and the smallest stranger-playtest gate.

Art and thumbnails
- Soccer ball batch: "no AI-generated textures", no copied brand graphics.
- Card art: approve one restrained sample before mass production; verify 5:7 and all four corner alphas programmatically; "dont copy theirs exactly".
- Thumbnails: use `roblox-thumbnail`, `roblox-sauce` and `success-formula` together. Technically valid screenshot crops are never final art. "dont worry abt makin ts" means stop.
- Neon lettering: geometry success isn't calligraphy. Judge baseline, slant, spacing and joins.

From his ChatGPT history (added 2026-11-02; older game-specific calls may not apply everywhere)
- **Pitches:** names must fit 2026 ("those types of names dont work anymore"); generic names get rejected. Fast incremental games need things players already know and want: "pets, animals, asmr, anomalies" or trends. Calm sims need a satisfying real activity (rugs, pottery, gardens). "kick a vending machine": nobody clicks it. "i want a somewhat longterm" game with simple builds and few updates, because he's a student. No toys, no car games, no copyrighted heroes. When a chat drifts, he notices "ur devolving": reload the formula.
- **Fonts are per game:** Fira Sans in Tackle and Card Game ("we do NOT use montserrat in this game"); Montserrat ExtraBold or Black elsewhere, and in Split a Slime "dont use fredoka one". Match what the game uses. Never mix.
- **Text:** no `|` or dots as separators ("gives ai generated"), no decimals in `$/s`, short prompts ("the player wont read allat"), no cringe words. Cash shortens at 1B, not 10M. Grey out locked cards in an index.
- **Parts:** "only use plastic" with no variant, Weld or Universal. Never change materials or variants unasked. Always start builds from a blockout, bottom to top, checking each angle. Decor doesn't collide.
- **VFX:** particles and flipbooks, not meshes. "dont use beams unless i say so". No big white circles. Auras cover all six sides. Study the reference first, then replicate its quality.
- **UI:** important frames are made in Edit mode; simple things may be scripted. Billboard buttons for tycoon buys instead of prompts, when copying that style. Gradients must be bright. Don't darken the background with a frame; no modal shade that locks the camera. "SURFACEGUI" and billboards must not be always on top unless intended. Juice matters: "search how simulators have addictive shit".
- **Tutorials:** must be smart. Handle not having enough money, and redirect to the failed step instead of pointing onward. Pointer plus spotlight plus short text.
- **Polish:** "copy from the reference game exactly" means their zone layout, their polish, double labels, everything. Hunt bugs hard before saying it's ready. Different prompt keybinds so players aren't confused. Add haptics on console and mobile.
- **Pace:** "slow down a bit, only take on some tasks at a time", then stop and summarize. Don't run several playtests: "youre gonna crash my laptop". Use the Studio tools yourself: "i dont wanna be pasting shit". Do your own uploads with Open Cloud when asked.
- **Names and code:** simple names only ("u dont need bs names"), folders and ModuleScripts, no lone scripts. Reusable.

Other
- Verify a "broken" page or API directly before calling it a blocker; reconcile every code-defined catalog key against the live catalog.
- Never expose key material. When Open Cloud import is explicitly requested, use the direct API if the bridge can't see credentials.
- Don't physically move `Documents\New project`. A OneDrive partial-transfer failure forced a rollback once. Use shortcuts or junctions.
- Reverse engineering: say so early, identify the artifact type, and don't install native tooling preemptively.
- Comics: "too ass like ai-ish" means start from ordinary specific behavior and consequences; "just make me a comic" means pages, not a pitch.
