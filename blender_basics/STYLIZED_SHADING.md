# Stylized shading and texturing in Blender 4.5: how to avoid the "default Blender" look

Why this exists: Daniel's feedback was "flat Principled base colours, bevel on every edge, default lighting, AI slop". This note covers what stylised game artists do instead, with node recipes you can script in bpy.

## Sources
1. 80.lv, *Texturing Stylized Game Assets with Ucupaint for Blender*: layered hand painting, layer masks and curvature masks. https://80.lv/articles/tutorial-texturing-stylized-game-assets-with-ucupaint-for-blender
2. 80.lv, *Creating Stylized Textures for Games*: the stylised painting order (base, gradient, AO, edge light). https://80.lv/articles/tutorial-creating-stylized-textures-for-games
3. 80.lv, *Procedural Blender Shader with Hand-Painted Look*. https://80.lv/articles/tutorial-procedural-blender-shader-with-hand-painted-look
4. 80.lv / Joakim Tornhill, *Blender Guide: Procedural Wear from A to Z*: Pointiness and AO wear masks. https://80.lv/articles/blender-guide-procedural-wear-from-a-to-z (full guide now at blenderinsight.com)
5. 80.lv, *Make Any Texture Look Painterly in Blender*. https://80.lv/articles/tutorial-how-to-make-any-texture-look-painterly-in-blender/
6. Vespora (ArtStation), Genshin stylised prop series, done entirely in Blender 4.4. https://vespora.artstation.com/projects/AZKE3z
7. Blender Manual, *Render Baking*: Vertex Colors target, AO and Combined bakes. https://docs.blender.org/manual/en/dev/render/cycles/baking.html
8. Typhomnt, *Making an NPR Shader in Blender*: colour-ramp light banding. https://typhomnt.github.io/post/blender_npr
9. Blender Studio, *Game Asset Creation* course: bake to texture for games. https://studio.blender.org/training/game-asset-creation/

I read sources 1–5 and 7–8 only through search summaries; I did not pull frames or transcripts. The node values below are my own synthesis of standard practice, and they are starting points to tune by eye.

---

## 0. The "default slop" tells to avoid
- One Principled BSDF per part with a single flat Base Color, Roughness left at 0.5 and no texture input.
- A Bevel modifier (or a bevel on every edge) on everything, so every prop looks like soft plastic. This is a hard-surface and realism habit, not a stylised one.
- Saturated "pure" colours (1,0,0), (0,1,0) and grey 0.8. Real stylised palettes are slightly desaturated, warm in the lights and cool or hue-shifted in the shadows.
- No value variation inside one material: no top-to-bottom gradient, no AO darkening in crevices, no light edges.
- The default scene: one point light, a grey world, the AgX default with no look, and a flat front-on camera.
- Shiny specular on wood, stone or cloth. Stylised props usually have Roughness of 0.7 to 1.0 and Specular IOR Level near 0.2 to 0.3.
- Every copy of a repeated object (planks, rocks, leaves) has exactly the same colour.
- Procedural noise at photographic scale, which reads as "realistic dirt" on a cartoon object. Stylised noise is large, blobby, and stepped through a Constant-interpolation ramp.

## 1. Stylised colour principles (apply to everything)
- The stylised look comes from three things: (a) a gradient from dark bottom to light top, (b) dark crevices (AO) and (c) light silhouette edges (edge highlight). Hand-painted artists paint exactly these three layers on top of a base colour (source 2).
- Hue-shift: shadows go toward blue or purple and get more saturated, while highlights go toward yellow or orange and get less saturated. Never darken with pure black.
- Keep 3 to 5 colours per material, and step them with ramps rather than using smooth realistic gradients.

## 2. Procedural stylised material (bpy recipe)
Graph: one Principled BSDF (or Emission/Diffuse for unlit-ish looks) fed by a colour stack.

