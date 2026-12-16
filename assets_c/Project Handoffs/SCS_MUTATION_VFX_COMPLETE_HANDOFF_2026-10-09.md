# SOCCER CARD SHOP: COMPLETE MUTATION VFX HANDOFF

**Updated:** October 9, 2026  
**Project:** Soccer Card Shop (Roblox), place ID **118444757719309**  
**Other place used only for research:** Protect The Loot! / PTL, place ID **103537180609971**  
**Status: VFX NOT APPROVED.** Most recent prototypes failed aesthetic review. The final research pass restored the original camera and removed its temporary lab; production was not switched to those last prototypes. Next session must resume at *reference-driven concept design*, not claim that a polished aura already exists.

---

## 0. START HERE: MANDATORY USER INSTRUCTIONS

User is very frustrated after multiple bad VFX attempts. Their complaint is specific and justified: our effects look like top-only flames, side strips, three stacked rows, generic orange glow, disconnected strokes/wire cages, smoke/confetti, or particle spam instead of a magical field emanating naturally from the **whole** football pack. Several earlier replies called technical tests "passed" although screenshots showed bad art; that is not acceptable.

**The user wants:**
- A **premium, deliberate, naturally flowing, full-body THREE-DIMENSIONAL aura** that surrounds the pack on **front, back, left, right, top, AND bottom**. It should feel *emitted by the pack itself*, not pasted around it.
- **One coherent energy envelope**, not two strips on the sides, multiple independent vertical bands, rigid rectangular neon borders, or flames only on top. Its density should feel spatially balanced.
- Animated movement, believable depth, smooth gradients/energy currents, clear mutation identity; a recognizable silhouette at typical camera distance.
- Preserve pack icon/graphics, names/billboard/prompts, animations, placement, and worker systems. Do **not** paint over pack artwork with a SurfaceGui or wash the front face out with bright overlapping effects.
- Focus on artistic quality, not speed or high particle count. Research **first**: official Roblox API, VFX artist/tutorial workflows, DevForum, and the user's reference Studio place **PTL**. Think through shape/placement and make *one good concept* **before** generating/uploading new flipbooks or installing it.
- **Inspect actual screenshots from gameplay viewpoints**, not just source properties, generated texture success, or absence of Lua errors. User wants to see real results.
- One section at a time; communicate honest progress. Don't repeatedly call failures 'polished', 'final', or 'verified'.
- Do not touch economy, card balancing, unrelated UI, packs' base model, Tool.Grip, animations, pack-buying/placement logic, camera scripts, or data persistence for a VFX task. Nothing should be published without instruction.
- Earlier rule: prototype Gold first in an isolated temporary workspace lab and get aesthetic approval before generalizing to Rainbow / Diamond / Aurora / Blood or installing production-wide.
- When finished with tests: stop playtest, restore original Studio camera, clean temp clones, keep **safe script backups** before changing production.

**Important:** An aura is NOT equivalent to `ParticleEmitter.Shape=Box` covering six faces. Correct spawn geometry is necessary but *insufficient*: custom art, coherent shape, motion, contrast, layering, depth and real camera readability are what matter. **Do not just make old flame sprites larger, boost emission, or add more strips.**

## 1. EXACT LIVE STATE / WHAT WAS CHANGED

**At last successful Studio inspection** there were TWO Studio places connected:
- Soccer Card Shop, `instance:4xb-iml`, place `118444757719309`.
- PTL reference "Place1", `instance:or1-6wi`, place `103537180609971`.
- These `instance_id`s are ephemeral and can change. **Call get_connected_instances at session start**. If multiple Studio places are connected, explicitly supply the correct `instance_id` for every Roblox bridge call. Never modify PTL's assets while doing Soccer Card Shop work.

**Production controller still in place and not approved:**
`game.StarterPlayer.StarterPlayerScripts.Cards.PackMutationAuraController`, comment header `Pack mutation aura V11`. It was left **unchanged during the most recent research/prototype session**, after earlier iterations edited it. V11 has:
- An existing on-pack Box/Surface primary emitter and an accent emitter.
- A `Highlight` silhouette outline.
- Four corner-ish **attachment particle emitters, all centered at the same local Y**. The former V11 attempt used three different vertical heights (creating visible horizontal bands), then removed these and used four longer shapes. It still looked like separate side strips / generic flame glow.
- An internal `active` table, `packContext`/`mutationFor`, LOD and `SetLowEffects`, Gold/Diamond/Rainbow/Blood/Aurora color handling, and `RenderStepped` rainbow cycling.
- Client-only system: updates attachments and particles and removes them when mutation changes or the pack disappears.

**Latest research session edits:**
- Created and examined experimental *Workspace > AuraDesignLab_V12 > GoldPack_Prototype*, then tested V12 side Beams, V13 four-volume proxy parts, V14 original animated flipbook, organic-corona experimental texture, and football hexagonal glints. Their appearance was **not accepted**.
- **Removed `Workspace.AuraDesignLab_V12` entirely** at end and restored Soccer Card Shop's original Studio camera. Restored PTL Studio camera, removed its temporary camera backup. No temporary VFX model remains from that research pass.
- Confirmed with Studio: `AuraDesignLab_V12` absent; production controller still contains `Pack mutation aura V11`; earlier backups still present. No publication.
- Image assets uploaded to Roblox during design experimentation **persist in Roblox assets** (listed below), but a successful upload is **not approval** and none were installed into live packs as the latest selected solution.
- Real-time gameplay testing of latest prototypes was not completed; the better evaluation available was live Studio viewport screenshots from Edit mode, often varying as emitters accumulated. **Do not mistake this for production validation.**

**Backups known from earlier sessions:**
- `ServerStorage > AuraBeforeFullBodyV11_20261009` (V10 pre-V11 script backup).
- `ServerStorage > PackAuraAndWorkerSettingsBackup_20261009` (another earlier VFX script backup, may be a different version; inspect before restoring).
- Historically referenced archive: `ServerStorage > Archives > ChangeSnapshots > BeforeAuraFullSixFacesV8`; verify existence in Studio rather than assume.
- If revising again, make a **new** timestamped backup first, preferably distinct from these.

## 2. PACK VISUAL & GAMEPLAY CONTEXT

