STUDIED 2026-12-14
# AI-driven Roblox game loop iteration (`Skip Cast`): trending gap -> power bar -> anime cast -> silhouette reveal
8:47 (527.2s) long, 60 fps. Devlog using Claude + `ForgeUI` to research a trending `80M`-visit stone-skipping mechanic and fuse it into a fishing luck-multiplier game (`Skip Cast`).

## What the frames show
- **0:00–2:14 (Market research + broken v1 -> asset polish):** combines trending `80M`-visit stone-skipping with fishing (`further skip = higher cast luck`), tests broken v1 (spam-clickable practice bay, backwards-swimming fish), and shows polished shop UI + `Meadow Minnow` rarity popup (`0:00.0`, `2:14.3`).
- **4:28–6:42 (Interactive timing bar, anime cast, & rarity reveal):** replaces passive waiting with a **`CLICK IN THE GREEN!` timed power bar** (`4:28.6`), upgrades cast animations (`koi leap`, `dice multiplier` `3.5x–1.1k` luck, fish silhouette teasing before reveal), and expands pond progression + `Coral Lagoon` zone (`6:42.9`).

## Technique (my words)
1. **Fuse two proven dopamine hooks (`Skill-timing stone skip -> Luck multiplier` + `Fishing RNG rarity reveal`):** turns waiting-by-a-pond into an active 3-second skill shot where distance directly scales rarity odds.
2. **Tease catches with an underwater fish silhouette + luck dice smash before revealing the rarity card:** stretches anticipation right before loot resolution.
3. **Playtest ruthlessly for exploits (`spam click` in practice pond, `fish swimming backwards`) before adding zone content.**

## What I take / fix
- **Timed power-bar skill input -> multiplier -> silhouette tease -> rarity card** is a super clean loop pattern for simulator minigames/eggs/fishing.
- Note the tutorial pitfall: keep world UI / upgrade boards readable and uncluttered (`04:28` clean bottom bar + top banner).
