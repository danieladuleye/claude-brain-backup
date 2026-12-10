---
tags: [roblox, terrain, field-tested]
verified: 2026-11-12
status: studio-verified
---

# Terrain Water Is a Separate Layer

Verified 2026-11-12 in Studio playtests while building a dig-a-channel flood system.

## The law

A terrain cell holds a solid (material and occupancy) and, separately, a liquid occupancy. Water is not a material you can write over sand.

- `Terrain:WriteVoxels` with `Enum.Material.Water` into a cell that still has sand leaves the solid as it was. `ReadVoxels` then reports that cell as Sand, so any "is this cell Water?" check fails.
- `ReadVoxels` only reports `Water` for cells with no solid in them (open sea).

## What works

```lua
local channels = terrain:ReadVoxelChannels(region, 4, { "SolidOccupancy", "LiquidOccupancy" })
local solid, liquid = channels.SolidOccupancy, channels.LiquidOccupancy
-- size is #solid, #solid[1], #solid[1][1]
liquid[x][y][z] = 1
terrain:WriteVoxelChannels(region, 4, { LiquidOccupancy = liquid })
```

- The table returned by `ReadVoxelChannels` also carries a `Size` entry. Passing that same table to `WriteVoxelChannels` errors with `Unknown channel id 'Size'`. Copy the channels you want into a fresh table.
- To restore dug terrain between rounds, read `SolidMaterial`, `SolidOccupancy` and `LiquidOccupancy` once at boot and write all three back.

## Flood recipe that held up

Every 0.2s over a small region below sea level: a cell floods if its liquid is under 0.5, its solid occupancy is under 0.7, and a horizontal neighbour or the cell above has liquid. One ring per step gives water that visibly creeps up a dug channel. A 32 x 3 x 39 cell region ran with no errors in solo playtests; not profiled on a weak device.

Related: [[UI Scale Laws]], [[Lua Scope and Rename Law]].