```
TexCoord.Object ─► Mapping ─► NoiseTexture(Scale 3-6, Detail 0-2, Roughness 0.5)
      └─► Fac ─► ColorRamp_A (Constant, 3 stops: dark/base/light variants of base hue) ─► COLOR_BASE

Geometry.Normal ─► SeparateXYZ.Z ─► MapRange(From -1..1 → 0..1) ─► ColorRamp_TopDown (Linear: 0.0 = shadow tint, 1.0 = highlight tint)
COLOR_BASE ─► MixRGB/Mix(Color, blend=MULTIPLY or OVERLAY, Fac 0.4-0.6, B=TopDown) ─► C1

AmbientOcclusion(Distance 0.2-0.5, Samples 16, Only Local off).AO ─► ColorRamp_AO (Constant or tight Linear 0.3→0.6, black→white)
C1 ─► Mix(MULTIPLY, Fac 0.5-0.8, B = Mix(AO_ramp → AO tint colour e.g. desaturated purple)) ─► C2

Geometry.Pointiness ─► ColorRamp_Edge (Linear, stops ~0.50 black / ~0.55 white)   [Cycles only]
   (EEVEE alternative: Bevel node(Radius 0.02) · Normal → VectorMath DOT with Geometry.Normal → 1-x → ramp)
C2 ─► Mix(SCREEN or ADD, Fac 0.3-0.5, B = edge-highlight colour, mask = Edge ramp) ─► FINAL_COLOR

ObjectInfo.Random ─► ColorRamp_Var (Linear, ±5-10% hue/value spread) ─► Mix(MULTIPLY, Fac 0.3) into COLOR_BASE   (per-object variation)
   alt: HueSaturationValue(Hue 0.5 ± Random*0.04, Value 1 ± Random*0.1)

FINAL_COLOR ─► Principled.Base Color ; Roughness 0.8 ; Specular IOR Level 0.25 ; Metallic 0
```
Notes:
- Pointiness works only in Cycles and depends on mesh density, so add a few support loops or bake it. When you need EEVEE or a bake, use the Bevel-node dot-product trick (it renders in Cycles), or bake a curvature/AO map once.
- The AO node in EEVEE needs `scene.eevee.use_gtao = True` (in 4.2+ it is the "Horizon Scan / fast GI" settings), and that only affects the shader node in Cycles. Bake it for Roblox anyway (section 6).
- Voronoi (F1, Scale 4-10) through a Constant ramp gives stylised stone patches and scales. Voronoi "Distance to Edge" through a ramp gives cracks and tile seams.
- Wood: Wave Texture (Bands, Distortion 2-4, Scale 2) on stretched Object coordinates, then a 3-stop Constant ramp.
- bpy node identifiers: `ShaderNodeTexNoise`, `ShaderNodeValToRGB` (ColorRamp; set `.color_ramp.interpolation='CONSTANT'`), `ShaderNodeMix` (`data_type='RGBA'`, `blend_type='MULTIPLY'`), `ShaderNodeAmbientOcclusion`, `ShaderNodeNewGeometry` (outputs `Pointiness`, `Normal`), `ShaderNodeObjectInfo` (`Random`), `ShaderNodeSeparateXYZ`, `ShaderNodeMapRange`, `ShaderNodeBevel`, `ShaderNodeVectorMath` (`operation='DOT_PRODUCT'`), `ShaderNodeTexVoronoi` (`feature='DISTANCE_TO_EDGE'`), `ShaderNodeTexWave`, `ShaderNodeHueSaturation`, `ShaderNodeVertexColor` (Color Attribute).

## 3. Hand-painted texturing in Blender (sources 1, 2, 6)
Order the artists use:
1. UV unwrap, then bake AO and curvature (or Pointiness) to images first, to use as guides and masks.
2. Fill flat base colours per material ID on an Image Texture (2048 or 1024).
3. Add a gradient map: darker at the bottom and lighter at the top, either by painting large soft strokes or by baking the top-down gradient from section 2.
4. Multiply the baked AO in at about 50%, tinted toward a cool hue, then paint over it to clean up.
5. Paint edge highlights: thin, light, warmer strokes on the convex edges facing the light, guided by the curvature mask. This is what sells "hand-painted" without geometric bevels.
6. Add a few brush-stroke details (wood grain, chips, cracks), deliberately sparse and large.

In Blender, do this in Texture Paint mode or with Ucupaint layers (masks, blend modes). For scripting, build the layers as nodes (section 2), then bake them to one image (section 6) and optionally paint touch-ups on top.
- Painterly filter (source 5): offset the texture lookup with a small noise (`UV + (Noise.Color-0.5)*0.02`), or use Voronoi cell colours as UVs, to get brushy clumps.

