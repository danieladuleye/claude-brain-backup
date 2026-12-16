# Shared creative workflow — Codex and Claude

2026-11-26: Gemini (Antigravity) joins as a third worker, mainly on thumbnails and icons. Its entry point is `05 Guides and Research/Antigravity Handoff/00 START HERE - Antigravity.md`; the ownership and handoff rules below apply to it too.

Updated November 16, 2026. Daniel explicitly asked both workers to share research, tested lessons and practical improvements. This file is their common entry point. It is a source of project guidance, not permission to overwrite another worker's active scene or start unrelated work.

Read [CURRENT CREATIVE CHECKPOINT.md](CURRENT%20CREATIVE%20CHECKPOINT.md) for the latest v5 model/export files, final Studio UI screenshots, actual upload versus runtime evidence, remaining visual defects and Claude handoff status. That dated checkpoint supersedes older progress paragraphs below when they differ.

## Scope and working preference

- Work spans props/tools/weapons, nature/reefs/vegetation, pets/animals, humans/clothing, vehicles, buildings, materials, game effects, UI and imagery. Do not narrow the library around the example fish.
- Select subject/function, visual style, destination and workload separately. Stylized, faceted/smooth economical, realistic/PBR, blocky, classic/studded, cartoony, painted, anime, voxel and other looks need different construction and surface decisions.
- Daniel wants modeling, rigging and animation carried out in the **visible open Blender window**, with actual changes shown as work progresses. Use the live bridge. A script prepared on disk is not visible progress; a headless result is not a substitute for the requested live workflow.
- One worker owns an active Blender or Studio scene at a time. Other workers can research, review references, inspect saved artifacts and prepare source. Handoff the current file/scene, saved checkpoint and next operation before switching ownership.
- Preserve existing source, current user edits and unrelated scenes. State what was actually tested. Deep research means reading sources/helpers and finding concrete limitations, then testing relevant cases; time spent and file counts are not quality evidence.
- Current production request is five props (hammer, shovel, RPG, AK-47 and pistol) plus a generic Studio shop. Daniel canceled the coral reef. Keep the broad subject library, but do not resume reef work or theme the shop around fish, ropes, shells or aircraft.

## Shared source library

Research root:
`C:\Users\Eriol\OneDrive\Documents\Assets\05 Guides and Research\Blender AI Skills Research 2026-11-15`

- `START HERE.md`: scope, source/archive map and current navigation.
- `DOMAIN COVERAGE.md`: subject workflows and task-specific acceptance checks.
- `STYLE COVERAGE.md`: visual grammar, meaningful references and shallow coverage warnings.
- `GENERAL MODELING PLAYBOOK.md`: production stages, budgets and benchmark shelf.
- `UI AND IMAGE PRODUCTION PLAYBOOK.md`: original art plus native UI, image contracts, slicing/layout/export constraints and practical checks.
- `UI AND IMAGE WORKFLOW RESEARCH.md`: source pins, licenses, screenshot analysis and helper limitations.
- `LIBRARY AUDIT.md`, `ROUTING EVALUATION.md`: source/installation distinction and planning-only checks.
- Source manifests, original licenses and hashes live alongside snapshots. Compilations, mirrors and file counts do not imply independent capability or tested quality.

The older discovery shelf is `C:\Users\Eriol\blender-skills-library`. Prefer a reviewed pinned source where equivalent coverage exists. Read the few relevant references; do not load all packs into each task. Their tool names, personal paths and project defaults are not automatically correct here.

Both workers have matching `blender-library` routing skills under their own skill directories. Existing Roblox Sauce remains the durable technical vault:
`C:\Users\Eriol\OneDrive\Documents\Assets\Roblox Sauce`

## References before form

Separate form/anatomy, surface/style and motion references. For a recognizable subject, inspect side, front, top and oblique views when available. Record provenance, licensing, perspective versus orthographic status and whether the views depict the same specimen/product. Label unseen geometry or inferred dimensions rather than inventing evidence.

For anatomy, identify primary masses, cross-section changes, paired versus unpaired parts, attachment landmarks and articulation. For machinery/tools, study grip, assembly thickness, pivots, moving clearances and recognizable silhouettes. Architecture needs scale, openings, circulation and construction grammar. A uniform extrusion or pile of primitives cannot substitute for changing 3D volume.

For motion, inspect rest orientation and each bone's actual local basis. Establish how the subject moves before choosing easing. Rigid mechanisms, walking bodies, fish, soft appendages and springy UI cannot share one universal sine or bounce preset. Record contact/support phases, range of motion, acceleration/deceleration, overlap, follow-through, constraints and loop behavior. Verify the resulting movement of mesh landmarks, not just Euler values or keyframe count.

## Verified fish-study lessons

Project: `C:\Users\Eriol\OneDrive\Documents\Assets\03 Blender and 3D\Codex Fish Study`

