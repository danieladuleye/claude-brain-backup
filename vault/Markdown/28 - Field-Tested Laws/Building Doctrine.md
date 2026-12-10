---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (roblox-building-doctrine)
---

# Building Doctrine

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

Daniel installed two build playbooks as skills on 2026-08-20. **Use them for every Roblox geometry task — building, props, maps, plots, terrain, meshes.** They live at `C:\Users\Eriol\.claude\skills\`:

- `roblox-build-and-model` — full environment/prop/mesh pipeline, style grammars, Blender, performance/QA.
- `roblox-build-polished-structures` — tighter Studio-parts architecture workflow.

**Why:** a Roblox build is an authored game space, not a big model. It must be made *for the game* — matching its existing scale, palette, materials and detail level — playable, editable in Studio, and readable from the actual gameplay camera. "Technically valid but bland, blank-sided, or wrong in play" is not done. Daniel cares about this specifically and asked to be able to trust me with it.

**How to apply:** always write a build contract (shape, scale, style, palette, construction, gameplay, performance) before touching geometry. Build in passes — greybox → large forms → medium forms → small detail — never by piling on detail. Make one canonical module, verify it, then clone. Work in local space off a stable pivot. Preserve Daniel's authored assets; extend and organise, never silently replace. Verify with the gap probe and a playtest, not a screenshot. Return Studio to Edit mode.

## The two study places (both were open for me to dissect)

- **AI Building & Model Training** (place `94550637642478`) — 65k-part stud reference corpus in `Workspace.DissectedReferenceAssets_2026_07_28`, three completed builds (`Blackpine_Hall`, `Simple_Stud_House`, `Simple_Stud_Cabin`), and `ServerStorage.RejectedBuildArchive` holding a rejected mansion. The completed builds store their own design brief as StringValues in a `00_DesignBrief` folder and their QA counters as attributes on `08_QA` — read those first, they encode the contract.
- **LimonkowyTemplate.rbxl** — a purchased modern tycoon template; the opposite art-direction pole.

Full measured numbers are in the skill at `references/measured-place-studies.md`. The laws most expensive to forget:

- **All Plastic.** 95%+ of the corpus and 100% of every accepted build. Separation comes from colour and value, never material variety.
- **`BottomSurface` is never `Studs`** — 0% across 3,094 parts in three builds. And studs only go on parts ≥0.3 studs thick; thinner slivers stay Smooth or they z-fight.
- **Studs vanish on dark colours and pop on light ones.** The framed-panel Tudor look is that value difference, not selective surfacing. Don't "fix" a dark member by unstudding it.
- **1-stud walls**, 0.5 trim, 0.25 mullions. Grid contract: 1 / 0.5 / 0.25.
- **Roofs: 45° default, 30–38° domestic, porch always shallower than the main roof, gambrel = 64° lower + 23° upper.** A roof with zero tilted parts is the single most disqualifying defect — it is what got the rejected mansion killed.
- **CanCollide 34–38%** on a finished build; two thirds of it is non-colliding decoration. `CastShadow` off for foliage and small dressing.
- **One dominant colour at 35–80% of parts**, 1–2 supports, 2–4 sparing accents.
- **Grid test:** histogram the fractional remainder of part positions relative to a structural part (not the model pivot — an ungrouped pivot sits at the bbox centre and gives a false negative). Any residue outside {0, .25, .5, .75} is a defect.

## Verifying "no gaps"

`scripts/probe_build_gaps.luau` in the build-and-model skill ray-probes the shell: every column enclosed by walls must have a roof above and a floor below. **Scope it to architecture folders** — pointed at landscape it reports the inside of fountain basins as holes (that exact false positive appeared on the accepted build). Validated against the two builds whose own QA recorded PASS; both return zero misses.

Related: [[Human Code Style]] (no AI-slop art), [[Edit-Mode Parts Only]], [[UI Scale Laws]], [[Optimization Laws]], [[Target All Platforms]].

