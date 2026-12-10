---
tags: [blender, modelling, hard-surface, weapons, tools, coral, export, field-tested]
date: 2026-11-18
---

# Props Set 01: weapons, tools and reef (lessons 2026-11-18)

Claude built Daniel's request: an AK-47, a Glock 17, an RPG-7 with a PG-7V, a claw hammer, a round point shovel, and three coral reef formations. They were made from photo references in Claude's own visible Blender 5.3 window. Files are in `Assets\03 Blender and 3D\Props Set 01`, and each asset has its own `build_*.py`. The shared kit is `propkit.py`, review renders come from `render_review.py` (into `renders\<Asset>\_sheet.png`), the Roblox bake and export is `export_roblox.py` (into `export\<Asset>\`), and references with licences are in `refs\<subject>\sources.json`.

Status: fresh-review cycle 1 scored 3–6/10. Cycle 2 fixed every top defect listed. Daniel has not approved them, and the Studio import is untested.

## Method that worked

- **Measure references; don't eyeball them.** `tools\measure_ref.py photo.png <real_mm> 40 --flip` reads a white-background side photo and prints the silhouette (separate runs for stacked parts) at evenly spaced stations, in mm. Every AK and Glock polygon uses those numbers. Then put the photo behind the model at true scale (`propkit.ref_image`) and check the overlay.
- **Build parts, not one silhouette.** A side profile extruded in one piece makes a flat cookie. Build the receiver, barrel, handguards, magazine and so on as separate pieces at their own widths, each with a live angle-limited Bevel and WeightedNormal. Booleans handle milled cuts, serrations, ejection ports and sight notches.
- **Review the same way every time.** Render 6 angles plus 2 clay-override views into one sheet. The clay views expose form problems that materials hide, such as a shovel dish that reads flat.
- **Get a cold reviewer.** It caught things self-review missed: a boot-shaped magazine, a grey Glock frame, grips with nothing joining them, a square sea-fan card, a mountain-peak rock.

## Measurable mistakes and their fixes

- **AK magazine:** build the centreline as a circular arc (radius about 260 mm) with constant width (about 72 mm). A hand-drawn outline came out as a boot.
- **Joins:** parts butt into the next part. A tang that sits higher than the stock top pokes out as a spike. Extend the receiver back and start the stock inside it.
- **Wood:** linear albedo around 0.19/0.06/0.02 reads as red-brown varnish, while 0.5 and up reads as orange cartoon. Even BANDS read as stripes; use RINGS slightly rotated against the surface to get cathedral grain.
- **Steel:** roughness breakup at 1–2 cm scale reads as camo blotches on a 40 cm part. Keep it fine (about 360 per metre) and narrow (0.27–0.38).
- **Glock:** the frame is black polymer too (albedo about 0.008, roughness 0.68). Grey reads instantly wrong.
- **RPG-7:** one boxy housing joins both grips. The heat shield swells about 15% in the middle.
- **Shovel:** the round point outline is shoulders 105 wide, widest at a third of the way down, then a point. Dish depth about 32 mm plus a pressed centre ridge, a 250 mm socket running into the ridge, a worn band along the whole edge, and chipped paint (`propkit.painted_metal`).
- **Brain coral:** use `|sin(k * smooth noise)|` (noise scale 9, k 58) for meandering grooves about 1/30 of the diameter. Wave rings read as noise.
- **Staghorn:** branches about 15 times longer than they are thick, splaying 30–60° outward with only a small upward bias, and tips fading paler rather than capped in white.
- **Sea fan:** cut the mesh to the fan outline, because the clay view exposes a square alpha card. Export it as its own MeshPart with the RGBA texture; never colour-bake an alpha cut-out.
- **Scatter:** raycast down onto the rock and keep only hits on upward-facing surfaces (normal z above 0.45). Bare rock reads as unfinished.
- **Review camera:** fit the bounding sphere to the vertical field of view, or tall props get cropped.

## Roblox export (`export_roblox.py`)

- Bake colour through Emission (a Diffuse bake goes black on metal), metalness through Emission of the Metallic input, roughness with the ROUGHNESS bake, and normals with a tangent-space NORMAL bake (it captures procedural bump).
- Margin 16 px. Colour and normal at 1024, roughness and metalness at 512.
- Join parts into chunks under 19k tris (the MeshPart limit is 20k). Export at 3.5714 studs per metre (1 stud = 0.28 m).
- Still unverified: Studio import size, SurfaceAppearance hookup and mobile cost. The reef outcrop is about 41k tris across chunks, which is heavy for mobile; decimate the bushes first.

## Tools made

`tools\fetch_refs.py` (Wikimedia Commons with licence and author saved, backs off on 429), `tools\ref_sheet.py`, `tools\measure_ref.py`, `tools\claude_bridge.py` and `claude_live.py` (Claude's own live Blender on 9877), `tools\update-blender.ps1` (weekly portable install with SHA-256 check).
