---
name: country-game-asset-plan
description: The toy models for Start Your Own Country - approved style, where the kit, list and progress live, and how they get built and checked
metadata:
  type: project
---

On 2026-12-21 Daniel said the toy cottage "looks good", then: "ur making multiple models, tons as a matter of fact, even cars... go all out". The cottage is the style standard for every model. Later that day: "just make tons of good shit", "complete ur list", and flags need bones so they can wave.

**Where everything is:** private repo `roblox-projects-vault`, `Working Repositories/start-your-own-country/models/`. Start with `PROGRESS.md`, then `BRIEF.md`, `KIT.md` (every shared part), `MODELS.md` (about 150 models, (R) = release), `STATUS.md` (what exists), `LESSONS.md`. `bash push.sh "message"` updates and pushes it all.

**What made the texture pass:** the first sheet (soft gradients, glows, noise, random tile colours) was called AI-looking. The one that passed uses two or three flat tones per material, crisp edges, one shadow strip under anything raised, and a few marks placed on purpose.

**Why:** "ur textures shouldnt look ai generated they should look human made and not bullshit... dont overdo shit just okay." About the first cars: "i see some rough edges... tear them down aggressively".

**How to apply:**
- No gradients, bloom, noise or random variation. Few triangles, hard edges, white raised frames, glass as its own part so it can glow.
- Colour by kind: warm homes, blue jobs, pink fun, green army.
- Build two or three models at a time, then let somebody who didn't build them tear them down. Nine builders at once burn a 5-hour limit in 14 minutes.
- Flags: two chains of six bones, colour under a see-through picture, `FlagController.luau` moves them. No real country's flag.
- Uploads to Roblox are permanent, ask first.

Related: [[toy-style-mini-city-tycoon]], [[start-your-own-country]], [[blender-no-default-slop]], [[backup-everything-to-github]].
