---
name: start-your-own-country
description: Giant-ruler country game Daniel approved on 2026-12-19; what is built in the place, the plot layout, and what is still unproven
metadata:
  type: project
---

Daniel said to build **Start Your Own Country!** on 2026-12-19 (place "New game idea", 95166932374498). The player is a normal-size avatar who is a giant next to 1.8 stud tall citizens. Normal third person camera, never isometric.

**Loop:** plant flag, boat brings a traveller, pick up, read passport, let in or throw back, pass a law everyone obeys, run over tax coins, stand on pads for huts, houses, towers, land, tax office, palace. Pickpockets get grabbed and thrown.

**Layout:** 6 islands in a ring, centres 260 studs from a small middle island, each reserves 144x144 (nine 48 stud tiles) from the start so growth never hits a neighbour. Unbought tiles are hidden by the server at runtime.

**Code:** server authoritative. Citizens and coins are Configuration instances in ReplicatedStorage.State.PlotN, clients draw them. Map, pads and UI are real editor instances. UI is cloned from Daniel's own frames; the untouched original is ServerStorage.UIReferences.SimulatorGui. Old scripts are parked in ServerStorage.OldStuff.

**State on 2026-12-19:** one whole round ran in Edit with a pretend player and fake remotes. NOT playtested: real prompts, TutorialKit arrow, saving, feel, frame rate. No shop, settings or products. Country name is always "<DisplayName> Land". Server size was still 60 and has to be 6.

**Why:** Daniel rejected isometric and asked how plots could grow without colliding; the giant scale is the answer to both.
**How to apply:** keep it blockout until the loop is approved in a playtest. See [[blockout-not-decoration]], [[edit-mode-parts-only]], [[roblox-concept-graveyard]].

**2026-12-19, later:** Daniel saw the blockout and called it "trash" and "mad ugly... not pleasant to the eye". Wants players free to build the country however they want, a merchant boat with stock, and island expansions later. "We need to get down the perfect game design first", so no more building until the design is agreed. Design v2 is proposed, not approved: free placement, build menu for basics, merchant boat for deals and rares, buy land on any edge. Buy pads and fixed spots are out. Code, map export and design are in the private repo roblox-projects-vault under Working Repositories/start-your-own-country.
**Lesson:** grey blockouts are for proving systems; show Daniel one good-looking corner before asking them to judge a whole map.

**2026-12-19, full design doc written** at Daniel's request ("full game design doc covering everything"): https://claude.ai/artifact/SbhBjXbQrheUuSGx2AAH86 . Daniel asked for a country level like the Clash of Clans town hall, and for buying citizens, troops and structures from a shop, from memory of a military game. The doc is a proposal until Daniel says yes; its last section lists the open decisions.
**How to apply:** edit that doc, don't start a new one. Daniel wants to settle the design together before anything is built.

**2026-12-21, fresh start:** Daniel had Antigravity work on the place for a bit; it made two systems Daniel likes (endless ocean, free placement with joining roads). Daniel then had Claude play Build an Island (34 min) and Mini City Tycoon (43 min, level 6). Raw log, clips and stills: `Documents\Reference_Gameplay_Study\Claude_2026-12-21\` (keep local).
**Main finding:** Mini City needs are decoration (all empty, income still grew). Ours must change tax and boats; that is the main opening.
**Loop now in the design doc (proposal, Daniel has not said yes yet):** needs, build, arrivals by boat, law, tax every 5 s times mood, one level bar filled by every purchase. 20 levels, 6 palace shapes, no timers, fixed prices, 5x5 land, Cash and Crowns, a shop window never opens on a mistake. Older notes above about tax coins and pads are out of date.
**Unproven:** pacing is only simulated (tools/sim3.mjs, level 20 at about 6 h). Army size question still open.

**2026-12-21, evening:** UI paused ("stop with the ui. just focus on blender"). The models are the main job, see [[country-game-asset-plan]]. Studio work comes after they're finished.
