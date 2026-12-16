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
