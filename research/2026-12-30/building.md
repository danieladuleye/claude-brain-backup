# Building / environment art notes (2026-12-30)

## Rules of thumb
- Modular kits: pick one grid (Roblox sample uses 7.5-stud move snap, 45 degree rotate snap) and make every wall, floor and trim piece a multiple of it; pivots on a grid corner.
- Texture with tileable materials + trim sheets so many pieces share few textures; props should match the kit palette.
- Blockout first (grey parts, play-test scale and sightlines), then swap in kit meshes, then props, then lighting.
- Lighting: Technology = Future for punctual lights and shadows; EnvironmentDiffuseScale/SpecularScale near 1 for good metal reflections; use Atmosphere, a matching Sky, ColorCorrection and subtle Bloom. Light-to-dark contrast guides the player.
- Terrain: paint broad shapes, blend materials at edges, use custom material slots (Terrain:SetMaterialSlot) for a unique look.
- Performance: reuse meshes (instancing), collision fidelity Box/Hull for props, CanCollide/CanQuery off on decor, StreamingEnabled with Model streaming modes.

## Links
- https://create.roblox.com/docs/tutorials/3D-art/assembling-modular-environments
- https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets
- https://create.roblox.com/docs/tutorials/curriculums/environmental-art/construct-your-world
- https://create.roblox.com/docs/tutorials/building/environments/enhancing-indoor-environments
- https://create.roblox.com/docs/tutorials/3D-art/enhancing-outdoor-environments-with-future-lighting
- https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture
