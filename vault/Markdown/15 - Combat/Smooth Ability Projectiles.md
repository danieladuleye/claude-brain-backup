# Smooth ability projectiles (no jitter, no glue)

Status: implementation pattern, built 2026-11-19 for the Gojo Blue, Red and Purple remake (Place1). Daniel's own playtest ran with no script errors; he has not yet graded the feel.

## Why the old Gojo kit felt sticky and jittery
Found by reading the old place's `GojoServer`:
- The server moved the VFX parts with `CFrame` every Heartbeat. Clients only see that at network rate, so orbs stepped instead of gliding.
- The server rescaled every `ParticleEmitter.Size` every frame to "grow" the orb. Each change replicates, which is heavy and also steppy.
- The caster sat at `WalkSpeed = 0` through 4 to 10 second clips, and the client blocked all input while `isCasting`.
- Camera shake was a fresh random offset each frame, which reads as jitter, not impact.

## The pattern
1. **Server owns timing, cooldowns and hits only.** It never creates or moves a VFX part.
2. **Every projectile is a straight path off one shared timestamp:** `origin + dir * speed * (GetServerTimeNow() - t0)`. One shared `Path` module is used by the server hitbox and by every client's renderer, so visuals and hits agree.
3. **Clients render on RenderStepped** from that formula. Early stops (a wall hit) are sent as `(id, stopPos, stopTime)`.
4. **The caster predicts everything on the press:** animation, hand orb, slow and camera. The server confirms with Accept or sends Reject or Cancel to roll back. At launch the hand orb blends onto the server path over about 0.14s instead of popping.
5. **Slow, never freeze:** cast slow (30 to 50%) plus smooth turn toward the aim (`Lerp` with `1 - exp(-14 dt)`). Aim streams to the server on an `UnreliableRemoteEvent` at about 12 Hz, so you can still aim while charging.
6. **Camera feel:** a trauma value squared drives smooth `math.noise` shake (small hits stay subtle). A separate held "rumble" floor is needed for charging, because tiny trauma squared is invisible. FOV runs on a critically damped spring. Use a two-frame inverted-contrast impact frame for the big hits.
7. **Knockback ownership:** NPCs are moved by the server after `SetNetworkOwner(nil)`. Player victims get a `Knock` or `Pull` message and move themselves, because they own their physics.

## Traps hit
- Voice chants must not share the "fade on launch" sound list, or the line gets cut mid-sentence.
- A burst helper that destroys after the longest particle lifetime will kill looping holders, like a charge wind. Looping holders need an explicit stop.
- Old private audio (`14282663641`, from a Black Flash pack) fails with "User is not authorized" in a different place. Recheck every borrowed sound ID in the new place's log.

## Gojo orbs: what the show actually looks like (checked against episode frames, 2026-11-19)
- **Blue** (S2 vs Toji): a luminous orb, white-hot in the middle and burning out to saturated blue, with thin white wind lines curving around it and concrete chunks flying into it. It is not a dark ball.
- **Red** (S2E4): a tiny, blinding red-white point at the fingertip, with a few long, razor-straight rays through it and the whole frame washed red.
- **Purple**: while charging, a white point with a four-point starburst, concentric ripples and floating specks in purple haze. Once fired, a giant glowing sphere full of tiny specks, lightning off the edge, and a tunnel of debris around it.
- Fan wallpapers in image search are not references. Search for "season 2 episode N screencap".

