---
name: gojo-moveset-remake
description: "Gojo Blue/Red/Purple remake built 2026-11-19 in unsaved Place1 from the \"gojo test\" place (118839085848024); layout, scope, what is unverified."
metadata:
  node_type: memory
  type: project
  originSessionId: 5fc384cd-0780-41b4-999d-6199b20763a4
  modified: 2026-11-19T11:44:01.089Z
---

Built 2026-11-19 in unsaved **Place1** (placeId 0). Source of anims and sounds: "gojo test" place 118839085848024 (R6). Daniel narrowed scope mid-task: "js red blue purple for now"; the old kit felt "sticky and gluey and jittery... not flowy". No M1, dash, barrage or Void yet.

**Why:** he wants the moves to feel fluid and immersive, and he told me to "run wild" on the feel.

**How to apply:**
- Layout: `ReplicatedStorage.Gojo` (Config, Path, Remotes Cast/Fx/Feedback/Aim, Sounds, Fx particle templates), `ServerScriptService.Gojo` (Status, Ragdoll, Damage, Abilities, Characters, Dummies), `StarterPlayerScripts.Gojo` (Juice, Effects, Visuals, Popups, Hud, Caster), `StarterGui.GUI.Moves` (Edit-mode HUD in his old Buttons style), `StarterPlayer.StarterCharacter` (R6, his own avatar applied on spawn), `Workspace.Dummies`.
- Every tuning number is in `Gojo.Config`. VFX templates are editable parts with emitters (attributes: Emit, Delay, Wake).
- The pattern is in the vault: `15 - Combat/Smooth Ability Projectiles.md`.
- 2026-11-19 correction: a particle-only orb "isnt even a ball, just particles flying around". Techniques need a solid visible body: Neon Heart, a semi-transparent Neon Core and a ForceField Shell as Ball parts, with particles only as accents. He also expects the world to react, so attract, repel and erase now act on voxel rubble in a `Workspace.Destructible` blockout arena (Destruction module). This narrows the older "particles, not meshes" VFX rule: plain Ball parts are fine when the thing is canonically a sphere.
- 2026-11-19 later rounds:
  - "i didnt ask u to reuse vfx": study his old VFX for the METHOD, never copy it in.
  - "look at references from the jjk show": pull real episode frames (Bing image search in the browser pane) before designing anything canon.
  - "nail that 3d look": particle layers plus ForceField shells. The vault note has the recipe.
  - "sticks to the hand as if welded": orbs ride springs.
  - Blue is steerable after release and recast crushes it early.
- 2026-11-19, the place grew into a four-moveset arena:
  - **Gojo:** Blue, Red, Purple, Infinity (F), Unlimited Void (G).
  - **One For All:** Delaware, Detroit, Manchester, Full Cowl.
  - **Laser Eyes:** Heat Vision, Volley, Overload, Optic Burst.
  - **Galaxy:** Starfall, Black Hole, Supernova, Comet.
  - Q switches moveset. Server set modules live in `Gojo.Modules.Sets`, client renderers are `OFAFx`, `LaserFx`, `GalaxyFx` and `DomainFx` on `SetKit`. A `Pitcher` dummy throws bricks at you (chat `!pitch` toggles it).
  - Every move passed an Edit-mode harness. Only Blue, Red, Purple and Infinity have been seen in his live tests.
- 2026-11-19, after that:
  - He thought Delaware Smash wasn't Deku's. It is (vs Todoroki, and Air Force), but my version used Gojo's Red pose and a charge orb, so it read as Gojo. Rebuilt as a quick flick with a clear air blast. Lesson: borrowed animations carry their source character's identity.
  - "keybinds bottom right vertical like games usually do": the HUD is now a vertical row stack (key chip, name, cooldown sheet) with the ultimate meter on top, and the switcher at the bottom middle. It's lifted above the jump button on phones.
  - Ultimates: G (pad D-pad up) awakens once the meter is full. The meter fills from damage dealt, and `!ult` fills it in Studio. Every move gets a `.ult` override table merged by `Config.forPlayer`. Gojo's ultimate adds Unlimited Void on V.
  - He tested `!ult` and Max Blue live with no errors.
- 2026-11-19, later:
  - "the vfx is also meant to change in the ultimate": ultimates now have their own templates (`<Name>Ult`), chosen by `Effects.v(name, cfg)`. Gojo's get extra layers (dark core, lightning, ring), while OFA, Laser and Galaxy are recoloured by brightness (red-hot, solar, gold and cyan).
  - New movesets: **Thunder God** (Thunderbolt, Flash Step, Chain Lightning, Storm Call; ultimate "God of Thunder") and **Gravity** (Zero Gravity, Gravity Crush, Debris Storm, Anti-Gravity; ultimate "Singularity").
  - Lightning is drawn as jagged neon cylinder segments rebuilt every 50ms.
  - He keeps asking for more movesets. Saitama is done; Chrono (time stop) is still the next idea on file.
- 2026-11-19, Saitama (One Punch Man) moveset added. The moves are Normal Punch, Consecutive Punches, Side Hops and Table Flip. Its ultimate, "Serious Mode", turns them into Serious Punch (held wind-up, then a 260-stud air tunnel that pierces Infinity), Serious Barrage, Serious Side Hops (a ring of afterimages) and Serious Table Flip.
  - Server code is `Sets/Saitama`, the client renderer is `SaitamaFx`, and the effects are white air and dust with no lightning.
  - Edit-mode harness passed. Not yet seen in a live test.
- 2026-11-19 bug: Thunder and Gravity had no Awaken, Gather or Aura templates, so the aura threw every frame. Missing templates now warn once and fall back to Gojo's. Lesson: every new moveset needs those three templates.
- Unverified: whether he likes the feel, anim ownership if published elsewhere, and ragdoll on players. Next asks will probably be M1s, dash or Void. The old code for all of them is in the gojo test place.