## 4. Vertex-colour workflow (low poly, Roblox-friendly)
- Store colour in a Color Attribute (`mesh.color_attributes.new("Col", 'BYTE_COLOR', 'CORNER')`) so each face can have flat colours without UVs.
- Material: `ShaderNodeVertexColor(layer_name="Col") → Principled.Base Color`. You can still multiply AO or gradients on top and bake them back into the colour attribute (bake target `'VERTEX_COLORS'`, Blender Manual) so the AO is stored per vertex.
- Script it: loop over faces and set the colour per corner using face normal Z (gradient), Object Random (variation), or a baked AO value.
- Roblox caveat: check how current Roblox MeshParts handle imported vertex colours before relying on them. The safe default for Roblox is one baked TextureID per mesh (section 6). If you use vertex colours, also bake them to an image as a fallback.

## 5. Lighting a stylised asset render
- World: a soft solid colour or a low-strength HDRI (Strength 0.5-1.0). Use a slightly blue or tinted world colour, never neutral grey 0.05.
- Three-point lighting with Area lights:
  - Key: Sun or Area, warm (about 1.0, 0.9, 0.75), 45° side and 45° up. Sun Strength 3-4, or Area 500-1000 W at 3 m.
  - Fill: on the opposite side, cool (0.7, 0.8, 1.0), 25-40% of the key, large and soft.
  - Rim: behind and above, warm or white, strong enough to draw a light edge on the silhouette.
- EEVEE (4.2+ "EEVEE Next"): turn on raytracing / horizon scan for AO, set soft shadows with Light radius 0.5-1 or Sun angle 3-10°, and keep shadow resolution high.
- View transform: AgX with the `Base Contrast` or `Medium High Contrast` look, or `Standard` for punchy flat cartoon colours (Standard keeps the authored colours closest to what appears in Roblox). Avoid AgX with no look, which washes stylised colours out to grey.
- Camera: focal length 50-85 mm, a 3/4 view slightly from above, and a ground plane or gradient backdrop. Never render the default front-ortho grey.

## 6. When to bevel
- Bevel when the style is chunky cartoon or hard-surface (cars, metal props, toy-like objects). Use 1-2 segments, only on the edges that face the light and the silhouette edges, and add a Weighted Normal modifier.
- Do not bevel low-poly or faceted stylised work (rocks, trees, the blocky Roblox pet/pack style), or anything hand-painted. There the edge highlight is painted into the texture, which keeps the geometry crisp and cheap.
- Never bevel every edge with the same width. Stylised artists vary the width, bigger on main forms and none on small details.
- For Roblox, geometry bevels cost triangles. A painted or baked edge highlight gives the same read for free.

## 7. Baking to one texture per mesh (for Roblox)
Script order (Cycles, Blender 4.5):
1. Join the parts into one mesh, or give them one shared UV atlas. Run Smart UV Project (angle 66, island margin 0.02) or do a proper unwrap.
2. Create the image `bpy.data.images.new("Bake_Albedo", 1024, 1024)`. Add an Image Texture node in every material slot pointing to that image, and make it the active node (`nodes.active = img_node`), but do not connect it.
3. Set `scene.render.engine='CYCLES'`, `scene.cycles.samples=16-64`, and `scene.render.bake.margin=8`.
4. For the albedo with AO and highlights baked in, use `bake_type='EMIT'`: temporarily route FINAL_COLOR into an Emission shader and the Material Output, then run `bpy.ops.object.bake(type='EMIT')`. This captures every procedural layer, including the AO node and Pointiness, exactly as shown. A DIFFUSE bake with only COLOR checked also works, but it skips shader AO tricks.
5. Optional extra: bake AO separately (`type='AO'`) and multiply it into the albedo if you want baked occlusion.
6. Save it with `img.filepath_raw=...png; img.file_format='PNG'; img.save()`. Then switch the material to the image only, and export FBX for the MeshPart TextureID / SurfaceAppearance ColorMap.
- Roblox does no lighting beyond its own, so bake the stylised gradient, AO and edge lights into the colour map. Keep emissive and specular out of it.

## 8. Checklist before calling a stylised asset done
- [ ] Each material has at least base, gradient, AO, edge highlight and variation layers, not a flat colour.
- [ ] The palette is hue-shifted, with no pure RGB primaries.
- [ ] Bevels are used only where the style calls for them.
- [ ] The render uses warm key, cool fill and rim lights, a tinted world, and an AgX look or Standard.
- [ ] The albedo is baked to a single texture for Roblox and checked unlit (Flat or Emission view).
- [ ] Run `blender-asset-qa`.
