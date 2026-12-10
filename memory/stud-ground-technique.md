---
name: stud-ground-technique
description: "The measured recipe for classic-stud ground/terrain: Universal vs Studs surfaces on the same colour, thin proud plates, ragged axis-aligned edges, two-layer water."
metadata: 
  node_type: memory
  type: reference
  originSessionId: cda0fda9-32ad-4e3a-89c0-985d70adda05
  modified: 2026-08-21T03:30:26.620Z
---

Measured off Eriol's own `Example` model (73 parts) in Split a Slime, 2026-08-20, after I first
got this wrong by guessing. This is the recipe that makes blocky ground read as ground.
Related: [[roblox-building-doctrine]], [[human-code-style]].

## The surface trick (the thing I missed)

Two different `SurfaceType`s on the **same BrickColor** is what creates texture. Not extra
colours, not extra materials, not rotation.

| Layer | Thickness | Colour | Surface |
|---|---|---|---|
| Ground body | 5.26 | Camo / Pine Cone / Burlap | **Universal** |
| Beach sand | 4.26 | Brick yellow | **Studs** |
| Grass detail x57 | 0.31 / 0.41 | Camo | **Studs** |

Everything is `Plastic`. Separation comes from colour + surface + tiny height steps.

## The stack

- Body slabs and sand share ONE bottom plane. Sand is not a shelf hanging off the edge --
  it is the same continuous ground with a top **exactly 1.0 stud lower**.
- The thin grass plates sit ~0.25 proud of the body top, at **four slightly different heights**
  (tops -0.371 / -0.387 / -0.435 / -0.471). Those micro-steps throw shadow seams; that is the
  whole effect.
- Plate sizes span a huge range in one layer: a few 26-58, more 10-26, many 4-12, and a lot of
  1-5 speckle.

## Ragged edges are axis-aligned

71 of the 73 parts are at **yaw 0**. The irregular shoreline comes from **varying rectangle
sizes and letting them overlap/step**, NOT from rotating parts. I used rotation for
irregularity and it looked wrong. Rotation is for scattered decor (trees, bushes), never for
ground plates.

## Water is two layers

- `Medium blue`, 2.26 thick, transparency 0, **Glue** surface -- the opaque base.
- `Electric blue`, 1.13 thick, **transparency 0.8**, Glue -- sits ~2 studs above it.

Anything below the opaque layer's top is hidden, so island rock only needs to reach a couple
of studs under it.

## Mistakes I made getting here, so don't repeat them

- **Terracing a beach down to the water** produced stadium bleachers. The reference has a
  SINGLE sand level; the drop to water is a face, not steps.
- **Letting sand overhang the rock beneath it.** Any outward-facing mass must never pull back
  inside the layer it supports -- vary it by pushing OUT only.
- Running statistics over a reference map teaches you nothing about how one asset is built.
  Dissect a single model part-by-part instead.