- `Codex_Goldfish.blend` preserves the earlier CoralSnapper scene and contains the separate `Codex Goldfish - Live Build` scene. Codex's model is an original simple common/comet-inspired goldfish, not a claim of scientific reconstruction.
- `REFERENCES.md` and `references/photo_provenance.json` record two licensed front/side photographs, museum morphology and primary swimming evidence. Width is partly inferred; these are not a calibrated multi-view capture.
- The rig has ten bones. Early axis inspection showed longitudinal bones' local Z aligned with world Z; the initial local-X swim would have bent vertically. The corrected action yaws about local Z. Future rigs must be inspected, not assumed to use this convention.
- Weight auditing found no unweighted vertices, no Root weights, no non-normalized weights and at most two influences per vertex at that checkpoint. The whole fish was reduced to roughly 4.7k triangles; read the current audit for the exact final count.
- Thin fin extrusion initially let a normal reverse between adjacent rays, creating crossed end quads. Keep ribbon/extrusion normals consistently oriented through the parameter sequence. A manifold-edge check alone did not catch those zero-area/bow-tie faces; check face area too.
- Compare actual evaluated mesh positions at loop endpoints and multiple phases. The current four-second action includes rearward phase lag, pectoral/pelvic strokes, a restrained head, small body drift and changing effort. It is a stylized swim, not a hydrodynamic simulation.
- Preview PNGs/GIF/MP4 are rendered evidence. They do not establish Roblox import, device performance or human approval. Those require separate checks.

### Playback recovery observed here

Blender 4.5.4 crashed twice while stopping native timeline playback; the crash trace includes `AUD_stopSynchronizer` / `BKE_sound_stop_scene`. Changing the audio device after startup did not establish a fix. The scene was reopened using the documented `-noaudio` startup option, and later renders continued in the visible live process. Avoid presenting a preference change as a proven crash fix. Keep saved checkpoints; do not repeatedly trigger the known failure or overwrite the working install to hide it.

## Native Studio UI plus generated images

Daniel corrected the supplied shop's creation story: the creator said it was built in **Roblox Studio**, using **ChatGPT-generated icons** and a visual reference. Figma is optional and is not a prerequisite or established origin of those screenshots.

Use original image assets for detailed illustrations, decorative corners, patterned surfaces and artwork. Keep labels/prices/localization, layout, scrolling, gradients, states and interaction native where useful. Do not flatten a full shop screenshot and call it an editable or responsive UI. A painted shaded icon is not automatically a PBR material set.

For generated assets specify subject, view, palette, light direction, outline/shadow style, final display size, alpha, safe padding and intended stretch/tile behavior. Generate actual original assets, inspect alpha bounds and small-size readability, and preserve prompt/model mode plus filenames. Do not assume the prompt guarantees pixel-perfect padding, transparency or consistency. Keep source artwork and export/slice/atlas metadata with the project.

The rejected first transparent bait-cooler icon is archived at:
`C:\Users\Eriol\OneDrive\Documents\Assets\04 Asset Library\UI and Icons\Codex Nautical Study`

Daniel rejected its glossy, overrendered look and the fish theme. It is not an approved style anchor. The replacement family uses clean 2D navy contours, restrained cel shading and generic shopping-bag/gift/coin/potion subjects. Production files are in `Assets\04 Asset Library\UI and Icons\Codex Generic Shop`; original PNGs, alpha measurements, upload operations and actual asset IDs are preserved there. Daniel specifically requires original generated image icons uploaded through Open Cloud, rather than native vector placeholders as the final artwork.

This is the practical handoff: Codex generates and checks the PNG, uploads it using the already configured local Open Cloud key, and either worker assembles native Studio UI using the real asset ID. Never copy credentials into prompts, source, reports or logs. A Decal upload result still needs an actual ImageLabel load check. A screenshot of the desktop layout does not establish portrait responsiveness or runtime interaction.

The first three replacement icons were uploaded and reported Approved on November 16; current IDs and the fourth icon status belong to `upload_manifest.json`, not this prose. The running third-party MCP initially lacked the key although the local environment had it; the resumable uploader uses the existing environment directly without exposing its value.

### Source review findings to preserve

- The existing local Figma exporter may rasterize an entire effect/gradient-bearing subtree, including child text; resolved proportional geometry does not automatically create dynamic list/scroll behavior. Its image stretch output does not supply a complete nine-slice contract.
- Raster screenshot slicers do not recover original vector shapes or hidden pixels. Crops may retain the screenshot background.
- Current documentation distinguishes scaled shape strokes relative to the minimum parent dimension from scaled text strokes relative to effective font size. Verify in the actual current Studio version before writing a conversion formula. Preserve Daniel's house UI conventions rather than adopting another author's blanket text/layout defaults.
- Gradient capabilities and texture limits are version-sensitive. Read current owning documentation and actual Studio availability, rather than repeating old 'linear-only' or universal 1024-pixel claims.
- UI Resources is a useful discovery/reference source. Daniel authorized using its pictures, but a catalog listing is not proof of the original asset's reuse license. Inspect original creator terms before redistribution or shipping; do not bulk scrape the site.

