---
tags: [roblox, studio, building, self-training, research]
---

# Studio Building (self-training, 2026-11-26)

Companion to `roblox-build-polished-structures`, `roblox-build-and-model` (esp. `measured-place-studies.md`), the memory file `roblox-building-doctrine`, and the vault notes in `08 - 3D Modeling`. Practice build: [[Practice Build Plan - Studio]].

Honesty flags: **[V]** = read on the page this session. **[C]** = community rule of thumb, no official number. **[?]** = unverified or from my own build logic, test in Studio. I did not find any 2026 YouTube tutorial that was better than the existing doctrine. The good "current" material is mostly the official Creator Hub docs and a handful of short tip videos. Don't expect big new secrets, expect sharper numbers.

## 0. What is NEW vs Daniel's doctrine

His doctrine already covers: build contract, large to small passes, 1 / 0.5 / 0.25 grid, 1-stud walls, roof pitches (45 default, 30-38 domestic), 34-38% CanCollide, one dominant colour 35-80%, gap probe, canonical-then-clone. Not repeated here. New or sharpened:

1. **Official modular kit numbers**: Roblox's own Modern City kit uses a 7.5-stud snap (and rotate 45), pieces are 7.5 min length and multiples of 7.5, pivot at the forward-most lower corner. Beyond the Dark used a 16-stud grid. [V] https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments and https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture
2. **Selecting several meshes averages their pivots** and breaks kit snapping. Move pieces one at a time, or group first. [V] same page.
3. **A 1-stud wide part moved 5 studs overlaps 0.5 each side** when the snap is not a divisor of the width. Pick snap = a divisor of every piece dimension. [V]
4. **Eave filler wedge** (new, from my own build, see section 6): a pitched roof sitting on a flat wall top leaves a triangular sliver; close it with a wedge whose slope matches the roof, not trim.
5. **Streaming facts for map shape**: StreamingMinRadius default 64, StreamingTargetRadius default 1024, keep a buffer between them; use `ModelStreamingBehavior = Improved`, Atomic only when children must arrive together. Small compact maps mostly dodge this. [V] https://create.roblox.com/docs/workspace/streaming
6. **Performance doc numbers**: example baseline target of <1,000 draw calls and <1,000,000 triangles (an example, not a platform law); a 1024 texture costs 4x the memory of a 512; most small images stay under 256; CastShadow off on small parts; Box CollisionFidelity for small anchored parts; "too many parts in one Model" triggers more cluster rebuilds. [V] https://create.roblox.com/docs/performance-optimization/design and /improve
7. **CSG hard limits**: result capped at 20,000 triangles, UVs are always box-mapped (stretching), keep operands, SmoothingAngle 30-70 for most results, wrap in pcall. [V] https://create.roblox.com/docs/parts/solid-modeling
8. **Practice-derived rule**: every prop on a shelf, a lived-in front step, and clustered props are cheap story. From tip videos (section 5).

## 1. Scale and proportion (stud numbers)

- Avatar: classic about 5 studs tall (a 2023 forum post says R15 5.125 high x 4 wide, no hat), humanoid proportions 6-6.5 studs. [V search result] https://create.roblox.com/docs/studio/avatar-settings and https://devforum.roblox.com/t/what-should-be-the-ideal-door-size/2200910 (the latter returned 403 to me, figures came from the search snippet, so **[C]**).
- Doors: builders quote 7.5-8 high x 5-6 wide, or 10 x 5 to be safe. [C] Daniel's accepted house uses 7 x 10.7 min. For compact cartoony builds I use **6 wide x 8 tall** opening, which fits a 4-wide avatar with hat and gives a hero doorway.
- Windows: 6-7 wide x 4-8 tall in his accepted builds. Sill at 3-3.5 studs reads right for a 5-stud avatar (eye height is about 4.5).
- Story height 12.7 studs for the corpus house (too tall for cartoony shop); for a compact one-storey shop use **10 stud walls** (floor datum 1 to roof line 11).
- Standalone dwelling footprint 26-37 wide per his corpus. My practice shop is 26 x 19 including 1-stud plinth ledge, i.e. a 24 x 16 shell. Roughly 6 avatars wide.
- Stairs: step rise 0.5-1 stud. Roblox humanoids climb small steps, but 1 stud riser plus 1 stud tread feels like a stoop. [?] test in Studio.
- Rule from the tip video: **use your avatar to check scale, doors included**, and choose two increments (e.g. 0.1 and 0.2) and stay with them. [V] https://www.youtube.com/watch?v=p1c9iU2mQ6U (C0K3, 2026-03). That conflicts mildly with Daniel's 1/0.5/0.25 grid; keep his, his is tighter.