- `ServerStorage > GameAssets > PackTemplate`: **one physical Part**, approximate `Size = Vector3.new(6.08618, 9.85, 0.48049)` from actual latest Studio inspection, with `FaceDesign` and `BackDesign` SurfaceGuis containing *icon art only*. The duplicate pack-name SurfaceGui label was deleted. **Do not reintroduce the two-part pack model**, overlay another physical visible part, or restore duplicate title text.
- BillboardGui above conveyor packs displays the pack title/rarity and purchase text. Earlier it clipped into tall pack; offset was raised dynamically. **Aura must not obscure BillboardGui or ProximityPrompt**.
- Pack single visible physical Part was restored after accidentally using two overlapping visible pack parts, including when held. `PackCarryService` hides transparent Tool Handle SurfaceGuis when rendering carried clone so a player doesn't see two packs. Do not break this.
- Gold test pack shown as orange under `Golden Hour` weather in some screenshots. **Before diagnosing VFX, verify whether the screenshot is from weather effects vs mutation effects, and whether weather/mutation effects stack.** The label `Golden Hour` is weather and must not be assumed to identify pack mutation.
- Client VFX contexts:
  - Conveyor: `Workspace > Plots > Plot N > Active Conveyor Packs`; packs move.
  - Placed: `... > Placed Packs`; packs placed **lying on their back** around local X rotation ~90 degrees. An effect that uses hardcoded world-up everywhere may form a weird upright fire wall when the pack is flat.
  - Player's `Tool.Handle` or character's `PackCarryVisual`: held pose must retain original animations / grip; the carry visual is the one that should actually receive visible aura, not hidden Handle duplicate.
  - Worker `WorkerCarriedPack`: worker clone is scaled to about **0.58** of original. VFX must scale relative to the part and follow it.
- `ReplicatedStorage > CardShop > Configs > PackConfig`: `NormalizeMutation` and mutation definitions.
- `ReplicatedStorage > CardShop > Assets > PackMutationAuraPresets`: old particle templates (Veil, Flame, Crystal, Star, Mote).
- `ReplicatedStorage > CardShop > Modules > PackPlacement`: placed pack local rotation.
- `ServerScriptService > Modules > WorkerPackCarry`: worker carried pack visual.
- `ServerScriptService > Packs > PackCarryService`: player carried-pack visual.
- `ServerScriptService > Core > CardShopServer`: conveyor/placed pack creation, billboard, pack art.
- `StarterPlayer > StarterPlayerScripts > Core > CardShopClient`: user interactions, Tool, placement.

**VFX must attach to pack root and be adjusted to its local size/rotation without changing gameplay systems.** Keep light mobile/console compatible. Client-only visual particles; LOD and low effects. Handle cleanup, no invisible handles still showing particle effects, mutation changes, purchase, opening, equip/unequip, removal, and joining/rejoining.

## 3. EMPIRICAL FAILURE HISTORY / WHY PREVIOUS VERSIONS WERE REJECTED

1. V1: too much Neon, colored geometry, procedural Beam cages and orbiting bits; generic robotic wireframe, not organic aura.
2. V2-V3: tiny poorly designed particles; then blindly making them huge. Poor silhouettes. Wrong texture art.
3. V4: recolored or put a gradient over pack's actual front via SurfaceGui, destroying the artist-designed face. **Forbidden.**
4. V5-V7: left/right only flares; sparse corners; front/back improved but no coherent 360-degree envelope.
5. V8: `Shape=Box`, `ShapeStyle=Surface`, `ShapeInOut=Outward`, attachments around six faces, ~12-edge Beam cage. Technically covers all six faces but visuals became noise / particle spam and crude strokes.
6. V9/V10: reducing emitters then trying bigger wisp sprites created barely-visible effects; later `PRIMARY_SHAPE` peaked at 4.25 studs vs tall 9.85-stud pack, while art looked like a **Golden Hour fire concentrated at top**. Scaling a sprite is not the same as making an enveloping field.
7. V11 original: 3 rows at Y = -0.4, 0, +0.4 (front/back corners) yielded **three separate visible horizontal layers**. User specifically demanded **ONE continuous effect**. Changed to four mid-height long-wisp anchors; still side-strip strokes, too generic. Kept V11 as unapproved production current state.
8. Research prototype V12: two/4/6 Beams with long white-alpha Spectral Wisp generated image; side arcs + behind-pack crossover. Actual screenshot showed **disconnected bright strokes** and cheesy wire loops. Broad front curtain washed out the pack icon; removed it. This is NOT the intended design.
9. V13 volume study: four invisible emitter proxy parts covering left/right/front/back full heights. Initially very bright translucent rectangular particle sheets with intense additive glow, obscuring pack icon; toned down to bland orange smoky blobs. **Not the answer.**
10. V14 Living Filament 4×4 experiment: original procedural flipbook uploaded, but live screenshots showed yellow/white overexposure or, when made translucent, indistinct fire. Testing some `FlipbookLayout=None` against a non-flipbook texture displayed giant angular sheets. Improved settings did not fix art direction. **Not approved.**
11. Organic Corona Envelope static image + `Beam` experiment: full-body border glow, but as a projected billboard it still looked like external ring strokes or huge flashing halo, especially from angled view. **Not approved.**
12. Hexagonal football glint texture (new original asset) mixed with organic corona: did not establish a cohesive auric volume. No more accessories until fundamental field works. **Not approved.**

**Design conclusion:** neither placing flame columns at top/middle/bottom, nor four side Beams, nor numerous surface-volume particles, nor a single giant frame image solves the problem. 2D camera-facing images can be useful *as supporting layers*, but they can look like cards/slabs unless supported by a deliberate 3D field. Need physically convincing cohesive envelope that surrounds the box while keeping its face readable. The current aesthetics have not passed user review.

## 4. WHAT PTL RESEARCH ACTUALLY SHOWED, WITH EXACT OBSERVATIONS

Reference place `103537180609971`, `Workspace > VFX`:

### `Auras > RNG-Aura-01`
- Approx **7 BaseParts (R6 dummy), 30 Attachments, 3 ParticleEmitters and 6 Beams**.
- Three emitters inside `HumanoidRootPart.Main`, named `Floor1`, `Floor2`, `Floor3`, each at ~1.5 rate and tiny speed `0.001` but using purpose-built sprite art. Textures observed `14591895021`, `16956497860`, `16956569427`. Sizes of persistent layers ~3.2-4.2 studs.
- Beams anchored on rig, including `rbxassetid://3029306948` widths approx 2, and `rbxassetid://12781812529` widths ~7.5, curved variants. Deliberate asymmetry/geometry and artwork matter more than emitter count.
- **Not** a drop-in pack solution; it is rig-focused. Do not copy PTL assets into production without rights/authorization.

### `Auras > RNG-Aura-02` and `RNG-Aura-03`
- Aura-02: approximately 22 Attachments, 6 emitters, 4 Beams.
- Aura-03: approximately 21 Attachments, 4 emitters, 2 Beams.
- Different authored balances: there is no universal emitter count formula.

### `Auras > Fire-Aura-01` / `Water-Aura-01`
- R6 human rig. Each has six separate emitters distributed over Head, Torso, Arms and Legs, **NOT a giant top emitter**. Typical observed rates ~20 per emitter, speed ~0.001, size ~1.1 on the reference parts, lifetimes ~1s.
- Fire texture observed `rbxassetid://16676455805`; Water `rbxassetid://16664715772`. Distribution follows the geometry. On our pack, equivalent spatial thinking should make a continuous envelope, **not 3 row seams**.

### `VFX > Mutation effect`
- Several example 4×4×4 parts with a `Fire` and sometimes a `Stars` emitter; Stars texture `13768810492`, Fire texture `12867598824`.
- Fire rate observed ~35, lifetime ~0.3-0.5s, speed ~2-4; Stars rate 5, lifetime ~0.2-0.3s and near-zero speed. This is an **effect demonstration**, not a ready-made design for our tall and shallow card packs.

### Broad PTL findings from Oct 8 original research
- Approx 7,770 VFX descendants, 822 emitters, 477 flipbook-enabled emitters, 492 distinct particle textures, 995 MeshParts, 26 Beams, 588 Attachments. Old handoff has more asset examples, counts and workflow.
- `Anime > Slash-Impact-01` uses short authored 4×4 flipbook effects, `Anime > Charge-01` layered energy, other portals/explosions use separate functional components.
- **Learn proportions, anchoring, texturing, timing, art direction, animation and layering, not just properties copied out of context.**

## 5. ASSETS UPLOADED: NEVER MISTAKE SUCCESSFUL UPLOAD FOR A FINISHED VFX

Uploads via Studio `AssetService:CreateEditableImage()` plus `CreateAssetAsync(..., Enum.AssetType.Image)`; new IDs generated **during Oct 9 research**:

| Asset ID | Description | Status |
| --- | --- | --- |
| `rbxassetid://129024227840019` | Original single-frame white-alpha `Spectral Wisp 01` (128×256), used on Beam trials | Experimental. Side strokes, **not approved**. |
| `rbxassetid://78102882755444` | Original `Living Energy Filament` 4×4 flipbook (512×512), procedural vertical flow | Experimental. Over-bright / generic flame in screenshots, **not approved**. |
| `rbxassetid://112776133471822` | Original static `Organic Corona Envelope` (512×1024) border image | Experimental. Flat border/side glow, **not approved**. |
| `rbxassetid://79889512134182` | Original `Spectral Football Hex Glint` (256×256) | Experimental. An accent at best, **not approved**. |

Earlier documented images already in the older handoff:

| Asset ID | Earlier label |
| --- | --- |
| `114865119901695` | Chromatic Wisp 4×4, used in older VFX Veil preset |
| `71657558396167` | Prismatic Arcs 4×4 |
| `87748639201026` | Animated pack perimeter/outline 4×4 |
| `132219342496565` | Star glimmer, used as `Star` preset |
| `105166278163811` | Ice shard, used as `Crystal` preset |
| `103668131899911` | Energy stream beam texture |

**Do not infer these assets are all compatible with 4×4 flipbooks.** `FlipbookLayout` must match the specific image's actual grid (the corona image and hex glint are single frame). For a flipbook prototype, check texture alpha, gutters, frame consistency, actual rendered animation and mobile compatibility. Roblox image upload approval is technical, not artistic.

## 6. ROBLOX VFX ENGINE RESEARCH / IMPORTANT FACTS

- `ParticleEmitter` parented to a BasePart uses box / sphere / etc. shape spawning; on an `Attachment` particles come from attachment location; `ShapeStyle=Surface` on a thin rectangular part can disproportionately favor the large faces or top in the *visible result*. Distribution ≠ artistic visual coverage.
- `Shape=Box`, `ShapeStyle=Surface`, `ShapeInOut=Outward` can spawn around six sides but alone looks like random shower/noise.
- `FacingCameraWorldUp` and `FacingCamera` create flat particles; large rectangular flipbook sprites can look like glowing angular sheets, especially near cameras. Using `.Squash` blindly creates long streaks.
- `LockedToPart` can help conveyors, held packs and workers. Be mindful of old trails when mutation changes; `Clear()` appropriately.
- `Beam` joins two Attachments with a camera-facing or world-space band. Texture mode (`Stretch` vs `Wrap`), texture alpha, width, curves and `FaceCamera` change perceived shape. Beams **are not automatically an aura**. Multiple side Beams looked like neon lines on our pack.
- 4×4 flipbook requires sprite sheet 16 arranged frames and corresponding `Enum.ParticleFlipbookLayout.Grid4x4`; tune frame rate/mode, random start, softness. Flipbook memory impact on weak devices.
- `LightEmission` only changes additive blending, not local world illumination. Avoid bright overdraw near pack front and prompts. `PointLight` not a substitute for shape.
- Important optimization: render on clients, avoid many oversized particles and bright overlapping layers, distance LOD, `SetLowEffects`, cleanup when part goes away. Don't update twenty independent objects every render frame if not needed.
- Direct `ImageAsset` creation worked via Studio plugin `AssetService:CreateEditableImage` / `EditableImage:WritePixelsBuffer` / `AssetService:CreateAssetAsync`. New asset generation should only follow previsualization/concept approval, not be the first step.

