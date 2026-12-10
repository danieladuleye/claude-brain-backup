---
tags: [roblox, research-inbox, workflow, blender, ui, tooling]
status: unverified - community and vendor sources, nothing installed or tested
reviewed: 2026-11-05
---

# Workflow scan: Blender, UI and shipping

A quick sweep done during the overnight idea round. None of these tools are installed. Check the license, version and price before adopting any of them.

## Lane research (tested, works)

`Research Libraries/Roblox_Chart_Snapshot_2026-11-05/tools` holds the scripts I used. Run them with `py -3 -I`.
- `charts.py` pulls 8 chart surfaces from `apis.roblox.com/explore-api/v1/get-sort-content` (top-trending, up-and-coming, top-playing-now, top-earning, top-revisited, top-rated, fun-with-friends, top-paid-access), with paging. The `top-earning` sort returned 377 rows.
- `meta.py` adds created, updated, visits and description from `games.roblox.com/v1/games?universeIds=` in batches of 50. It gets rate-limited (429) after a few batches, so it retries with a sleep.
- `sat.py "noun" ...` counts titled games, titled games under 90 days old, and their summed CCU from native search (`apis.roblox.com/search-api/omni-search`).
- `dist.py noun ...` gives the share of titled games at 500+ and 2k+ CCU across five query variants. It's the quickest "do reskins in this fanbase get played" check.
- On Windows, set `PYTHONIOENCODING=utf-8` and open the JSON as UTF-8, or the emoji in game titles crash the script.

## Blender (community and vendor sources)

- [Tintline 2.2](https://www.blendernation.com/2026/10/28/tintline-2-2-adds-one-click-auto-shade-for-low-poly-colour-atlases/) (Oct 2026): pick a swatch, assign it to faces, and the whole model shares one atlas texture. Auto-shade gives each part its own tone with darker edges. That's the same idea as our hand-rolled lit/shade swatch atlas from the gold bar and mine props, so it could replace that script.
- [Atlas Pro](https://superhivemarket.com/products/atlas-pro?search_id=50502524) ($9.99): collapses materials into a 4 to 32 colour palette image and snaps each face's UVs onto its colour.
- Community advice that matches what we found: 256 or 512 textures are enough, one atlas per kit cuts draw calls, and 1 Blender unit = 1 stud. Verify against Creator Docs.

## UI

- Figma to Studio importers exist: [UILint v2](https://devforum.roblox.com/t/plugin-uilint-v2-import-figma-ui-into-roblox-studio/4765869), [roimport](https://devforum.roblox.com/t/free-figma-to-roblox-plugin-roimport/4731967) and [Bloxig](https://bloxig.onrender.com/). DevForum users say [fixing imported UI takes longer than designing it](https://devforum.roblox.com/t/importing-ui-from-figma-sucks/3381689). Our own Figma bridge and `export_roblox` path is already covered in [[2026-11-04 - Figma bridge reference matching and Roblox export]].
- Simulator juice, from older DevForum threads: use Back or Elastic easing for scale pops rather than Bounce; press down and return on click; debounce clicks; drive every button from one script instead of one LocalScript each; clone a template label for number pops and clean it up with `Debris:AddItem`. Sources: [bounce](https://devforum.roblox.com/t/adding-bounce-animations-to-ui/205970), [fluidity](https://devforum.roblox.com/t/how-do-i-achieve-this-button-fluidity/2274415), [simulator effects](https://devforum.roblox.com/t/simulator-ui-effects/532462).

## Shipping in a week

- [Tomdacat AI Build Week](https://devforum.roblox.com/t/tomdacat-ai-build-week-%E2%80%94-solo-roblox-game-jam-sponsored-by-pollinations/4940047) is a solo 7-day jam with AI allowed. Its rules match our plan: planning and setup happen before kickoff, and borrowed assets get disclosed.
- From a [DevForum workflow thread](https://devforum.roblox.com/t/speeding-up-workflows-advice/4047937): reuse your own DataStore and backend modules between games. Module Vault already does this.

## Not found

No developer postmortem for Animal Hospital (Anomaly). Only third-party guides, and their numbers conflict.

Related: [[2026-11-05 - Overnight idea round - three pitches]].