## 2. Modular kits and snapping

Recipe (official, [V]):
1. Fix ONE grid for the project (Roblox kit: 7.5; Beyond the Dark: 16; Daniel's stud work: 1 with 0.5 trim).
2. Every piece length = multiple of the grid; min piece = 1 grid unit.
3. Pivot on the forward-most lower corner (or a logical hinge for balconies, awnings, cornices).
4. Studio Move snap = grid, Rotate snap = 45 (or 90 for stud work), Collisions OFF while kitting.
5. To combine: paste the core piece's Position into each piece, then nudge by grid steps.
6. Package pieces before populating so one edit updates every instance (one Beyond the Dark wall package had over 1,000 instances).
7. About 90% of that station's elements used a handful of swappable trim-sheet sets: few materials, many pieces.

Kit matrix (from Daniel's skill) still applies: straight, inside corner, outside corner, end cap, door bay, window bay.

Mistakes: forgetting to turn collisions off (parts push apart on drag), leaving snap off, odd-width pieces, multi-select moves.

## 3. Composition and silhouette

- **Silhouette first**: squint at the front 3/4 view; you should read "shop" from roof + awning shape alone. Test with the preview render (greyscale) before colour.
- **Large / medium / small**: roof mass, awning, windows, then bushes, sign, barrels. My practice render shows the roof taking about 45% of the visible area, too much; keep the roof under about 35% in the hero view (cut overhang or lower pitch).
- **Value contrast**: dark timber frame against cream wall is the whole "cottage" read (Daniel's doctrine). In Workbench preview the cream wall dropped to mid-grey on the shaded side; check value in a flat render, not just colour.
- **Breaking sightlines**: add a wall or crates so the whole room isn't visible on entry. [V] https://www.youtube.com/watch?v=7kqghm8oqa8 (Ice Guy, 2026-07)
- **Detail on edges, not the centre**; keep open centre for players; clusters of 2-3 props with tiny rotation and scale changes, never single scattered items. [V] https://www.youtube.com/watch?v=J57CWAn7-34 (Kingkade 3D, 2026-06)
- **Height variation** in repeated rocks/walls (same asset scaled to different heights beats a flat wall). [V] same.
- **Landmarks, even tiny ones**, and tiny "story" props (a crane lifting crates, a crashed tractor). [V] same.
- **Colour variation inside a surface** (path in 3 tones, 2 greens for grass). [V] same.
- **Empty shelves are a mistake**; put items on them. Empty floor and ceiling too: pipes, decals. [V] Ice Guy.
- **Don't spam random assets**; make a few reusable ones. [V] Ice Guy.
- Reference first: moodboard in PureRef, hand-sketch odd fantasy objects, greybox before detail, and keep an old map's layout when reskinning it so veteran players aren't lost. [V] https://devforum.roblox.com/t/creator-spotlight-meet-ahlvie-the-environmental-artist-behind-fantastical-worlds/2964648 (Ahlvie, Swordburst 3 environment artist).
- Route shape: don't make the path direct, break it so players pass other areas that pull them in. [V] Beyond the Dark page.

## 4. Wedges (the practical set)

- WedgePart: right triangle prism. **Default orientation assumed: tall edge on +Z, slope falling to -Z [?]** verify with one test wedge before trusting the rotations in the practice plan (flip with Y rotation 180 if wrong).
- Use cases that worked in the practice: **gable fill** (1 x 8 x 8 pairs), **eave filler** (24 x 1 x 1) and **awning slabs** (2 x 1 x 3.5).
- Rule: the wedge hypotenuse angle must equal the roof angle. 45 degree roof means wedge legs equal (8 x 8). Any other pitch needs legs in the same ratio (rise/run), so pick roof pitch to make the wedge integer-sized: 45 (1:1), 26.6 (1:2), 63.4 (2:1). That is why 45 is the "default" in the corpus beyond looks: it divides cleanly into grid numbers.
- Roof panel length for run r and pitch 45: length = r x 1.414. For a 9.5 run: 13.435. Size panels to 2 decimals and cover the ridge notch with a 45-degree-rotated ridge cap (1.5 x 1.5).
- Do not hide an open triangle with oversized trim (doctrine). Close it with a wedge.
- Sloped parts are the one place off-grid residue is allowed: values like 5.10 and 14.60 for a 45 degree panel are fine; don't count them in the grid test.

## 5. Detailing pass recipe (what to add, in order)

1. Shell closes (probe). 2. Opening frames: jambs + lintel 0.5 thick, proud of wall by 0.25 (anti z-fight offset, doctrine). 3. Windows: glass at wall mid-plane, mullions proud, sill 1 deep. 4. Awning/canopy casts a shadow band over the facade: huge depth for 20 parts. 5. Hanging sign breaks the rectangle silhouette. 6. Chimney breaks the roofline (always poke something above the ridge). 7. Planters/bushes at base soften the plinth. 8. Interior: counter + shelf with items. 9. Clusters of barrels/crates outside, one rotated 25 degrees.

Parts disappear at gameplay distance below about 0.3 studs; mullions at 0.3 are borderline, keep them only on the hero facade.

## 6. CSG pitfalls

- Fine for: round holes, porthole rings, arches you can't wedge. [V] doc above.
- Pitfalls: box-mapped UVs stretch textures; result capped at 20,000 triangles; chains of async unions are slow in game; unions "can cause lag just by being there" per a 3-year builder (informal, **[C]**) so measure; keep the operands in a hidden folder until approved (doctrine).
- Cheaper than CSG for a porthole: a cylinder disc plus a dark ring cylinder on the surface (what the practice build does).
- Community trick for blending cylinders into walls: resize into wall, negate the protruding part, union at the end. [C] https://devforum.roblox.com/t/how-do-i-make-low-poly-style-builds-in-roblox-studio/256376
- Never union a whole building (doctrine).

## 7. Collision fidelity and performance

- CanCollide on only what blocks players (32/106 in the practice = 30%; his accepted band 34-38%). CanQuery/CanTouch off on pure decor. [V] /improve
- Box CollisionFidelity for small anchored MeshParts; Hull for medium; hand-built simple parts for large/complex. [V]
- RenderFidelity Automatic or Performance, Precise only on hero meshes. [V]
- CastShadow off on small dressing and foliage. [V]
- Identical meshes batch into one draw call only if they share asset IDs: import once and duplicate; whole-map imports give duplicate IDs. [V]
- Fewer than 1000 draw calls on a chosen baseline device is the doc's example target. [V]
- StreamingEnabled stays on; Persistent models sparingly. [V]
- Twin Atlas (Sonaria) cut terrain cells from about 99M to about 25M by carving the map from the bottom, and used hulls for antler collision. [V] https://about.roblox.com/newsroom/2026/07/roblox-studio-fidelity-creator-interviews-twin-atlas-fluorlite-maximillian-ecos

## 8. Small compact maps for phones

Daniel's rule is no big maps. Supporting points: the 1024-stud default streaming radius is generous but memory is what kills phones; a compact map means everything is inside StreamingMinRadius (64) so nothing pops. Concretely: keep the hero build and its plot inside a 64-stud radius from the centre, put a landmark readable from spawn, and spend the detail budget on the facade the camera sees. At phone distance a 0.3 stud mullion is invisible; a 1.5 stud shutter and a striped awning are not. [?] derived, test on the device emulator (`set_device_simulator`).

## 9. Lighting-aware building

- Awnings, eaves and plinth ledges create shadow bands and make flat walls readable; build them before judging "bland".
- Test in neutral/default lighting first, then in the game's own lighting (doctrine). Tackle Soccer Stars Lighting note is in the vault.
- Dark colours kill studs; light colours show them (doctrine). Glass transparency 0.4, not 0 or 1 mid-values elsewhere (performance doc: avoid partial transparency overdraw, keep it to windows).
- "Boost sun rays" is not a realism recipe. [V, opinion] https://www.youtube.com/watch?v=wmB8BW4y5EA (DatBoiEle, 2026-04, partly sponsored by CGTrader).

## 10. Common mistakes (checked against practice)

1. Roof too heavy for the walls (practice render).
2. Overhang covers the awning (eave at 9.5 vs awning at 8.5-9.5): leave 0.4 clearance or move the awning.
3. Door left as an empty hole, nothing to read as "shop open". Add a door leaf or an OPEN sign.
4. Wedge orientation assumed, not tested.
5. Blank gable side wall; one porthole is not enough, add a second element (lantern, ladder, vine).
6. Uniform scale on props (all barrels the same).
7. Free models with scripts: Studio now flags scripts inside free models. [C video claim] Scan before use (Daniel's SkillSpector habit).

## 11. Sources checked

Official: modular kit https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments ; Beyond the Dark https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture ; streaming https://create.roblox.com/docs/workspace/streaming ; performance https://create.roblox.com/docs/performance-optimization/design and https://create.roblox.com/docs/performance-optimization/improve ; solid modeling https://create.roblox.com/docs/parts/solid-modeling ; avatar settings https://create.roblox.com/docs/studio/avatar-settings.
DevForum: Classic Building Guide https://devforum.roblox.com/t/roblox-classic-building-guide/3297677 (FormFactor: Brick 1.2, Symmetric 1, Plate 0.4; Y grows by those; rotate in 90s; author stopped maintaining Jan 2025). Low-poly threads linked in the references.
Video transcripts read (youtube_transcript_api): C0K3 p1c9iU2mQ6U, Ice Guy 7kqghm8oqa8, Kingkade 3D J57CWAn7-34, DatBoiEle wmB8BW4y5EA. Search also surfaced (not read): HollyHollers "How I made 9000 Assets" 2_IXDBk3uRg (2025-11, 55k views; transcript fetch returned nothing), Supreme Studios qALDhvciwZU (2026-08), BONES Environmental Art -DoOf32pkPo (2024-10, 418k views), Beyond Extent modular kits 77xPHfzciiY (2024).

## 12. References (links with one line on what works)

Status: "searched" = appeared in search results this session; "fetched" = I read it; "known" = from general knowledge, not opened (verify before trusting).

1. https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments (fetched). The exact snap/pivot recipe for kits.
2. https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture (fetched). Official case study: 16 stud grid, package everything, trim sheets.
3. https://about.roblox.com/newsroom/2026/07/roblox-studio-fidelity-creator-interviews-twin-atlas-fluorlite-maximillian-ecos (fetched). 2026 pipelines from Sonaria, Fluorlite showcases, Frontlines.
4. https://devforum.roblox.com/t/creator-spotlight-meet-ahlvie-the-environmental-artist-behind-fantastical-worlds/2964648 (fetched). Greybox-to-cute-stylized workflow, Swordburst 3.
5. https://devforum.roblox.com/t/roblox-classic-building-guide/3297677 (fetched). Classic stud grid and FormFactors; the colour-and-lighting-is-the-giveaway point.
6. https://devforum.roblox.com/t/realism-101-building-in-roblox-using-blender/4081400 (searched). Blender-to-Roblox realism workflow thread.
7. https://devforum.roblox.com/t/low-poly-building-style-tips/293535 (searched). Community low-poly tips.
8. https://devforum.roblox.com/t/feedback-cartoon-style-medieval-house/607916 (searched). Cartoon house with critique, good for seeing what feedback says.
9. https://devforum.roblox.com/t/an-easy-and-simple-guide-to-modeling-a-cartoonish-low-poly-house/374471 (searched). Step guide for a cartoon house.
10. https://devforum.roblox.com/t/5-building-tips-for-new-developers/148391 (searched). Old but general.
11. https://devforum.roblox.com/tag/environment-art (searched). Tag feed of current environment showcases; best place to find shipped builders.
12. https://devforum.roblox.com/tag/map-design (searched). Same for layouts.
13. https://devforum.roblox.com/t/portfolio-low-poly-map-builder-3d-modeller-for-hire-4-years-experience/4844086 (searched). Recent stylized/stud/fantasy low-poly portfolio.
14. https://devforum.roblox.com/t/aotrous-portfolio/149015 (searched). Environment art and a modular kit for World//Zero.
15. https://www.youtube.com/watch?v=-DoOf32pkPo (searched). BONES environmental art tutorial, 418k views, 2024.
16. https://www.youtube.com/watch?v=2_IXDBk3uRg (searched). HollyHollers asset production at scale.
17. https://www.youtube.com/watch?v=77xPHfzciiY (searched). Beyond Extent, modular 3D kits in general (Blender-side but the kit logic transfers).
18. Pinterest boards for "cartoon shop front", "bakery storefront illustration" (known). Cheapest silhouette reference; the C0K3 video recommends Pinterest for ideas.
19. Unsplash / Pexels "storefront", "timber frame cottage" (known). Free real-world architecture photos; look at proportion of awning to window to door.
20. Adopt Me! houses (known, in-game). Cartoon curves via wedges and turned shapes, cited by DevForum posters.
21. Kingkade 3D map tips (fetched transcript). Clusters, height variation, edge detail, landmarks.
22. Poly Haven / ambientCG (known). Texture references for MaterialVariants (Daniel makes his own, use as colour/scale reference only).
23. ArtStation "stylized environment game" (known, not opened). Concept art for shape language; I could not search it from here.

Not found: any 2026 official stud-dimension standard for doors or stairs (none exists that I found); ArtStation Roblox portfolios (search returned none).
