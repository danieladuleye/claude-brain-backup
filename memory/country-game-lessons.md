---
name: country-game-lessons
description: What building Start Your Own Country taught, 24 December 2026 - workflow, engine traps, taste, release; full version in the private repo
metadata:
  type: project
---
The full memory is private: repo `start-your-own-country`, `docs/MEMORY.md`, with a complete copy of the place in `backup/`. See also [[country-game-asset-plan]] and [[start-your-own-country]].

**Workflow**
- The place saved on Roblox is where the work happens, a local file is only the backup.
- Check who is playing before touching Studio. No playtest unless told.
- Passing tests don't show looks, feel or overlapping windows. Say what wasn't seen in a run.
- Two or three helpers at once at most.
- Switch things off behind one file of release switches instead of deleting them.

**Engine**
- PreloadAsync: give it instances, plain strings count as images. Unused particle pictures get dropped after about half a minute.
- Set Texture.ZIndex before parenting. A script has at most 200 local variables.
- Studio raises Lighting.Brightness when it opens a place file built outside of it.
- Tests on GitHub's computers need wide time limits and no paths outside the repo.
- A painting tool counts as free-form user creation in Roblox's content questionnaire.

**Design**
- Too many systems are a bigger risk than too few. The first ten minutes come first.
- Building games last through friends, visits and own long goals. They stay smaller than roleplay games.
- Start with modest prices and raise them only with sales numbers. A longer boost never costs less than a shorter one.