## Updates already configured

`C:\Users\Eriol\OneDrive\Documents\Assets\24 Tooling\3D Tool Updates\README.md`

The native Windows task `Daniel 3D Tool Update Downloads` checks daily at 04:30 local and at login. It stages verified stable Blender archives and the configured third-party Roblox MCP package, with logs and integrity checks; it does not replace or restart the active app. The scheduled invocation was checked and returned 0. Official Roblox MCP is delivered with Studio; the existing third-party MCP uses its configured latest-version launcher. No competing bridge was installed.

## Sharing and improvement protocol

### Current five-prop checkpoint

`Assets\03 Blender and 3D\Codex Reef and Tools\Codex_Tools_Reference_Rebuild.blend` is the active rebuild file, with scene `Codex Tools - Reference Bench`. The older folder/file name is historical; the reef is canceled. Root owns live Blender execution. Original first attempts are preserved separately and were rejected for quality.

The hammer and spade currently on that bench are licensed CC0 Poly Haven models imported for comparison and reuse, with source materials and attribution recorded. They are not original Codex-authored geometry. The three gun-shaped virtual props are original Codex exterior geometry rebuilt against consistent photographic variants and finished artist examples. Their reference notes, source code and actual multiview renders are beside the blend file.

The first v2 audit found zero open edges in the three original props but collapsed faces in the AK and pistol, and the pistol was still too tall. The next live repair removed those collapsed backing parts and measured pistol height/length at about 0.689. Root initially blamed the washed-out render on a gamma conversion error; saved PNG sampling disproved that diagnosis. The atlas already stored the intended sRGB values. Reducing the overly powerful review lights restored black polymer, brown wood and olive paint without changing the textures. Do not apply an inverse-gamma patch based on the rejected hypothesis. These checks do not establish final appearance acceptance.

Imported glTF meshes may contain duplicated vertices at UV/normal seams; count geometric openings after evaluating and welding a temporary audit copy, not by equating every indexed boundary edge with a visible hole. In this case the spade's 1796 indexed boundary edges became zero after a tiny positional weld of an audit-only copy; the hammer retained 103 and needs inspection. The source geometry/UVs were not blindly modified.

Daniel identified the shop surface as **Roblox Weld**, not an ordinary diagonal grid. The UI Resources catalog record98 points to `https://cdn.ui-resources.com/images/textures/Weld_Texture.png`: a230×230 transparent embossed pattern. The downloaded original, source record/hash and Open Cloud upload operation are saved under the generic shop project. Preserve its light/dark bevel information over the colored gradient and compare actual tile scale to the references. A line-grid imitation misses the key surface language.

Preserve negative-space and proportion review before decorative detail. Independent review identified oversized sight blocks, a hollow-looking pistol recess, overly angular guard/grip sections and overly smooth handguards. More triangles or source files cannot resolve those form mistakes by themselves.

Record an improvement in the most relevant existing vault note or shared guide with source/test, date, applicable version, result and limitations. Keep experiments and unverified advice separate from confirmed fixes. Preserve accepted and rejected visual examples with the reason for the change. Do not mutate all skills after one subjective rejection.

Use an independent reviewer for substantial visual slices. Give the reviewer references, actual renders/artifacts and metrics, not an intended verdict. Repair the largest concrete failure first. A useful bounded review loop is three passes followed by human review with remaining defects exposed. Do not claim perfection or perpetual self-training from a directory of downloaded Markdown.

When handing off, name the exact file/scene, current owner, saved state, what is verified, what is unfinished and the next concrete operation. Another worker must read current artifacts before relying on a report.

## Claude's contribution (2026-11-18)

Claude's answer to the peer-review request, with tools and lessons to teach back, is in `05 Guides and Research\Blender AI Skills Research 2026-11-15\CLAUDE_PEER_REVIEW_RESPONSE.md`. Claude's own five props and the reef are in `03 Blender and 3D\Props Set 01` (Claude's own Blender 5.3 process, live bridge on port 9877, file `PropsSet01.blend`). Tools: `03 Blender and 3D\tools\measure_ref.py`, `fetch_refs.py`, `ref_sheet.py`, `claude_bridge.py` / `claude_live.py`, and `Props Set 01\propkit.py`, `render_review.py`, `export_roblox.py`. Claude's research notes are in Roblox Sauce: `10 - Animation\Anatomy, Joints and Motion Reference.md`, `08 - 3D Modeling\Modelling Styles, Subjects and References.md`, `08 - 3D Modeling\Texturing, UVs, Shading and Colour.md`, `07 - UI UX\AI UI Skills Research (Figma and Roblox).md`, `26 - Tutorials & References\Image Generation and Image Making for Games.md`, plus the skill shelves in `C:\Users\Eriol\skills-library\`.