**Official docs / forums to inspect freshly in the next chat** (this list comes from the original user's research handoff, not proof that every article has been reverified this minute):
- https://create.roblox.com/docs/effects/particle-emitters
- https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter
- https://create.roblox.com/docs/effects/beams
- https://create.roblox.com/docs/reference/engine/classes/Beam
- https://create.roblox.com/docs/tutorials/use-case-tutorials/vfx/create-volcanoes
- https://create.roblox.com/docs/tutorials/curriculums/artist/work-with-particle-emitters
- https://create.roblox.com/docs/performance-optimization/design
- https://devforum.roblox.com/t/introduction-to-vfx-particles/2068650
- https://devforum.roblox.com/t/vfx-tutorial-roblox/872437
- https://devforum.roblox.com/t/animated-particles-with-the-particle-flipbooks-beta/1718023
- https://devforum.roblox.com/t/client-beta-optimize-your-particle-animations-with-custom-flipbook-layouts/4005128

## 7. NEXT AGENT'S REQUIRED WORKFLOW (DO NOT SKIP)

**Phase 1: Refresh references WITHOUT editing production.**
1. Read this entire file, including the attached original Oct 8 research below. Read current production controller as an *unapproved example of mistakes*, not an approved base for small tweaks.
2. Get connected Studio instances, confirm place IDs. If PTL is open, inspect authentic effects and look at actual screenshots where possible. Explore artistic VFX examples/tutorials with clear material movement and environmental depth; do not randomly browse generic stock images or assume a VFX kit is license-cleared.
3. Find the most promising 2-3 **specific** reference effects and map their visually important layers, textures, placement, orientation, timing. Study from *normal gameplay distance*, not only source values.
4. Write a short exact visual target for **Gold** (e.g., a quietly pulsing 3D energy membrane surrounding a 6.086×9.85×0.4805 pack, internal curling currents, a few elegant specular glints). Decide *which 3D geometry produces the primary silhouette* before deciding particles or uploading a texture.

**Phase 2: Design/prototype, one concept at a time.**
5. Set up isolated Workspace prototype with real pack copy, not fake neon face. Preserve original; save camera. Use upright frontal and oblique camera, side/back, overhead, *flat/placed* and scaled worker carry views; ideally a comparison sheet with unmutated pack.
6. Explore richer coherent physical field options, like a very lightweight original 3D curved translucent mesh/ribbon **if** it can produce a volumetric envelope, with custom textures and subtle particle flow. Avoid rigid Beam side cages and flat camera-facing rectangles. Evaluate technical feasibility and mobile costs before writing a large controller.
7. **One main layer only first:** must already look like a magical field on ALL SIX faces. Face artwork must stay unobstructed. User approval of *visible screenshots* before adding layer 2. Every new layer must have a clear reason.
8. Second layer: fine controlled flow that visually emerges from the object and curls within its volume, not identical vertical stripes. Third (optional): mutation-appropriate sparse glints. Subtle lighting only after field works.
9. Create/import original licensed texture/animated art **only when the visual design is deliberate**, validate its actual frames before uploading, and ensure asset loads.
10. Compare from multiple angles, with the effects on/off, at normal camera distance and in game lighting; do not automatically select the most saturated / brightest result.

**Phase 3: Safe game integration (only after good prototype).**
11. Make backup of current PackMutationAuraController; keep preview model isolated. Integrate **Gold first**, only relevant pack context, safely; do not change economy/UI/other logic.
12. Follow plot folders, `PackCarryVisual`, `WorkerCarriedPack`. Adapt using Part.Size and local CFrame. Do not break Tool.Grip, timer, icon, BillboardGui, ProximityPrompt, placement ghost, worker animation.
13. Verify static, moving conveyor, in hand, worker-carried, on floor, weather mutation combinations. Test switching mutation and removal without old ghosts / duplicate effects. Test on low effects and mobile/console.
14. Compare runtime side/front/back/top screenshot across at least two distances; measure performance and particle counts with multiple packs. Fix art until user approves. Only then make Diamond/Blizzard, Rainbow ROYGBIV, Blood, Aurora variants; Normal no aura.
15. Stop playtest, restore Studio camera, clean temp models, leave an accurate brief status: what genuinely looked correct vs still needs work. Never publish unless explicitly requested.

**Things NOT to do:**
- Don't claim full six-face aura because of the Shape enum alone.
- Don't simply increase particle `Rate`, `Size` or `Brightness` on current V11.
- Don't re-introduce three stacked attachment height rows.
- Don't add generic side Beams / neon rectangle / thick edge strokes.
- Don't cover the front of the pack with Screen/SurfaceGui or a glowing billboard plane.
- Don't create a bunch of mediocre flipbooks automatically and push to game.
- Don't turn every mutation into a recolored generic fire.
- Don't make huge translucent slabs or make the effect obscure the player/camera.
- Don't copy PTL proprietary assets into production without authorization.
- Don't alter unrelated systems, launch balancing work, or claim multiplayer testing happened if it hasn't.

## 8. NEXT-CHAT STARTER PROMPT (COPY/PASTE)

> Continue the Soccer Card Shop mutation-aura overhaul. Read the complete attached **SCS_MUTATION_VFX_COMPLETE_HANDOFF_2026-10-09.md**, including the original Oct 8 research appendix, before touching any game scripts. The production controller is STILL UNAPPROVED V11; the recent side-Beam, volume flame, flipbook, corona and hex-glint prototypes were rejected and removed from Workspace; don't mistake their successful uploads for a usable VFX. I need a premium naturally emanating 3D aura covering the ENTIRE physical pack, all six faces, no top-only fire, no three rows, no two side strips, no rectangular strokes/cages, no giant blobs/particle spam. Keep the pack icon/art, billboard, hold animation, placement and workers intact. **First properly study the open Protect The Loot! VFX reference place (ID 103537180609971), official Roblox VFX docs, DevForum and good VFX tutorials, and form a designed artistic concept. Don't just adjust particle sizes or mass-upload textures again.** Prototype ONE Gold mutation in an isolated Studio workspace using the real 6.086×9.85×0.4805 pack, inspect actual screenshots front/back/sides/top, upright/flat/held, and get the first convincing core field before adding accents or deploying the others. Preserve production and backups; do not touch the economy, unrelated scripts or publish. Report only visually validated changes and failures. Once the visual Gold prototype is genuinely good, we can extend safely to Diamond, Rainbow, Aurora, Blood and all contexts.

---

# APPENDIX: ORIGINAL OCTOBER 8, 2026 VFX RESEARCH HANDOFF (UNEDITED)

The text below is the *original user-supplied research document*, preserved as supplied so none of its earlier observations, references, requirements, and rejected-version details are lost. Note the original describes **V8** as current on Oct 8; that is *historical*. Production was **V11** as of the Oct 9 inspection documented above. It also lists a historically smaller PackTemplate size (~5.7×7.75×0.5), which the later actual Studio inspection superseded (~6.086×9.85×0.4805).

# Roblox VFX Research and Soccer Card Shop Mutation Aura Handoff

**Prepared:** October 8, 2026  
**Purpose:** Reference and handoff for a fresh VFX redesign in a new chat. **Do not treat the current implementation as approved.**

## 1. The fundamental discovery

Roblox VFX is primarily **visual design + custom texture art + carefully configured emitters + timing**, with scripting supporting those elements. The best effect is not the one with the most emitters, beams, neon parts, or gradients. The best effect communicates one visual idea from the relevant camera distance, with a recognizable silhouette, deliberate movement, clear colors, and minimal unnecessary clutter.

A professional-looking effect often blends:
- **Custom particle artwork:** soft glows, wisps, flames, sparks, icy shards, symbols, shockwaves.
- **Flipbooks/sprite sheets:** 2D artwork animated across frames. This provides nuanced visual motion that code-generated plain beams cannot reproduce on its own.
- **ParticleEmitters:** spawn, size, fade, color, velocity, rotate, and animate particles.
- **Beams:** draw textured ribbons between Attachments, for clean outlines, directional streams, and curves.
- **Trails:** connect attachments on a moving object to leave a temporary ribbon. Best when movement warrants it, not as default decoration.
- **Meshes/MeshParts:** more deliberate geometry (slashes, ring shapes, magic circles, shockwaves, 3D forms) where 2D cards are insufficient.
- **Light, sound, subtle camera feedback:** finishing accents, not replacements for good art.

**Design principle:** Establish a coherent 2–4-layer visual language before adding more emitters. Every layer must serve a different purpose.

## 2. First-hand exploration of Protect The Loot! (PTL)

Connected reference place **Protect The Loot!**, place ID `103537180609971`. `Workspace > VFX` contains a broad library of reference assets. Earlier inspection found approximately **7,770 descendants**, including **822 ParticleEmitters**, **477 flipbook-enabled emitters**, **492 distinct particle texture IDs**, **995 MeshParts**, **2,196 Decals**, **26 Beams**, and **588 Attachments**. These are **observations of the inspected place, not a universal recipe or proof of licensing/redistribution rights**.

Examples examined:
- `Workspace > VFX > Anime > Slash-Impact-01`: layered animation, including several **4×4 flipbook emitters** with a short ~**0.4-second** effect lifetime.
- `Anime > Charge-01`: multiple energy particle textures layered with a core effect.
- `Anime > Fire-Slash-01`, `Portal-Enter-01`, `Realistic-Explosion-01`: examples of action effects whose look comes from the artwork and timing.
- `Big > Explosion-01`: separate components for fire/smoke/sparks instead of one all-purpose particle cloud.
- `Auras > RNG-Aura-01`: particles plus **textured Beams** anchored to a rig; effects are deliberately positioned around the subject. Inspected beam textures included `rbxassetid://12781812529` and `rbxassetid://3029306948`; beams used values such as `Brightness=5`, `FaceCamera`, and multiple width/texture setups. Those values were appropriate to that reference, not necessarily to the Soccer Card Shop pack.
- `Workspace > VFX > Mutation effect`: inspected as a specific mutation reference. The important lesson is to identify which elements control **color identity**, which create a **silhouette**, and which are **secondary ambient sparks**.

The practical takeaway from PTL: a cohesive aura usually has a main shape and flow, with supporting particles and glow. The polish comes from **placement, texture, and controlled animation**, not a huge emitter count. **Do not indiscriminately clone or redistribute reference assets from PTL.** Study how they work and build original or properly licensed effects.

## 3. ParticleEmitter essentials

A `ParticleEmitter` renders 2D images in 3D. It must be parented to a `BasePart` or an `Attachment`. Inserting it into an Attachment emits from that location; inserting it directly into a BasePart allows use of the part's emission shape and bounds.

Important properties and their purposes:

| Property | Purpose / practical note |
|---|---|
| `Texture` | The artwork. Arguably the biggest visual determinant. White/grayscale art is easiest to tint with `Color` without fighting preexisting color. |
| `Color` | `ColorSequence` across particle age; needs intentional colors, not every hue by default. |
| `Transparency` | `NumberSequence` over lifetime. Usually fade in and out, but tune based on texture. 0 opaque, 1 invisible. |
| `Size` | `NumberSequence` over lifetime; oversized blobs hide the subject. |
| `Squash` | Controls aspect ratio of rendered particles. **Positive values make particles taller and narrower**, negative make them wider and shorter. Excessive positive values made previous pack particles look like tall ugly streaks. |
| `Rate` | Particles emitted per second. Higher is not automatically more visible or better; excessive overlapping transparency creates overdraw and blur. |
| `Lifetime` | How long particles live. Long lifetime + high rate causes particle accumulation. |
| `Speed`, `Acceleration`, `Drag` | Initial movement, ongoing force, and slowdown. High upward acceleration creates flame-like movement; too much motion can make an aura detach from a moving pack. |
| `SpreadAngle` | Direction variation. Tight spread = more intentional streams; broad spread = chaotic clouds. |
| `EmissionDirection` | For attachment-based effects, controlled by attachment orientation plus emitting face. |
| `Orientation` | `FacingCamera`, `FacingCameraWorldUp`, `VelocityParallel`, or `VelocityPerpendicular`. Choose based on artwork. |
| `Rotation`, `RotSpeed` | Initial angle and continuing spin; too much spin makes all shapes incoherent. |
| `LightEmission`, `LightInfluence`, `Brightness` | Control additive appearance and lighting. `LightEmission` does **not** actually illuminate nearby parts; use a subtle `PointLight` if desired. |
| `LockedToPart` | Makes moving emitters behave as a continuing attached effect. Particularly relevant for conveyors and held packs. |
| `Shape`, `ShapeStyle`, `ShapeInOut` | Spawn distribution from e.g. a box surface, rather than a point. |
| `Enabled`, `Emit()`, `Clear()` | Continuous, one-shot and cleanup. `Clear()` helps when swapping mutation type so old-color particles do not linger. |

**Two different emission strategies:**
1. `Attachment` emitters: hand-place on edges, corners, behind the pack or at specific points for focal art and precise direction.
2. `ParticleEmitter` parented to the pack `BasePart`, with `Shape=Box`, `ShapeStyle=Surface`, `ShapeInOut=Outward`: emit from all six surfaces (top, bottom, left, right, front, back). This solved the *coverage geometry* problem, but **does not by itself solve the artistic problem**. A box-surface shower of random particles can still look like particle spam.

## 4. Flipbook animated textures

A flipbook is a single sprite sheet containing animation frames. Roblox cycles them on each particle. Supported layouts documented by Roblox include 2×2 (4 frames), 4×4 (16 frames), 8×8 (64 frames), and **Custom layouts** with `FlipbookSizeX` / `FlipbookSizeY` (subject to client feature availability). Other useful properties: `FlipbookMode` (`Loop`, `OneShot`, `PingPong`, `Random`), `FlipbookFramerate`, `FlipbookStartRandom`, and `FlipbookBlendFrames`.

Creation workflow:
1. Decide the animation shape and behavior **before** drawing (for example, a curling ribbon of mana, not a generic white blob).
2. Draw/render sequential PNG frames, ideally transparent, using Krita, Photoshop, Blender or another appropriate editor.
3. Tile frames in a sprite sheet with consistent crop, alignment, and transparent gutters between cells to avoid frame bleeding.
4. Upload an **Image** asset, add its `rbxassetid://...` to the ParticleEmitter texture.
5. Set flipbook layout and timing, then confirm it is recognized and loads in a real Studio playtest. Check `FlipbookIncompatible` where useful; do not mistake an accepted asset upload for verification that the *rendered* animation looks good.
6. Test at mobile graphics levels and ensure a static lower-cost fallback if needed.

Important: custom flipbooks have memory cost, and Roblox can disable animated flipbooks under memory pressure on low-end devices. Reuse a handful of good textures and test their size before expanding the library.

**What was uploaded in this project:** Several original textures were made via Studio's `AssetService:CreateEditableImage()` and `CreateAssetAsync()` and were uploaded successfully as image assets. That is a Studio **AssetService upload**, **not proof that Open Cloud was used**. Earlier attempts to call a bridge upload command on a container file failed because the file path was not accessible in that plugin runtime. Asset IDs observed from successful original asset uploads include:

- `114865119901695`: Chromatic Wisp 4×4 flipbook.
- `71657558396167`: Prismatic Arcs 4×4 flipbook.
- `87748639201026`: Animated pack perimeter/outline 4×4 flipbook.
- `132219342496565`: Original star glimmer texture.
- `105166278163811`: Original ice-shard texture.
- `103668131899911`: Original energy-stream beam texture.

These may be useful texture references, **not necessarily final production-ready art**. The earlier pack outline and sprite sheets often looked like simple gradients or crude geometry, even though the uploads themselves succeeded.

## 5. Beams and Trails

`Beam` draws a textured band between **two Attachments** (`Attachment0`, `Attachment1`). `Width0`, `Width1`, `Color`, `Transparency`, `Brightness`, `LightEmission`, `Texture`, `TextureLength`, `TextureMode`, `TextureSpeed`, `Segments`, and `FaceCamera` are particularly useful. `CurveSize0` and `CurveSize1` plus Attachment orientation can create cubic Bézier ribbons.

Beams work best for a **specific visual purpose** (a flowing helix, magic ring perimeter, arc of energy). They are not an automatic aura. Previous attempts created thick straight lines on all four pack edges, which looked like a wire frame/cage rather than magical energy. A textured beam may also be almost invisible if its texture alpha, width, transparency or background contrast is wrong.

A `Trail` links two Attachments on a moving object, drawing a temporary ribbon as the object travels. Appropriate for a moving projectile or slash; potentially distracting for a pack sitting still. Keep it off stationary packs unless there is an intentional orbiting element.

## 6. Design lessons from the brainrot mutation trend

The **Steal a Brainrot** mutation framework is an important visual reference for immediately legible rarity and desirability. According to a community-maintained reference, Gold prominently turns the subject golden, Diamond turns it cyan, Rainbow cycles through colors, and Bloodrot gives it a strong dark-red treatment. This is about how quickly players **recognize the variant**, not a mandate to copy the exact game or cover existing artwork.

An easily recognized mutation should have multiple *coherent* cues:
- **Gold:** warm amber/gold energy, fine glitter, occasional high-value glint.
- **Diamond/Blizzard:** cyan-blue/white crisp shard or crystal-like energy, sharp reflective sparkle rather than generic fire.
- **Rainbow:** controlled flowing spectrum; a smooth ROYGBIV hue cycle or color traveling over one coherent aura shape. Avoid six disconnected colors scattered chaotically around the subject.
- **Blood/Blood Moon:** deeper crimson/dark red energy, rising wisps, slightly ominous pulse, fewer clean glitter stars.
- **Normal:** no aura (or nearly no aura); mutations should stand out dramatically from normal.

These are design recommendations adapted for Soccer Card Shop, not factual descriptions of every implementation in brainrot games.

## 7. Why our previous attempts failed: important, concrete findings

### V1: Overengineered neon geometry
A rainbow block with procedural beams, neon edges, gradients, lights, orbiting comets and excessive components. Result: elaborate implementation but poor art direction. **Deleted** that old workspace test as requested.

### V2–V3: tiny / crude particle presets
Effects were invisible at gameplay distance, then too large. Original random/poorly chosen sprites and muted color made effects unrecognizable. Several art textures were uploaded, but **technical validity is not artistic quality**.

### V4: painting the pack faces
A SurfaceGui gradient covered the pack artwork. The vivid mutation body color was legible, but it **destroyed the authored pack face**. User explicitly rejected this. **NEVER cover, recolor or obstruct pack art by default.**

### V5: left/right flares
Side glow, beams, sparkling corners; more readable but only left and right felt active. It looked like two flames stuck to a rectangle, rather than an enveloping aura.

### V6–V7: symmetric outlines but incomplete coverage
Front/back symmetry and separate placed/held cases improved, but most visible activity still concentrated on narrow left/right strips. Changing particle size or counts was not enough. The user wanted a 3D aura **covering all six bounds**.

### V8: box surface distribution, but still particle spam
The current experimental controller switched to `Shape=Box`, `ShapeStyle=Surface`, and `ShapeInOut=Outward` directly on the pack, plus smaller Attachment emitters on all six faces, with a 12-edge textured Beam cage. It *technically* covers all six faces and no longer applies the rejected full-face SurfaceGui. Yet the visible test looked noisy: disorganized wisps, giant streaks, and an unclear silhouette, with face art still not necessarily treated well. **User rejected the visual result and asked to stop and write this handoff. Do not polish this implementation endlessly; start fresh from a designed visual target next chat.**

Critical design diagnosis: **coverage is a geometry requirement, but appearance is an art-direction requirement.** Covering every surface with emissions is not the same as designing a unified aura. Six-face shell particles should be one very subtle foundation, not dozens of equally loud emitters.

## 8. Exactly what the next version should look like (design brief)

The user wants a coherent magical-energy **envelope around the ENTIRE pack**, visible from front, back, sides, top, and bottom. Aura must look deliberately designed and clearly readable, not particle confetti or random sticks.

**Recommended visual composition, to prototype ONE mutation before automating all of them:**
1. **Primary continuous shape (most important):** one visually coherent soft-edged flame/energy envelope occupying a thickness around the pack silhouette, following the box in 3D. Avoid a cage of rigid straight neon beams. Build or render a texture specifically for the intended motion and radius. Think flowing energy moving upward and curling around the object, not isolated vertical particle columns.
2. **Secondary surface flow:** sparse, controlled motes and thin animated wisps hugging all six faces, leaving the face visible. This layer must be quiet.
3. **Accent layer:** occasional bright sparkle/crystal pulse tied to the mutation, with deliberate rhythm and low density. This should provide moments of delight, not constant sparkle spam.
4. **Optional understated glow/highlight:** color cue, but do not add huge PointLights or solid gradients covering the subject.

Separate **shape, motion, palette, density and contrast**. Start with a grayscale texture or simple coherent stylized art. Make it look good with a single mutation at typical player camera distance. Only then recolor/adapt it for other mutations.

**Important:** The user values VFX they can *actually see* in a real gameplay camera view. Size must suit the ~5.7 × 7.75 × 0.5-stud portrait pack template, but shouldn't be a 20-stud exploding cloud. Test under actual camera angle, relative to characters and conveyor, not only cinematic close-ups.

## 9. Conveyor, equipped and placed packs

Active Soccer Card Shop place ID: **`118444757719309`**. Roblox Studio is connected. Key source paths:

```
ServerStorage > GameAssets > PackTemplate
ReplicatedStorage > CardShop > Configs > PackConfig
ReplicatedStorage > CardShop > Modules > PackPlacement
ReplicatedStorage > CardShop > Assets > PackMutationAuraPresets
StarterPlayer > StarterPlayerScripts > Cards > PackMutationAuraController
ServerScriptService > Core > CardShopServer
StarterPlayer > StarterPlayerScripts > Core > CardShopClient
ServerStorage > Archives > ChangeSnapshots > BeforeAuraFullSixFacesV8
```

`PackTemplate` was measured at approximately **(5.7, 7.75, 0.5) studs**, with front/back artwork. Current support contexts:

1. **Conveyor packs:** BaseParts under plot folders whose names start with `Active Conveyor Packs`. Server controls the pack's movement and state. Client-only VFX can attach to the instance while it travels.
2. **Held pack:** a `Tool` carrying `IsPackTool=true` with a `Handle` cloned from PackTemplate. It has tool and/or handle `Mutation` attributes. VFX must not touch `Tool.Grip`, animations, welds, tool activation, or placement preview.
3. **Placed pack:** BaseParts under `Placed Packs`, laid **on their back**: `PackPlacement.GetPlacement` constructs `CFrame.Angles(math.rad(90), 0, 0)` on the rotated plot frame. **World up is different relative to the pack's local axes.** Determine emission direction using world/local CFrames, not hardcoded `+Y` for every context. The relevant face should remain readable from above.

For a common reusable effect, use a small rendering adapter that can adjust pose and local-up vectors for three contexts, rather than putting separate gameplay scripts in each mode. The aura should keep its design as the item changes modes, scaled for held packs to avoid blocking the avatar. Its timing/state must be consistent and cleanly managed.

**Hold animation:** We did **not** delete or replace the game's existing pack-holding animation/Tool.Grip functionality while developing the VFX. In a test, equipping a temporary pack succeeded and running animation tracks were present. This **does not prove the original hold pose is perfect**, so independently test the real gameplay flow next chat. VFX code should not edit animation controllers, Grip, welds or camera. The regular client handles `Tool.Equipped`, `Tool.Unequipped`, `Tool.Activated` and placement preview.

**A latent concern** (current V8): it attaches many emitters, including basepart Box Surface emitters and face attachments, to every mutated pack; this could become expensive with several plots, customers and packs. Treat it as a **draft**, not the final architecture.

## 10. Step-by-step professional workflow for a new chat

**Phase A. Reference and visual target (no scripting):** Identify two or three *specific* Roblox aura examples you like. Inspect the exact VFX models in PTL and other permitted references, including texture shape, particle rate/lifetime, emitter positions and beam paths. Screenshot the target at ordinary gameplay distance. Write a one-paragraph art brief for **one mutation only**.

**Phase B. Isolated sandbox:** Do not immediately modify every live conveyor and tool. In a designated workspace test model, put one authored `PackTemplate` copy in upright, held-like and flat positions. Keep the pack graphics visible. Set the camera to normal viewing distances and lighting.

**Phase C. Original texture design:** Design a **purpose-made** wispy/aura texture or flipbook for the specific visual target, not just generic geometric arcs; consider artist-created references or Blender-renders. Upload, verify asset and validate transparent edges.

**Phase D. One coherent layer:** Create the basic shape so it looks good with one emitter or one well-directed mesh or a modest number of face emitters. Check the six sides visually. Only add a second layer when it makes the visual better. Avoid spamming clones and naming every layer `Flame`.

**Phase E. Color variations:** Set distinct per-mutation palettes and a controlled Rainbow cycle. No full-face opaque SurfaceGui overlays, and don't recolor the pack unless the user specifically asks.

**Phase F. Mode integration:** Bind by pack mutation/state to conveyor, held Tool `Handle`, and placed pack. Ensure it follows the model during moving, rotating and equipping; no changes to tool grip or gameplay logic.

**Phase G. Review:** Test at wide, near, side and overhead angles; verify both front and back, and top/bottom; use real screenshots or videos. Inspect Normal, Gold, Diamond, Rainbow and Blood. Check animation consistency and readability of pack art.

**Phase H. Performance:** Prioritize fewer larger-purpose custom textures, modest emission rate, no duplication, LOD, low-effects option, client-only visuals, cleanup with `Clear()` when changing mutation, no per-frame reparenting, and realistic multi-pack stress testing. Flipbook animation may be disabled at low memory, so base style must still look acceptable without it.

**Phase I. Deploy gradually:** Update only one mutation and one context, get user approval, then expand to others. Do not call it finished based only on script errors/logs passing.

## 11. Testing checklist (non-negotiable)

- Is the aura immediately visible at ordinary gameplay distance?
- Is it actually **around six faces**, rather than stuck on left/right or on top only?
- Is the pack art still visible and legible?
- Are the movement and palette cohesive instead of random particle spam?
- Does Gold look gold, Diamond icy/cyan, Blood crimson, Rainbow a deliberate animated spectrum?
- Does Normal remain unmodified?
- Does the aura follow moving conveyors without trailing/flashing incorrectly?
- Can the player equip/hold the real Tool with the original hold pose/animation intact?
- When the pack is flat on the floor, does the aura follow its actual new orientation and avoid looking like a vertical fire wall?
- Are front/back, side view and overhead all acceptable?
- Does it stop/clean up after purchase, opening, unequip, removal, rejoin?
- Are distance LOD, mobile budget and low-effects option tested?
- Did someone **look at an actual screenshot/video**, not only inspect runtime properties?

## 12. Useful implementation ideas and common pitfalls

**Shape-based six-face emission example:**

```lua
local emitter = Instance.new("ParticleEmitter")
emitter.Texture = "rbxassetid://YOUR_ORIGINAL_TEXTURE"
emitter.Shape = Enum.ParticleEmitterShape.Box
emitter.ShapeStyle = Enum.ParticleEmitterShapeStyle.Surface
emitter.ShapeInOut = Enum.ParticleEmitterShapeInOut.Outward
emitter.Parent = packPart  -- directly on BasePart, not an Attachment
```

This ensures distribution around the box but is **only an emitter placement foundation**, not an entire aura effect.

**Pitfalls observed in earlier iterations:**
- SurfaceGui gradients covering card artwork: rejected outright.
- Brightness and transparent overlays overpowering the main object.
- Bad `Squash` causing giant elongated wisps that extend far above/below packs.
- Low-rate emission from a tiny Attachment causing barely visible effects.
- Hundreds of overlapping particles looking like confetti/smoke.
- Rigid straight beams looking like a wire cage.
- Incorrect coordinate frame for placed vs upright pack.
- Different mutation visuals sharing inappropriate default blue/white colors.
- Updating emission only after a long delayed polling interval rather than observing changes.
- Assuming a published texture is a quality flipbook merely because upload succeeded.
- Not testing at actual player camera perspective.

## 13. Web research / primary references

**Official Roblox references:**
- ParticleEmitter class and property reference: https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter
- Particle emitter guide / flipbook layout: https://create.roblox.com/docs/effects/particle-emitters
- Beams guide: https://create.roblox.com/docs/effects/beams
- Beam class: https://create.roblox.com/docs/reference/engine/classes/Beam
- Six-face box Surface shape: https://create.roblox.com/docs/reference/engine/enums/ParticleEmitterShapeStyle
- Outward/inward emission behavior: https://create.roblox.com/docs/reference/engine/enums/ParticleEmitterShapeInOut
- Volcanic eruption VFX layering tutorial: https://create.roblox.com/docs/tutorials/use-case-tutorials/vfx/create-volcanoes
- Work with particle emitters tutorial: https://create.roblox.com/docs/tutorials/curriculums/artist/work-with-particle-emitters
- Performance guidance: https://create.roblox.com/docs/performance-optimization/design

**Community / broader visual context:**
- Intro to particle VFX: https://devforum.roblox.com/t/introduction-to-vfx-particles/2068650
- Blender mesh VFX tutorial: https://devforum.roblox.com/t/vfx-tutorial-roblox/872437
- Custom flipbook layouts announcement: https://devforum.roblox.com/t/client-beta-optimize-your-particle-animations-with-custom-flipbook-layouts/4005128
- Flipbook documentation/history: https://devforum.roblox.com/t/animated-particles-with-the-particle-flipbooks-beta/1718023
- Community-maintained Brainrot mutations visual reference (not official): https://stealabrainrot.wiki/wiki/mutations/

## 14. Exact starter instruction for the next chat

> Continue the Soccer Card Shop mutation aura redesign using the attached VFX research handoff. The existing V8 PackMutationAuraController and PackMutationAuraPresets are an **unsatisfactory experiment**, not finished work. Study PTL VFX examples and official Roblox guides, develop a clear **cohesive six-sided energy envelope** with intentional art/animation (not random surface particle spam), preserve all existing pack artwork and hold animations, and test one mutation in a controlled workspace prototype from front/back/side/top in conveyor, held and placed orientations. Show or describe the validated appearance before extending it to all mutations. Work in Edit Mode and do not alter unrelated game systems.

**Final lesson:** Stop brute-forcing particle counts and start designing the shape, source texture, movement, and camera readability of the aura first.
