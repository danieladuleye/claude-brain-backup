---
tags: [roblox, liveops, card-shop]
status: community-observation
verified: 2026-11-01
---

# Card shop prototype goal and research

Label: Community observation plus our own playtests. Aggregator and guide sources, not telemetry. Create Pottery could not be found by that title.

## Player promise

Rip packs, build your own soccer card shop, and ring up the customers who come for your cards. Solo complete, on one plot.

## Prototype goal

A stranger can play 15 minutes alone with no explanation from us: first pack, first sale, first furniture, first upgrade, wants to come back.

- Primary measure: share of new players who complete their first sale (tutorial funnel steps exist via `Telemetry.Onboarding`).
- Guardrails: no script errors in a session, customers never stuck, save round trip holds.
- Rollback: unpublished until Daniel publishes. Stores `CardShop_studio2` and `CardShop_v2`.

## What the research changed

- Make Rugs! ([bloxodes guide](https://bloxodes.com/articles/make-rugs-beginner-guide), [RoTrends](https://www.rotrends.com/game/10769798178/Make-Rugs)): skipped steps cost value, and the sale is accepting a customer's offer. Ours: perfect-change tips, and bargain hunters.
- Pokemon TCG Pocket ([Serebii](https://serebii.net/tcgpocket/preview/), [The Pokemon Company](https://corporate.pokemon.co.jp/en/topics/detail/t-28/)): the tear matches your finger, opening is ceremony. Reviews flag slow openings as friction, so ours can always be clicked through.
- My Card Shop! and Card Shop Friends ([Mr Guider](https://www.mrguider.org/roblox/my-card-shop-codes/)): pricing, codes, day cycle and co-op are the common extras. Candidates after the goal is met.

## Confirmed in Studio

- FBX from Blender: author with Blender Z up and export `axis_forward=-Z, axis_up=Y`, or the mesh lands lying flat in Roblox.
- Recalculate normals before export. Blender previews hide flipped faces, and Roblox shows them as see-through.
- Roblox caps a mesh near 20k triangles; state meshes are a simple way to animate a pack without a skinned rig.
- A BillboardGui with `AlwaysOnTop` plus `Adornee` plus a scale Size did not render here, while pixel size and `StudsOffset` did. Cause not isolated.