## Building a sphere out of particles
- Stack camera-facing layers at one point: a body (soft glow texture `12713358298` at about 1x size), an edge (ring-glow `14197038949`, about 1x), a small hot core (same glow at 0.3 to 0.4x, bright), and a faint haze (2x+, about 0.85 transparency).
- **Particles alone read flat.** Two counter-rotating `ForceField` Ball parts inside (about 0.98x and 1.1x) give real view-dependent edge glow, so the orb reads as 3D when the camera moves.
- **ZOffset trap:** glow cards with positive ZOffset render in front of the shells and hide them. Put the body and haze at negative ZOffset so the front of the 3D shell draws over the glow.
- **Brightness trap:** stacking LightEmission 1 layers at Brightness 4 to 10 with scene Bloom clips to pure white. Body LightEmission about 0.15 to 0.35 and Brightness about 1 keep the colour, and only the core goes white.
- Smoke in a coloured blast must be grey and lit (LightInfluence 1), or red smoke reads as blood.
- Held orbs need a free body: an under-damped spring (k about 95, zeta about 0.45) toward the hand plus slow `math.noise` drift. Welded orbs read as "stiff, stuck to the hand".

Related: [[Readable VFX Recipe]], [[Client Server Responsibilities]], [[Timing and Input Laws]].

## Multi-moveset framework (built 2026-11-19, harness-tested in Edit mode)
- **Keys belong to slots, not moves.** `Config.Slots` maps E R T F G (pad X Y B R1 L1) to slot indexes, and every moveset is a list of move names in `Config.Movesets`. The HUD re-skins five generic slots per moveset, and Q / DPadRight cycles. The server keeps the moveset as a Player attribute and rejects moves from any other set.
- **Server:** one cast pipeline (cooldown, casting, armor, cancel on stun) plus a shared `api` table handed to each `Modules/Sets/*` module (`runners`, `toggles`, `init(api)`). Moveset effects go out on one channel, `Fx("SetFx", set, kind, ...)`, routed to that set's client renderer.
- **Client renderers** expose `cast`, `cancel`, `handle`, and optionally `localCast` for body physics the client owns, like leaps and dashes.
- **Infinity as a damage gate:** `Damage.hit` asks Infinity first. `pierce` (Hollow Purple) breaks it, and `sureHit` (domain ticks) passes through without breaking it. Beams need a segment-sphere test against each Infinity user, not a point test.
- **Unlimited Void inside view:** Atmosphere overrides fog, so unparent it while the camera is inside, then set ClockTime 0 and FogEnd to about 1.3x the radius. A Ball part is single-sided, so the black dome is opaque from outside and invisible from inside.
- **Edit-mode harness traps:** `require` caches a module for the whole Edit session, so swap in a fresh clone of Config before requiring. Heartbeat and FireAllClients both work in Edit. Run server runners against cloned rigs far from the arena, with a stubbed `api` so nothing in the place changes.
  - Any client module that creates instances when required (a camera-juice module parenting a ColorCorrection and Blur to Lighting, an effects folder in Workspace) leaves them in the saved place. Delete them at the end of every harness (confirmed 2026-11-19).
  - The harness has no real Players, so per-player loops never run there. Expose the inner builder (for example `_ghost`) and test it directly.

## Per-frame retry spam (confirmed in a live playtest, 2026-11-19)
- A RenderStepped loop that remembers "done" only after a call that can throw retries every frame forever, and the output floods with one error. The trigger was an aura whose template was missing for two movesets.
- Record the state before the risky call.
- Make template lookups fail soft: warn once per name, then return an empty stand-in part with a `Center` attachment so callers can still move and stop it.
- Let a moveset without its own awakening templates fall back to a default set's.

## Afterimages (side hops, Saitama moveset, 2026-11-19)
- Every frame, store the limb CFrames. When the root is more than 4 studs from the last afterimage spot, drop a tinted, fading copy at the previous frame's pose, then move the spot to the current position.
- A blink then leaves a copy exactly where the body was. Observers, whose replicated motion is interpolated, get a trail every 4 studs instead.
- The server's "hopping" attribute arrives a round trip late, so the caster also sets a local flag in `localCast`. Otherwise the first hops leave no copies.
- A caster loop that turns the body toward the aim every frame undoes any facing a move sets itself. Give such moves a `freeFacing` flag that skips the turn.
