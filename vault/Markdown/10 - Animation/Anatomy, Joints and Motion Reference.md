---
tags: [animation, anatomy, rigging, locomotion, blender, roblox, procedural, reference]
date: 2026-11-15
status: reference
applies_to: Blender (bpy) modelling, rigging and animating creatures for Roblox
---

# Anatomy, Joints and Motion Reference

Read this before you model, rig or key any creature. It covers how each body plan is built, which way every joint bends, how each animal moves (with frame numbers at 30 fps), and what makes motion look alive.

**Labels:**
- **[V]**: checked against a source this session (listed in Sources).
- **[M]**: measured in headless Blender 4.5 this session.
- **[U]**: unverified. Standard animator or anatomy knowledge, or a number from memory. Use it as a starting value and check it against reference.

**Related notes:** [[R15 Animation Investigation Checklist]]; the skills `blender-character-rigging`, `blender-animation` and `roblox-blender-export`. The repos are in `C:\Users\Eriol\skills-library\anatomy-motion\`.

---

## 0. The 20 rules (read every time)

1. **Measure the bend sign. Never guess it.** Before keying a limb, rotate the bone +10° on its bend axis in a test and check where the tail went (`bend_sign()` in §9). [M]
2. **Blender bone axes:** local Y runs head to tail; roll spins X and Z around Y. A positive X rotation swings the tail toward local +Z. A positive Z rotation swings it toward local −X. A Y rotation is twist. [M]
3. **The roll rule:** point each hinge bone's local Z toward the side its child folds into (`edit_bone.align_roll(dir)`). Then **+X = flexion** on every hinge, on both sides. [M]
4. **The backward "knee" on a dog, cat, horse or bird is the ankle (hock or intertarsal joint).** The real knee sits higher up, near the belly, and points **forward**. The horse's front "knee" is the **wrist (carpus)** and folds **backward**. [V]
5. **Elbows point back and knees point forward on every mammal, bird and reptile.** Hind ankles point back. Front wrists fold back (the paw tucks under). [V][U]
6. **The trunk drives the limbs.** Animate root, hips and chest first, then legs, arms, head and tail. Secondary parts go last and always lag. [V]
7. **Two parts never peak on the same frame.** Offset chest, shoulders, head, tail, ears and antennae by 1 to 4 frames down the chain. [V]
8. **Every wave travels head to tail:** fish, snakes, tails, tentacles. Phase falls with distance from the head. [M]
9. **Amplitude grows toward the free end.** A fish's head barely moves while its tail sweeps about 0.2 body lengths peak to peak. [V]
10. **Walks never have a flight phase and runs always do.** If no foot is down at some frame, it is a run, trot, canter or gallop. [V]
11. **Quadruped walk order is LH, LF, RH, RF**, each a quarter cycle apart. A trot moves diagonal pairs together. [V]
12. **The tripod gait is L1+R2+L3, then R1+L2+R3.** Slow insects move one leg at a time, in a wave running from back to front. [V]
13. **No final linear keys on characters.** Use Bezier with intended ease. Linear is for spins, conveyor motion and the root's travel only. [V]
14. **Close loops exactly:** last key = first key, values and tangents. Roblox does not interpolate from the last key back to the first. [V]
15. **Idles must breathe:** chest, then shoulders, then head, staggered. Add loopable noise on integer harmonics. Add one blink or fidget per 2 to 6 s. Never hold a frozen pose. [V][U]
16. **Arcs, not lines.** Hands, feet, heads and tail tips trace curves. Check the motion path of every extremity. [V]
17. **Anticipation runs opposite to the action** (crouch before a jump, wind-up before a swing). Keep it short in games (2 to 6 frames) so input still feels instant. [V]
18. **Weight equals time.** Heavy things take longer to start and stop, and overshoot less. Light things snap and overshoot more. [V]
19. **Clips must read at Roblox camera distance.** Push poses 20 to 30% past realistic. Silhouette beats detail. [V]
20. **Author at 30 fps** (the Roblox editor default). Keep loops 24 to 32 frames for walks, 16 to 24 for runs, and 60 to 120 for idles. [V]

---

## 1. Joint types and how they move

| Type | DOF | Allowed rotation | Examples | Rig as |
|---|---|---|---|---|
| Hinge (ginglymus) | 1 | Flex and extend only | Elbow (humero-ulnar), knee (mostly), finger IP joints, insect femur-tibia, bird elbow | One bone, one Euler axis (X), Limit Rotation on X |
| Pivot (trochoid) | 1 | Twist around the long axis | Forearm pronation and supination (radio-ulnar), C1-C2 neck "no" | Twist on Y, often on a separate twist bone |
| Condyloid (ellipsoid) | 2 | Flex and extend plus side to side, no twist | Wrist, MCP knuckles, occipital head "yes" | X and Z, Y locked |
| Saddle | 2 | Like condyloid with more range | Thumb CMC, horse fetlock (approximately) | X and Z, Y small |
| Ball and socket | 3 | Everything | Shoulder (gleno-humeral), hip, bird shoulder | Quaternion or Euler with Y in the middle |
| Plane (gliding) | small | Slides | Spine facets, carpals, scapula on ribs | Spread rotation over many bones |
| Fused / immobile | 0 | None | Bird synsacrum and tarsometatarsus, turtle shell, skull | Not a bone, or parent-only |

**Gimbal rule:** put the axis that never reaches 90° in the **middle** of the Euler order. For limbs that is Y (twist), so use `XYZ` or `ZYX`. Blender pose bones default to quaternion. For hinges, switch to Euler so curves are editable. [U]

---

## 2. Blender and Roblox axis conventions

### 2.1 Blender bones [M][V]

- **Y** = head to tail (along the bone). **Roll** = rotation of X and Z around Y. Set roll in edit mode (sidebar Roll field, Ctrl-R) or with `EditBone.align_roll(vector)`, which aims local **Z** at the vector. [V]
- Recalculate Roll (Shift-N) options: Local Tangent (plane of bone and parent), Global ±X/Y/Z (aims Z), Active Bone, View Axis, Cursor, plus Flip Axis and Shortest Rotation. [V]
- **Measured sign rules** (right-hand rule; they hold for any bone):
  - +X rotation moves the tail toward local **+Z**.
  - +Z rotation moves the tail toward local **−X**.
  - Y rotation is twist. [M]
- **Convention used in this vault:**
  - **Hinges** (knee, elbow, hock, carpus, fingers, insect joints): aim **Z into the fold**, so +X = flexion.
  - **Spines, tails and fish bodies** lying horizontal: aim Z **up** (+Z world). +Z rotation bends toward the character's right side if the chain runs +Y (from a −Y-facing head toward the tail). Lateral undulation is on **Z** and pitch (dorsoventral) is on **X**.
  - **Vertical spines** (bipeds): aim Z **forward** (−Y world). +X then bends the tail forward, which is spine flexion.
- **Mirrored bones must have mirrored roll.** Use Symmetrize, never copy-paste. Check the roll value sign is opposite between `.L` and `.R` (`rig_check.py` in `blender-character-rigging` flags this). [V]
- Keep a slight pre-bend at knees and elbows in edit mode (knee forward, elbow back). The IK solver and Rigify read the bend direction from it. Rigify 0.5+ derives limb axes from that bend, not from your roll. [V]
- **Knee pole target:** in front of the knee, on the plane of hip, knee and ankle. **Elbow pole:** behind the elbow. Set `pole_angle` so the rest pose does not twist. Usually it is −90° or +90°: test, then lock it. [U]

### 2.2 Blender to Roblox [V]

- With the vault's FBX export call, Blender (x, y, z) arrives in Roblox as **(−x, z, y)**. Blender front −Y faces Roblox front −Z. Blender Z up is Roblox Y up. Nothing is mirrored (confirmed 2026-11-02 in `roblox-blender-export`).
- **Roblox CFrame:** LookVector = −Z, UpVector = +Y, RightVector = +X. A positive rotation about +X tilts the LookVector **up** (derived from the rotation matrix). [U-derived]
- **Motor6D:** `Part1.CFrame = Part0.CFrame * C0 * Transform * C1:Inverse()`. This is the long-standing community formula. The official page was truncated when fetched [U]. The animator writes **Transform** each frame after PreAnimation and before PreSimulation. Never animate C0 for character motion; Transform is recommended. Motor6D is superseded by **AnimationConstraint** for avatar rigs and stays fine for mechanical rigs. [V]
- **R15 hinge signs** (derived from axis math, so verify with one test key):
  - LeftKnee/RightKnee **flexion = negative X**, because a positive X swings a hanging shin forward.
  - Elbow **flexion = positive X**, because a positive X swings a hanging forearm forward and up.
  - Default R15 joint frames are close to axis-aligned [U].
- **Skinned rigs:** Roblox imports bones as `Bone` instances that deform the mesh but not collisions. Use at most 4 influences per vertex, no weight on the root, frozen transforms, root at 0,0,0, and Add Leaf Bones off. [V]
- **R15 hierarchy:** `Root > HumanoidRootNode > LowerTorso > ...`; 15 parts; HumanoidRootPart is mandatory. [V]
- **Animation playback** [V]:
  - Priority runs Core < Idle < Movement < Action < Action2 < Action3 < Action4; enum values are Core=1000, Idle=0, Movement=1, Action=2..Action4=5, and Core still ranks lowest.
  - `AnimationTrack:Play(fadeTime=0.1, weight=1, speed=1)`. Weight blends tracks of equal priority. Fade moves WeightCurrent toward WeightTarget.
  - Editor easing styles: Linear (default), Constant, CubicV2, Elastic, Bounce. Directions: In, Out, InOut.
  - Looping does **not** interpolate from the last key to the first.

---

## 3. Body plans: proportions, views, joints, mistakes

**Joint marker legend for all diagrams:**
- `O` = ball joint
- `o` = hinge
- `+` = condyloid or saddle
- `*` = fused or rigid
- `~` = flexible chain

Proportions are ratios. Measure your model against them before rigging. For directions: "front view" faces −Y in Blender; "side view" is looking along +X.

### 3.1 Human and humanoid

**Proportions** [V Proko/makingcomics; U for stylized]:

| Landmark (heads from the top) | Average 7.5 | Ideal 8 | Heroic 8.5 to 9 | Roblox blocky / chibi |
|---|---|---|---|---|
| Chin | 1 | 1 | 1 | Head is 1/4 to 1/3 of height [U] |
| Nipples | 2 | 2 | 2 | n/a |
| Navel | about 3 | 3 | 3 | n/a |
| Crotch / pelvis base | about 3.75 | 4 (half height) | 4.25 | Legs are often 1/3 of height |
| Knee | about 5.5 | 6 | 6.25 | n/a |
| Wrist (arms down) | at crotch | at crotch | slightly lower | n/a |
| Elbow (arms down) | at navel / waist | at navel | at navel | n/a |
| Shoulder width | 2 heads (male), 1.5 to 1.75 (female) | | 2.25 to 3 | n/a |

Young children are 5 to 6 heads. Chibi is 2 to 3 heads [U].

```
  SIDE (faces left)               FRONT                       TOP (faces down)
        __                          __                        .--.
       (  )  head                  (  )                      (head)
        ||   O neck (C1-C7 ~)       ||                   O--( chest )--O  shoulders
        ||   spine has an S-curve: O-+--+-O  O shoulders      \ /
       /  \  neck fwd, chest back, |  ||  |                ( pelvis )
      | ~  | lower back fwd        o  ||  o  elbows (point back/out)
      |  ~ |                       |  ||  |                 hips O   O
       \__/  O hip                 +  /\  +  wrists          toes point
        |\                            O  O   hips            ~5-15 deg out
        | \  o knee (points fwd)      |  |
        |  |                          o  o   knees (point fwd)
       _|  |_ + ankle                 |  |
      |___|__\ toes fwd               +  +   ankles
      heel at back                  _/    \_
```

**Views:**
- **Side:** the spine is an S. The head sits forward of the chest, the chest back, the belly forward. The ear lines up over the shoulder, hip and ankle. The arms hang slightly forward of the body midline. The knee is barely bent at rest. The foot is a triangle (heel, ball, toes).
- **Front:** shoulders are wider than hips (male) or about equal (female). Arms angle out slightly, palms face the thighs. Feet turn out 5 to 15°.
- **Top:** the shoulders form an arc with the chest as a barrel. The pelvis is wider front to back than you expect.
- **Back:** shoulder blades sit on the ribs and slide during arm raises. The spine is a groove.

**Common mistakes:**
- Elbows at chest height (they belong at the navel).
- A straight-tube neck. The neck leans forward about 15 to 20° [U].
- Knees locked straight.
- Shoulders rotating without the scapula (an arm raise above 90° needs clavicle and scapula rotation: about 2:1 gleno-humeral to scapular [U]).
- Hips that never rotate or tilt during a walk.

### 3.2 Quadrupeds: stance types

| Stance | Walks on | "Backward knee" seen is | Heel position | Animals |
|---|---|---|---|---|
| **Plantigrade** | Whole sole, heel down | Real knee (points forward), no backward joint seen | On the ground | Bears, humans, raccoons, rats (partly), elephants (semi) |
| **Digitigrade** | Toes; metacarpals and metatarsals raised | Hind: **hock = ankle/heel**, pointing back. Front: **wrist (carpus)** | Raised, mid-leg | Dogs, cats, birds, most dinosaurs |
| **Unguligrade** | Hoof (toe tip) | Hind: hock. Front: carpus (the "knee"). Fetlock = knuckle | Very high | Horses, deer, cattle, goats, pigs |

```
  SIDE, one hind leg compared (faces left)
   PLANTIGRADE        DIGITIGRADE (dog)        UNGULIGRADE (horse)
     O hip              O hip                    O hip
      \                  \   femur                \
       o knee (fwd)       o knee (fwd, near belly) o stifle = knee (fwd)
      /                  /   tibia                 /
     + ankle            o HOCK = ankle (points back)   o HOCK (points back)
   __|___ sole           \  metatarsus (long)       |  cannon (metatarsal III)
  heel   toes             +_ toes/paw               o fetlock (knuckle, flexes back)
                                                     \ pastern
                                                      o coffin joint
                                                     [_] hoof
```

#### Dog [V for gait facts; U for ratios]

- **Ratios:**
  - Height at withers is about body length (point of shoulder to point of buttock). Typical ratio is 1:1 to 1:1.1. Dachshund is about 1:2.
  - Leg length (ground to elbow) is about 50% of withers height.
  - Head is about 1/2 to 2/3 of neck plus head length. Skull to muzzle is about 1:1 (longer muzzle for collies).
- **Front leg:** the scapula is a big slanted bone (about 45° from vertical) on the rib cage, attached by **muscle only (no collarbone)**, so it slides with every step. The shoulder joint points forward. The elbow sits at the bottom of the chest and **points back**. The wrist (carpus) folds back when the paw lifts. The pastern is slightly sloped.
- **Hind leg:**
  - Hip (pelvis is tilted about 30°).
  - Stifle (knee) points forward, level with the belly.
  - Hock points back.
  - Metatarsus is near vertical at rest.
- **Top view:** the chest is narrow and deep, the waist tucks in, the haunches widen. Front feet track inside the shoulder line.
- **Front view:** the chest is a keel. Elbows sit tight to the ribs. Legs are close to parallel and converge toward the midline at speed (single-tracking).
- **Mistakes:**
  - Front knee bending forward (it is a wrist, so it folds back).
  - The real knee placed at the visible hock.
  - A shoulder blade that never moves.
  - A rigid spine at the gallop (the spine flexes and extends hugely).

#### Cat [V for direct register; U for ratios]

- Digitigrade. Narrow chest. Very loose scapula (it pokes up during the stalk). The spine is very flexible: it rounds and stretches 30%+ of length in the gallop [U]. The tail is about body length.
- **Direct register:** the hind paw lands almost exactly in the front paw's print. Cats walk with a near-pacing feel (same-side legs close in time) [V].
- Head is small relative to the body. The elbow sits higher than a dog's relative to the chest.
- **Mistakes:** dog-like stiffness, a stiff tail, legs too long, forgetting the shoulder-blade roll in the stalk walk.

#### Horse [V for joints; U for ratios]

- **Head length** (muzzle to poll or ear) is the unit [V]:
  - Body length (point of shoulder to buttock) is about 2.5 to 3 heads.
  - Withers height is about 2.5 heads.
  - Legs (ground to elbow) are about half the withers height.
  - Neck is about 1.5 heads.
- **Front leg:**
  - Scapula slanted about 45 to 50°.
  - Shoulder joint points forward.
  - Elbow points back, at the bottom of the chest.
  - **Knee = carpus**, which folds backward.
  - Cannon.
  - **Fetlock**, which bends back and drops toward the ground when loaded.
  - Pastern at about 50 to 55° slope.
  - Hoof.
- **Hind leg:** hip; stifle (knee, forward, hidden in the flank); **hock** (points back); cannon; fetlock; pastern; hoof.
- **The reciprocal apparatus:** **stifle and hock flex and extend together** [U]. Rig it with a driver or Copy Rotation so the hock follows the stifle about 1:1.
- **Mistakes:** independent stifle and hock, a carpus that flexes forward, a too-short neck, a rigid back during the canter (the back rocks).

### 3.3 Birds [V]

```
  SIDE (faces left)                          FRONT (wings spread)
        _                                 hand   wrist  elbow  shoulder
   >---(o)  head on S-neck ~ (14-25 vert.)  ___+_____o______O ( body ) O____o____+___
        \\~                                primaries| secondaries        mirrored
         \\  ~                             (flight feathers fan off hand + forearm)
          (  body  )*  keel, rigid thorax, fused synsacrum
           \ O hip (femur ~horizontal, HIDDEN in body)
            o KNEE (points FORWARD, HIDDEN under feathers)
             \  tibiotarsus ("drumstick", partly visible)
              o INTERTARSAL = "ankle", the visible joint, bends BACKWARD
              |  tarsometatarsus (scaly, fused)
             _+__ toes (3 fwd, 1 back in perching birds)
```

- **Leg:** the visible backward joint is the **ankle (intertarsal)**. The **knee is hidden near the belly and points forward** [V]. The femur barely moves. Walking comes mostly from the knee and the visible ankle.
- **Wing = arm:** shoulder (ball), **elbow (hinge, folds the forearm back against the humerus)**, **wrist (folds the hand back along the forearm)**. Elbow and wrist are **coupled**: bending one bends the other (the radius-ulna linkage works like a drawing parallelogram) [U]. Rig a driver: wrist flex ≈ 1.0 to 1.2 × elbow flex.
- **Folded wing:** a Z-fold. Humerus back along the body, forearm forward, hand back. The tips cross over the tail.
- The body is a rigid box with a keel. The neck does all the work: head stabilization, pecking, looking. Owls turn the head about 270° [U].
- **Top view:** the body is a teardrop. The wings are widest at the wrist and attach at the front third of the body.
- **Mistakes:** a mammal-style forward knee at the visible joint, a bending torso, a wing that pivots like a solid plank, a static head.

### 3.4 Fish: every fin and what it does

```
  SIDE (faces left)        dorsal fin (stability, anti-roll; spiny front + soft rear)
                          ___/\/\___         adipose (small, trout/salmon/catfish)
     ___....-----'''''              ''---._    _
   <(o)  gills |pectoral             ~~~~~~  >|> caudal fin (main thrust, rudder)
     '''----.....  \  ___pelvic    ___/\___ -'    caudal PEDUNCLE (narrow tail stock)
                    pectoral sits    anal fin (anti-roll, mirrors dorsal)
                    behind gills; pelvic under belly (pitch trim, braking)
  TOP:  spindle; widest at 1/3 from nose; tapers to a peduncle ~1/3-1/4 of max width
  FRONT: oval, taller than wide (most); flat laterally (angelfish), flat dorsoventrally (rays)
```

| Fin | Paired? | Motion role | Animate as |
|---|---|---|---|
| **Caudal** (tail) | No | Main thrust and rudder. In thunniform swimmers almost all thrust | End of the body wave; fin bone lags the peduncle by about 90° (FishSim default `TailFinPhase=90`) [V-repo] |
| **Dorsal** | No | Stability, anti-roll, turning. Raised to stop or turn, folded flat at speed | Mostly passive sway: follows the body wave with 1 to 2 frames lag. Raise and spread on stop or threat |
| **Anal** | No | Mirrors dorsal: anti-roll | Same as dorsal, mirrored |
| **Pectoral** (behind gills) | Yes | Braking, hovering, fine steering, backing up, the main paddles in labriform swimmers | Folded against the body when cruising fast. Out and flapping at 1 to 3 Hz while hovering. Flared fully forward to brake |
| **Pelvic** (belly) | Yes | Pitch trim and braking | Small flicks, opposing pitch changes |
| **Adipose** | No | Debated (drag and flow sensing) | Static or slight sway |

**Swim modes by body** [V Lauder & Tytell; PNAS 2021]:
- **Anguilliform** (eel, lamprey, sea snake): more than one full wave on the body, whole-body motion.
- **Subcarangiform** (trout, salmon, cod): about half to one wave, the rear half moves.
- **Carangiform** (jack, mackerel, herring): the rear third moves.
- **Thunniform** (tuna, shark, dolphin-like): only the peduncle and a stiff lunate tail move; the head is nearly still.
- **Fin-based modes** [U]:
  - Labriform: pectoral rowing (wrasse, sunfish).
  - Rajiform: pectoral undulation (rays).
  - Amiiform: dorsal undulation (bowfin).
  - Gymnotiform: anal undulation (knifefish).
  - Balistiform: dorsal plus anal (triggerfish).
  - Ostraciiform: rigid box, only the tail wags (boxfish).
  - Tetraodontiform: dorsal plus anal flapping (pufferfish).

The 2021 PNAS study found that 44 species share a **similar amplitude envelope**, a second-degree polynomial [V]. So a quadratic envelope is a safe default for any body fish. Change the wavelength and how far forward the motion reaches, not the curve type.

**Mistakes:** sine-waving the whole body equally (looks like a flag), the head swinging as much as the tail, fins frozen, the tail fin in phase with the peduncle, swimming without a forward lean into turns.

### 3.5 Reptiles

- **Lizards (sprawling):**
  - Humerus and femur stick out near horizontal.
  - Elbow and knee bend about 90°, so the forearm and shin point down.
  - The **trunk bends side to side (standing wave)** and the limbs move in diagonal pairs (trot-like) [V].
  - The spine C-curve is concave toward the planted forefoot side, which adds stride length.
  - The tail swings opposite to the hips.
- **Front view:** the elbows stick out sideways. **Top view:** an S-shaped spine with the feet planted wide.
- **Crocodiles:** sprawl, plus a "high walk" with limbs under the body.
- **Turtles:** rigid shell (fused). Only the neck, limbs and tail move. Diagonal walk, very slow, duty factor around 0.8+ [U].
- **Snakes:**
  - 100 to 400+ vertebrae, each with about ±10 to 20° lateral bend, about ±5 to 10° vertical, and almost no twist [U].
  - Ribs on every trunk vertebra. The head and neck lift, the body stays low.
  - **Top view:** S-curves of nearly constant amplitude.
  - **Front view:** a flat-bottomed oval; the belly scales (scutes) are wide and flat.
  - The tail is the part after the vent, about 10 to 25% of length [U].
- **Mistakes:** snake waves that grow in amplitude down the body (a snake's waves are roughly even; the body follows the head's path), lizard legs placed under the body like a dog's, no spine wiggle.

### 3.6 Insects and arachnids [V for gaits; U for segments]

```
  TOP (faces up)            INSECT (6 legs on THORAX)       SPIDER (8 legs on CEPHALOTHORAX)
                              antennae \  /                     pedipalps  \/
                               head   (oo)                       \ \ (oo) / /  L1 R1
                     L1 \______pro-  [  ]  ______/ R1      L2 ____\_( ceph )_/____ R2
                     L2 _______meso- [  ]  _______ R2      L3 ____/ ( alo- ) \____ R3
                     L3 /     meta-  [  ]       \ R3       L4    /  (thorax)  \    R4
                               abdomen (    )                    waist (pedicel)
                                        (    )                   ( abdomen/opisthosoma )

  ONE LEG, FRONT VIEW:  body-O coxa-o trochanter-o FEMUR (up/out)-o "knee"-TIBIA (down)-+ tarsus (on ground)
  The femur rises ABOVE the body; the tibia drops to the ground: an "M"/tented profile.
```

- **Insect leg segments:** coxa (joins the body; swings the leg forward and back), trochanter (small), femur (long, raised), tibia (long, down), tarsus (foot, multi-segment, claws).
  - Coxa-trochanter and femur-tibia are mostly **hinges**.
  - Front legs reach forward, middle legs reach sideways, hind legs reach back.
- **Spider:** legs come from the cephalothorax. Extension at the femur-patella and tibia-metatarsus joints is **hydraulic** (blood pressure), flexion is muscle [V]. That is why dead spiders curl up.
  - Front legs reach far forward, legs 2 and 3 sideways, leg 4 back.
  - 8 eyes; 2 pedipalps (small "arms") wave in front.
- **Mistakes:** legs from the abdomen (insect legs all attach to the thorax), all legs straight out like a table, knees below body level, legs moving in phase, no body bob.

### 3.7 Cephalopods and jellyfish [V Science Friday / Sci Am / JEB; U for proportions]

- **Octopus:**
  - **No skeleton.** Mantle (sack) on top or behind; head with eyes; **8 arms** joined by webbing; siphon (funnel) on the side.
  - Arms bend anywhere, in any direction. Rig each arm as a 12 to 20 bone chain or a spline IK.
  - Crawling is the main mode: arms reach, suckers grip, arms pull.
  - Escape: **jet mantle-first**, with arms trailing together in a streamlined bundle.
- **Squid:**
  - A torpedo mantle with **fins at the tip**, 8 arms plus 2 long tentacles.
  - Slow: fin undulation (a fin wave running front to back).
  - Fast: jets **mantle-first**, backward, arms streamlined behind.
  - The siphon direction steers.
- **Jellyfish:**
  - Bell plus oral arms plus tentacles. Radial symmetry: four- or eight-fold.
  - **Fast contraction, slower relaxation, then a coast.** Tentacles trail with heavy follow-through [V].
- **Mistakes:** octopus arms bending at fixed "elbows", jetting head-first, a jellyfish pulse as a symmetrical sine, tentacles moving with the bell (they must lag 4 to 10 frames).

### 3.8 Stylized pets and Roblox creatures [U]

- **Baby schema** (appeal):
  - Head 1/3 to 1/2 of total height.
  - Eyes large and set **below** the midline of the head.
  - Short muzzle, round forms, short thick legs, big paws, belly lower than the chest.
- **Keep the real joint directions even when the limbs are stubs.** Hind hock back, front wrist folds back. A two-bone chibi leg still needs the backward hock on a dog or cat.
- **Blocky pets:**
  - Legs can be one bone each, swinging from hip and shoulder (no knees).
  - Fake the knee with squash or an anticipation lift.
  - Spend bones on ears, tail and head bob, where appeal lives.
- **Silhouette test:** fill the model black and look at it from the side, front and top at 128 px. Can you tell the species, and where it faces?
- **Exaggerate:** a bigger head bob, ears and tail that lag 2 to 4 frames, a squash on each footfall (about 5 to 10% vertical).

### 3.9 Three-view silhouette sheets (side / top / front, joint markers) [U: schematic]

These are schematic. Use them to check where joints sit and which way they point, not the exact shape. Every sheet faces left in the side view and down in the top view.

**Dog (cat is the same plan: narrower chest, longer tail, higher-set elbow)**
```
 SIDE                                   TOP                         FRONT
      ears                                   nose                      ears
  __/\_/\                                    (  )                     /\ /\
 <__ o o )~~ O neck/skull              O-----(  )-----O  shoulders   ( o o )
     \  /  ~~~~~~~~~~~~~~ spine ~~~~       scapulae slide            \_v_/
      \/ *scapula     tail O~~~~          (   chest   )  narrow,     O | O  shoulders
     (  O shoulder        O hip /           \       /    deep          |chest| keel
     |  chest  |__________|/  ~ tail         ( waist )  tucks in      o   o  elbows tight
     o elbow (BACK)       o stifle (FWD)    (  hips   )               |   |  to the ribs
     |                     \               O         O  hip joints    +   +  carpus
     + carpus (folds BACK)  o HOCK (BACK)       ~~~ tail ~~~          ||   ||
     |_ paw                 |_ paw                                    paws under elbows
```

**Horse**
```
 SIDE                                         FRONT                    BACK (rear view)
        _/|  poll O                             /\_/\                   tail ~ dock
       /  o eye  \ ~ neck (1.5 heads)          ( o o )                 O     O  hips (points)
      / ___.  muzzle  \~~~~~~ withers*      ___|   |___                 \   /
     /_/        scapula*   back (stiff) O hip   O shoulder points        (   )  quarters
              O shoulder ______________/        |chest|  broad           o   o  stifles (FWD,
              |  barrel                 o stifle(FWD)  o elbows (BACK)    \ /    in flank)
              o elbow(BACK)           \         + knees = carpus         o   o  hocks (BACK)
              + "knee"=carpus(BACK)    o HOCK(BACK) |   |  cannons        |   |  cannons
              | cannon                 | cannon     o   o fetlocks        o   o  fetlocks
              o fetlock                o fetlock   [_] [_] hooves         [_] [_]
              [_] hoof                 [_]
```

**Bird (perched)**
```
 SIDE                            TOP (wings folded)            FRONT
      _                               >(o)<  beak/head            (o o)
  >--(o) head, S-neck ~                 ||   neck                  /V\
      \\~                             /    \ wing tips cross     /(   )\  folded wings
     (  body *  )~~ tail fan          |body|  over the tail      | |   | |  hide the knee
   hidden O hip, o knee (FWD)         \    /                        o o   intertarsal
        o intertarsal (BACK)           \/\/  tail fan               | |   tarsometatarsus
        |_+ toes (3 fwd 1 back)                                    _+ +_  toes
```

**Fish (carangiform)**
```
 SIDE: see 3.4            TOP (cruising)                 FRONT
                              ( )  head (tiny yaw)            ___
                             (   )                          /  ^  \  dorsal fin
                    pect.  _(     )_  pectorals folded     | o   o | eyes on the sides
                           (       )  flat at speed         \  _  /
                            (     )   widest at ~1/3 L    pec_\| |/_pec  out when hovering
                             (   )                             \_/
                              | |    peduncle (narrow)          | anal fin
                             \/ \/   caudal fin                 (oval, taller than wide)
```

**Snake**
```
 SIDE                                 TOP (lateral undulation)        FRONT
   _                                   ~-.      .-~-.      .-~         ___
  (o>___  head lifted 0.03-0.05 L    (o>  '-.-'     '-.-'          /  o  o \  eyes high
     \___~~~~~~~~~~~~~~~~~~~~~~~-     even amplitude, 1.5 waves      \_____/   flat-bottomed
         belly flat on ground         body rides the head's path      [scutes] wide belly
```

**Lizard (sprawl)**
```
 SIDE                              TOP                              FRONT
   __                                   (o o)                         (o o)
  (o >\___~~~~~~~~~~~~~~~ tail          O-o  ← spine C-curve        _/  |  \_
      o   o   elbow/knee ~90°         o/    \o   elbows/knees     O-o   |   o-O  humerus/femur
      |   |   lower limbs down         )     (   stick OUT          |   |   |   near horizontal
     _+  _+   feet wide                O-o    o-O                  _+   |   +_  feet far out
```

**Insect, spider and octopus:** see 3.6 for top and leg-front views. Octopus side view: mantle up and back, eyes on the head, arms radiate from the web below. Octopus top view: 8 arms in a radial star around the mouth.

---

## 4. Joint range-of-motion tables

Human values are **degrees from anatomical neutral** (AAOS-style consensus). Clinical sources disagree by 5 to 10°, so these are animation limits [V partially; see notes].

Animal values are **included angles** from goniometry (180° = straight line between the two bones), unless marked otherwise. Treat animal numbers as guides [V for French Bulldog carpus; U for the rest, from veterinary goniometry papers recalled from memory].

### 4.1 Human

| Joint | Type | Blender axis (vault convention) | Flex / forward | Extend / back | Other | Bends which way |
|---|---|---|---|---|---|---|
| Neck (total C-spine) | Series of plane joints | X pitch, Z lateral, Y twist | 45 to 50 | 45 to 70 | Lateral 45; rotation 70 to 80 each way | Chin toward chest |
| Thoracic + lumbar (total) | Plane series | X / Z / Y | 75 to 85 | 25 to 30 | Lateral 30 to 35; rotation 30 to 45 (mostly thoracic) | Forward |
| Shoulder complex | Ball + scapula | X flex, Z abduct, Y twist | 180 | 50 to 60 | Abduct 180; adduct 30 to 50; IR 70; ER 90 | Arm forward and up |
| Elbow | Hinge | X (Z points into the fold, anterior) | 140 to 150 | 0 (up to −10 hyperextension) | n/a | Forearm toward the front of the arm; **the point of the elbow faces back** |
| Forearm (radio-ulnar) | Pivot | Y on the forearm twist bone | n/a | n/a | Pronation 80; supination 80 to 90 | Palm down / palm up |
| Wrist | Condyloid | X flex, Z deviation | 70 to 80 | 60 to 70 | Radial 20; ulnar 30 to 35 | Palm toward the forearm |
| Fingers MCP / PIP / DIP | Condyloid / hinge / hinge | X | 90 / 100 to 110 / 80 to 90 | 0 to 45 / 0 / 0 to 10 | MCP spread ±20 | Toward the palm |
| Thumb CMC | Saddle | X / Z | 15 flex | 20 ext | Abduct 70; opposition | Across the palm |
| Hip | Ball | X flex, Z abduct, Y twist | 120 (bent knee); about 90 (straight leg) | 20 to 30 | Abduct 45; adduct 30; IR 35 to 45; ER 45 | Thigh forward and up |
| Knee | Modified hinge | X (Z points posterior) | 135 to 150 | 0 (up to −10) | Tibial rotation up to about 30 only when flexed | **Shin folds backward; kneecap faces forward** |
| Ankle (talocrural) | Hinge | X | Dorsiflexion 20 | Plantarflexion 45 to 50 | Inversion 30 to 35; eversion 15 to 20 (subtalar) | Toes up / point down |
| Toes MTP | Condyloid | X | 30 to 40 flex | 70 to 80 ext | n/a | Toes curl down / lift (toe-off) |

**Walking uses only part of this** [V]:
- Hip: about 30° flex to 10° extension.
- Knee: about 60° peak flex in swing, about 15 to 20° flex just after contact, near 0 at heel strike.
- Ankle: about 10° dorsiflexion to 20° plantarflexion at push-off.

Running roughly doubles hip and knee ranges (knee about 90 to 130° in the swing tuck) [U].

### 4.2 Dog (Labrador-type)

Included angles: small number = fully flexed, 180 = straight [U from Jaegger et al. 2002, recalled; carpus confirmed by French Bulldog data, which shows 32 to 204 [V]].

| Joint | Max flexion (included) | Max extension (included) | Bends which way | Notes |
|---|---|---|---|---|
| Shoulder | 57 | 165 | Flexion folds the humerus back under the scapula | Scapula also slides about 20 to 30° on the ribs [U] |
| Elbow | 36 | 165 | **Elbow points back**; the forearm swings forward and up in flexion | n/a |
| Carpus (front "wrist") | 32 | 195 to 205 (hyperextends past straight) | **Paw tucks backward and up** | Hyperextends when loaded (the pastern drops) |
| Hip | 50 | 160 | The thigh swings forward in flexion | n/a |
| Stifle (knee) | 42 | 160 | **Knee points forward**; the shin swings back in flexion | Never fully straight standing (about 135) |
| Tarsus (hock) | 38 | 165 | **Hock points back**; the foot swings forward in flexion | n/a |
| Neck | Flex about 60 to 70 / ext about 40 to 50 from neutral [U] | | | The head carries about level with the back when trotting |
| Tail | About ±60 to 90 lateral, about +90 up / −45 down per tail from base [U] | | | Wags at 3 to 6 Hz happy [U] |

### 4.3 Cat

Included angles [U; cats are a little more flexible than dogs].

| Joint | Max flex | Max ext | Bends which way |
|---|---|---|---|
| Shoulder | about 32 | about 165 | As dog |
| Elbow | about 22 | about 165 | Points back |
| Carpus | about 22 | about 198 | Paw folds back. Hyperextends on landing |
| Hip | about 33 | about 165 | As dog |
| Stifle | about 24 | about 164 | Points forward |
| Tarsus | about 21 | about 167 | Hock points back |
| Spine (total, sagittal) | Huge: curls nose to tail. About 90°+ total flex range across lumbar [U] | | Arches up in a threat; ventroflexes in a gallop |
| Tail | Almost free: about ±120 lateral total, curls [U] | | |

### 4.4 Horse [U unless marked]

| Joint | Range (included or from straight) | Bends which way | Notes |
|---|---|---|---|
| Shoulder | About 80 to 120 included through a stride | Shoulder point forward | Scapula rotation about 20 to 30° |
| Elbow | About 90 to 160 included | Points back | n/a |
| **Carpus ("knee")** | 180 (straight, locked when standing) down to about 60 to 80 included (cannon folds up to the forearm) | **Folds backward** | Locks straight under load; flexes only in swing |
| **Fetlock** | About 180 down to about 140 flexed in swing; hyperextends to about 220 to 250 when loaded at the gallop | Hoof folds back in swing. **Drops toward the ground under weight** | Biggest load spring of the leg |
| Pastern and coffin | About 20 to 30 each | With the fetlock | n/a |
| Hip | About 80 to 120 | Thigh forward | n/a |
| **Stifle + hock** | **Linked by the reciprocal apparatus**: flex together about 1:1 | Stifle forward, hock back | Rig with a driver |
| Neck | Long; sagittal about 90°+, lateral about 70 to 90 | | Head-bob in walk and canter (head up/down opposite to the forehand); **no head-bob at the trot** [U] |
| Back | Small: about 5 to 10° flex/ext; rocks in the canter and gallop | | Do not bend a horse like a cat |

### 4.5 Bird [U unless marked]

| Joint | Type | Range | Which way |
|---|---|---|---|
| Neck (total) | Chain of 11 to 25 vertebrae | Huge. S-curve; head rotation up to about 180 (most) or 270 (owl) | Keeps the head still in space (head stabilization) |
| Shoulder | Ball | Wing elevation about +90 / −90 from horizontal in flight; sweep forward and back about ±40 | Downstroke forward and down, upstroke up and back |
| Elbow | Hinge | About 30 (folded) to 160 to 170 (spread) included | Forearm folds back toward the humerus |
| Wrist | Hinge-like, **coupled to the elbow** | About 0 to 30 (folded) to about 170 (spread) | Hand folds back along the forearm |
| Hip | Ball, but femur near horizontal and nearly fixed | About ±15 to 30 in walking | n/a |
| Knee (hidden) | Hinge | About 60 to 120 included in walking | **Points forward** [V] |
| Intertarsal ("ankle", visible) | Hinge | About 50 (crouched) to 170 included | **Points backward** [V]; foot swings forward in flexion |
| Toes | Hinges | Curl fully for perching | Curl when the ankle flexes in perching birds (flexor tendon lock) [U] |
| Tail (pygostyle) | Ball-ish | Fan open/closed, up/down about ±40 | Brakes and steers |

### 4.6 Fish [V for amplitude; U for the rest]

| Joint | Axis (horizontal chain, Z up) | Range | Notes |
|---|---|---|---|
| Head-to-body (first spine bone) | Z (yaw) | ±2 to 5° cruising | Head yaw must be small |
| Mid body per joint | Z | ±3 to 8° per joint (8-bone chain) | Angles add down the chain |
| Peduncle per joint | Z | ±10 to 20° | Most bend happens here |
| Caudal fin | Z, plus X for the vertical fan | ±15 to 30° (FishSim default max tail 15°, max tail fin 15°) [V-repo] | Lags the peduncle by about 90° |
| Dorsoventral (pitch) | X | ±5 to 10° total | Only for diving/climbing. Cetaceans swing tails **up/down** (X) instead of side to side |
| Pectoral fins | Base: rotation about the body's lateral and long axes | 0 (flat to body) to about 80 to 90 (flared); flap about ±20 (FishSim default 20°) [V-repo] | n/a |
| Dorsal / anal fins | Raise about 0 to 60; sway ±10 | | n/a |
| Jaw | X | 0 to about 30 to 45 open | Gills flare in sync with the jaw |

**Totals:**
- Tail tip lateral displacement in steady swimming is about **0.1 L each side (0.2 L peak to peak)**. The efficient band is 0.1 to 0.3 L [V].
- Tight-turn C-start: the body bends into a C with the head nearly touching the tail. Total about 90 to 180° over 3 to 5 frames [U].

### 4.7 Snake [U]

| Per vertebra | Lateral (Z) | Vertical (X) | Twist (Y) |
|---|---|---|---|
| Trunk | About ±10 to 20 | About ±5 to 10 | About ±2 |
| Neck | Up to about ±25 | Up to about ±20 (for lifting the head) | Small |
| Rig (16 to 32 bones) | About ±15 to 25 per bone | ±10 | 0 |

The argonaut procedural snake and fish clamp each link to **±22.5° (π/8)** relative to its parent. That is a good safety limit for any spine chain [V-repo].

### 4.8 Insect leg [U]

| Joint | Type | Range | Role |
|---|---|---|---|
| Body-coxa | Ball-ish / 2-DOF | Protraction and retraction about ±30 to 45 (leg swings forward/back). Elevation about ±20 | **Main stepping joint** (the "hip" swing) |
| Coxa-trochanter | Hinge | About 60 to 90 | Lifts the whole leg |
| Femur-tibia | Hinge | About 30 (folded) to 160 included | Reach (extends the foot outward) |
| Tibia-tarsus | Hinge | About ±30 | Foot contact angle |
| Antennae | Base ball + flagellum chain | About ±60 sweep | Constant small motion, offset left and right |
| Spider joints | 7 segments per leg (coxa, trochanter, femur, patella, tibia, metatarsus, tarsus) | Extension at femur-patella and tibia-metatarsus is hydraulic [V] | n/a |

---

## 5. Locomotion: footfalls, duty factors, frame tables (30 fps)

- **Definitions:**
  - **Duty factor** = fraction of the cycle a foot is on the ground. Above 0.5 = walking (always 2+ feet down); 0.5 or below with a float = running gait [V].
  - **Lateral phase (quadrupeds)** = delay from a hind foot to the same-side fore foot, as a fraction of the cycle [V].
- **Frame conventions:** frame 0 = the first key. A loop of N frames plays 0..N−1, and **frame N = copy of frame 0**. Frames are integers at 30 fps. All tables are stylized-game defaults; real speeds are noted alongside.

### 5.1 Human walk [V phases; U stylized timing]

- **Real:** stance about 60% and swing 40%. Two double-support windows of about 10 to 12% each [V].
- **Real cadence:** 100 to 115 steps/min, so a cycle is 1.05 to 1.2 s (32 to 36 frames). The game default is a **32-frame cycle (16 per step)**. Brisk stylized walks use 24 frames.

| Frame (32 cycle) | Pose | Left leg | Right leg | Hips (COM) | Torso and arms |
|---|---|---|---|---|---|
| 0 | **Contact L** | Heel strikes ahead, knee nearly straight, toes up | Toe behind, about to lift | Mid height; pelvis rotated forward on the left by about 4 to 8° | Arms at max swing: R arm forward, L arm back. Chest counter-rotates |
| 4 | **Down** (L loading) | Knee flexes 15 to 20°, foot flat | Lifts off, knee bending | **Lowest.** Pelvis drops on the R (swing) side by about 4 to 6° | Arms pass back toward center. Head lags 1 to 2 frames |
| 8 | **Passing** | Straight under the body, weight on L | Knee about 60° flex, passing L, foot lowest clearance | Rising | Arms near the sides. Shoulders level |
| 12 | **Up** | Heel rising, push-off | Swinging forward, extending | **Highest** | Arms swinging toward the opposite extreme |
| 16 | **Contact R** | Mirror of frame 0 | n/a | n/a | n/a |
| 20 / 24 / 28 | Down R / Passing / Up | Mirrors of 4 / 8 / 12 | n/a | n/a | n/a |
| 32 | = frame 0 | | | | |

- **Vertical bob:** 2 per cycle (low at Down, high at Up). Amplitude about 2 to 4 cm real, so 0.1 to 0.2 studs on a 5-stud character; push to 0.3 for stylized [U].
- **Pelvis:** side-to-side shift toward the stance leg, 1 per cycle, peaking at Passing.
- **Arms:** opposite to the legs. Elbows flex more on the forward swing. The hand path is a shallow arc, lowest at the sides.
- **Head:** counters the pelvis bob slightly and stays level. Its rotation lags the chest by 2 frames.
- **Foot roll:** heel at Contact, flat at Down, toe at Up. The toe bends at the MTP joint for push-off. **Lock planted feet (zero slide).** The planted foot's world speed must be 0 between contact and lift.

### 5.2 Human run [V stance %; U frames]

- **Real:** stance about 40% and swing about 60% at jogging; sprint stance falls further. There is **no double support** [V].
- **Game default:** a **20-frame cycle** (10 per step). Sprints use 16.

| Frame (20 cycle) | Pose | Notes |
|---|---|---|
| 0 | **Contact L** | Foot lands under or just ahead of the hips (not far ahead). Knee about 20° bent. Body leans forward 5 to 15° |
| 2 | **Down / compression** | Lowest COM; knee about 40° flex; arms passing the sides |
| 4 | **Push-off** | Stance leg extends fully behind; swing thigh drives forward and up (hip flex about 60 to 80°) |
| 6 | **Flight (up)** | Highest COM; both feet off the ground. Swing heel tucks toward the butt (knee flex 100 to 130°) |
| 10 | **Contact R** | Mirror |
| 20 | = 0 | |

Arms pump front to back with the elbows fixed around 90°. The hands go from about chin height down to the hip. The torso twists less than in a walk but leans more.

### 5.3 Quadruped walk (dog, cat, horse) [V order; U frames]

- **Order:** **LH, LF, RH, RF**, a quarter cycle apart (lateral-sequence walk). Duty factor 0.6 to 0.75, so 2 or 3 feet are always down [V].
- **Horse walk:** 0.7 to 1.1 strides/s, so a 27 to 43 frame cycle. **Dog walk default: a 32-frame cycle** [V for horse].

| Frame (32 cycle) | Contact (foot strikes) | Lift-off (about 25 to 35% cycle later than the previous foot's strike) | Feet on the ground after the event |
|---|---|---|---|
| 0 | **LH** strikes | LF lifted at about frame 30 | 3 (LH, RF, RH; RH lifting soon) |
| 8 | **LF** strikes | RH lifted at about frame 6 | 3 |
| 16 | **RH** strikes | RF lifts at about frame 14 | 3 |
| 24 | **RF** strikes | LH lifts at about frame 22 | 3 |
| 32 | = 0 | | |

Each foot is in the air for about 8 to 10 frames of 32 (duty about 0.7).

- **Golden rule:** when a front leg is at contact, the same-side hind leg is about at passing [V].
- **Spine:**
  - The hips bob twice per cycle and the shoulders twice, offset (two bouncing balls) [V].
  - The hips rise when the hind leg on that side is straight under them.
  - The hips have more vertical bounce than the chest [V].
  - The pelvis rolls side to side once per cycle. The tail counters the pelvis with a 2 to 3 frame lag.
- **Head:** dogs and cats keep it fairly level. **Horses nod in walk:** the head goes down as each forefoot lands [U].
- **Scapula slides** forward and back with each front step. More slide reads looser [V].

### 5.4 Trot [V]

Diagonal pairs move together: **LH+RF, then RH+LF**. Duty factor about 0.5, with a short float between pairs at speed. Horse trot runs 1.4 to 2.0 strides/s (15 to 21 frames); dogs are faster [V for horse].

| Frame (16 cycle, dog) | Event | Notes |
|---|---|---|
| 0 | **LH + RF contact** | Body lowest at frame 2 |
| 6 | LH + RF lift | Short float frames 6 to 8 (fast trot) |
| 8 | **RH + LF contact** | n/a |
| 14 | RH + LF lift | n/a |
| 16 | = 0 | |

For a horse, use a **20-frame cycle** with contacts at 0 and 10. The back stays level and rigid, and the **head is steady** (no nod at the trot). The tail bounces once per diagonal [U].

### 5.5 Canter, right lead (horse) [V 3-beat; U frames]

Three beats plus suspension: **LH, then RH+LF together, then RF (leading foreleg)**, then air.

| Frame (20 cycle) | Event |
|---|---|
| 0 | **Beat 1: LH** (outside hind) strikes; the horse is "sitting" back |
| 4 | **Beat 2: RH + LF** (diagonal pair) |
| 8 | **Beat 3: RF** (lead fore), the last foot to leave |
| 13 to 19 | **Suspension**: all feet up, legs gathered |
| 20 | = 0 |

The body **rocks**: the forehand goes up at beat 1 and down at beat 3. The head and neck nod down at beat 3. The left lead mirrors this.

### 5.6 Gallop [V 4-beat + suspension; U frames]

- **Horse transverse gallop, right lead:** **LH, RH, LF, RF**, then a gathered suspension. Thoroughbreds run about 2 to 2.3 strides/s, so **13 to 15 frames per stride** [V].

| Frame (14 cycle, horse) | Event | Spine |
|---|---|---|
| 0 | LH strikes | Back extended, hinds reaching forward |
| 2 | RH strikes | n/a |
| 5 | LF strikes | Neck and head lowest |
| 7 | RF strikes (lead) | n/a |
| 9 to 13 | **Suspension, legs gathered** under the body | Back slightly flexed |
| 14 | = 0 | |

- **Dog rotary gallop:**
  - Order LH, RH, RF, LF (going around the body), or its mirror.
  - Double-suspension sighthounds (greyhound, whippet) fly twice per stride [V]: an **extended** flight after the hinds push off (fully stretched) and a **gathered** flight after the fores push off (legs crossed under).
  - Spine flex and extension is huge (±20 to 30°) [U].
  - Greyhound stride is about 3 to 3.5 Hz, so about 9 frames: stylize to **12** [U].

| Frame (12 cycle, greyhound) | Event | Spine |
|---|---|---|
| 0 | LH strikes | Flexing (rounding) |
| 1 | RH strikes | Max flex at frame 2 |
| 3 to 4 | Hinds push off, then **extended flight** frames 4 to 6 | Fully extended |
| 6 | RF strikes | n/a |
| 7 | LF strikes | n/a |
| 9 to 11 | Fores push off, then **gathered flight** | Flexing, legs crossed under |
| 12 | = 0 | |

### 5.7 Hops and jumps [V frog phases; U frames]

**Frog jump:** the phases are preparation, takeoff (rapid synchronous hind extension), flight, and landing. Forelimbs land first, then the hinds swing forward under the body [V].

| Frame | Frog / hopping blob | Bunny half-bound | Kangaroo |
|---|---|---|---|
| 0 to 4 | Crouch (anticipation), squash 10 to 20% | Crouch | Tail planted, crouch |
| 4 to 6 | **Launch**: hind legs straighten in 2 frames. Stretch along the path 10 to 15% | Hinds push; fores lift first | Both hind feet push together |
| 6 to 16 | **Flight** on a parabolic arc. Legs trail straight, then begin tucking at the apex (frame 11) | Body arches; hinds swing forward past the fores | Tail swings down as the body pitches forward; legs swing forward for landing |
| 16 | **Fores contact** (frog/bunny) or both feet (kangaroo, blob) | Fores land | Feet land together |
| 16 to 18 | Squash 15 to 25%, holding volume (widen) | **Hinds land ahead of the fores** | Tail touches at slow speed |
| 18 to 24 | Recover, settle with a 1-frame overshoot | Fores lift, cycle repeats | Rebound straight into the next hop (elastic, little recovery) |

A **looping hop** for a blob pet runs 20 to 24 frames. The squash (Out) and stretch (In) both use quick ease.

**Jump arc rule:** height follows a parabola. Spacing is closest at the apex: use ease-out going up and ease-in coming down on the root's vertical axis, and keep horizontal travel linear [U].

### 5.8 Fish swim, four modes [V for St and amplitude; U for wavelengths and frames]

**Physics to set frequency:** Strouhal **St = f·A/U ≈ 0.2 to 0.4**, with A the peak-to-peak tail amplitude, about 0.2 L [V]. So **f ≈ 1 to 2 × speed in body lengths/s**. Cruising runs 1 to 2 L/s, giving tail beats of 1 to 4 Hz (7 to 30 frames).

**Key with `key_travelling_wave()` (§9):**
- Per-joint angle = A(s)·sin(2π(t/P − s/λ)), where s runs from 0 at the head to 1 at the tail.
- λ = wavelength in body lengths, P = period in frames.

| Mode | Example | λ (body lengths) | Waves on body | Envelope A(s) | Head yaw | Tail beat (game) | Caudal fin lag |
|---|---|---|---|---|---|---|---|
| **Anguilliform** | Eel, lamprey, sea snake, axolotl | 0.6 to 0.7 | 1.5+ | `exp` (grows along the whole body; head moves noticeably) | ±4 to 8° | **P = 24 to 36** (slow, long body) | n/a (no distinct fin) |
| **Subcarangiform** | Trout, salmon, goldfish | 0.8 to 1.0 | about 1 | `quad`, with motion over the rear half | ±2 to 4° | **P = 16 to 24** | 90° (about P/4 frames) |
| **Carangiform** | Mackerel, jack, herring, most "generic fish" | about 1.0 | under 1 | `quad`, mostly the rear third | ±1 to 3° | **P = 12 to 20** | 90° |
| **Thunniform** | Tuna, shark, dolphin (vertical) | over 1 (wave confined to the peduncle) | about 0.3 visible | `peduncle` (last 20%) | about 0 to 1° | **P = 10 to 16**, with a stiff fin | 60 to 90°, fin stiff (little bend) |

**Frame table, carangiform, P = 16** (tail-tip lateral position; the head is opposite and small):

| Frame | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|---|---|---|
| Tail tip | Center, moving R | R 70% | **R max** | R 70% | Center | L 70% | **L max** | L 70% | = 0 |
| Caudal fin bend | **Max L-bend** (lagging) | n/a | Center | n/a | **Max R-bend** | n/a | Center | n/a | = 0 |
| Pectoral | Folded | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |

- **Labriform hover (wrasse, sunfish, any "idle fish"):**
  - Body near rigid; the tail wave runs at 0 to 20% (FishSim `HoverTailFrc` = 0.2) [V-repo].
  - **Pectoral fins row or flap at P = 10 to 20**, with left and right in phase for forward motion and out of phase to turn.
  - Body bob ±0.01 L at the same rate.
- **Turns:** add a lateral offset (bias) to the wave on the turn side. Lean the head into the turn first; the body follows 2 to 4 frames later. Speed up the beat, not only the angle.

### 5.9 Bird flap [V timing ratios; U frames]

- **Real:** pigeons beat 6 to 10 Hz, too fast for 30 fps (3 to 5 frames). In slow flight the downstroke is about 45% and the upstroke 55% (0.067 s down vs 0.083 s up) [V]. The upstroke **folds** (flexes) the wing more than the downstroke [V]. Large birds beat slower: about 2 to 4 Hz for crows, gulls and herons [U].
- **Game default:** a **12-frame flap** (2.5 Hz) for mid-size birds, 16 to 20 for big ones, and 6 to 8 for small ones (fluttery).

| Frame (12 cycle) | Wing | Body | Head | Tail |
|---|---|---|---|---|
| 0 | **Top**: fully up, extended, tips slightly back | Lowest | Stable (counters the body) | Spread |
| 2 | Downstroke, wing flat, tips **lagging** (bent up) | Rising | Stable | n/a |
| 5 | **Bottom**: wings down and forward, fully spread, tips catch up | **Highest** (lift pushes it up) | Stable | n/a |
| 6 to 7 | Upstroke begins: **elbow and wrist fold**, hand tucks | Falling | n/a | Lags 1 to 2 frames |
| 9 | Mid-upstroke: wing folded, humerus rising | n/a | n/a | n/a |
| 12 | = 0 | | | |

- The wingtip path is a figure-eight or oval seen from the side. Never animate just two poses (up/down) [V].
- Start the motion at the **shoulder (humerus)**. The forearm lags 1 frame, the hand 2, the primaries 2 to 3 [V].
- **Gliding:** wings fixed and slightly up (dihedral). Primaries spread. Small ±2° roll noise. A tail twist to steer.
- **Hover (hummingbird) and take-off:** the wings sweep forward and back in a near-horizontal figure-eight. The body is near vertical.

### 5.10 Snake slither [V modes; U numbers]

| Mode | How it works | Animate as |
|---|---|---|
| **Lateral undulation (serpentine)** | Waves go head to tail. Every point **slides along the same path** the head took [V] | `key_serpentine()` (§9) for in-place loops; for root motion, translate the root forward one wavelength per cycle. **No sideways slip** |
| **Sidewinding** | Static contact. Segments lift and are placed sequentially, so the body moves diagonally. Leaves J-shaped parallel tracks [V] | Travelling wave on lateral (Z) plus a second wave on vertical (X), 90° out of phase. Root moves about 45 to 60° to the body axis |
| **Concertina** | Bunch up, anchor the back, extend the front, anchor the front, pull up the back [V] | Alternating curl (high amplitude, short λ) and straighten. Hold anchor segments still |
| **Rectilinear** | Straight body; **belly skin** ripples while the skeleton glides [V] | Slow root translate plus a small up-down scale wave on belly bones. Big snakes (python) only |

**Serpentine defaults** (16 to 32 bones):
- 1.5 waves on the body.
- Lateral amplitude 0.1 to 0.15 L.
- **P = 30 frames** per wavelength of travel.
- The head lifts 0.03 to 0.05 L and yaws less than the body (it looks where it goes).

**Slither frame table** (16 bones, P = 30, 1.5 waves; "crest" is the lateral peak on the right):

| Frame | Crest position along the body (s, 0 = head) | Head | Tail tip |
|---|---|---|---|
| 0 | 0.17, 0.83 (two crests R, one L at 0.5) | Yaw R about 5° | Center, moving L |
| 10 | 0.39 R, 0.06 L forming at the neck | Center | L max |
| 20 | 0.61 R, 0.28 L | Yaw L about 5° | Center, moving R |
| 30 | = 0 (each crest has moved 2/3 L, one wavelength) | | |

Crests move tailward at λ/P = 0.022 L per frame. In root-motion clips the root moves forward at the same speed, so the crests stay fixed on the ground (no slip).

### 5.11 Insect, spider and crab gaits [V]

**Insect tripod:** tripod A = **L1 + R2 + L3**, tripod B = **R1 + L2 + R3**. Duty about 0.5 at speed [V].

| Frame (12 cycle) | Tripod A (L1 R2 L3) | Tripod B (R1 L2 R3) | Body |
|---|---|---|---|
| 0 | Lift (swing starts) | Plant | n/a |
| 3 | Swing apex (foot highest) | Stance, pushing back | Slight yaw toward tripod B's front leg side |
| 6 | Plant | Lift | n/a |
| 9 | Stance | Swing apex | Yaw back |
| 12 | = 0 | | |

- **Slow insect (wave gait):** one leg swings at a time, in a wave from **back to front** per side: L3, L2, L1, then R3, R2, R1. 24 to 36 frames [V].
- **Spider:** alternating tetrapod, commonly **L1 R2 L3 R4 vs R1 L2 R3 L4** [U: pairing not confirmed]. Spider duty about 0.63 to 0.68 [V], so legs overlap a little. Big spiders are less strictly alternating [V].
- **Procedural stepping (Sopiro, lchaumartin, CBerry22 repos):**
  - A foot steps when its target drifts more than `step_distance` away **and no adjacent leg is stepping**.
  - The foot path is `lerp(start, target, t) + up * sin(pi*t) * stepHeight` over `smoothness` frames.
  - Body height and up vector are the averaged leg normals, smoothed [V-repo].
- **Crabs:** walk **sideways**. Leading-side legs pull and trailing legs push. Legs alternate like a tetrapod.

### 5.12 Cephalopods and jellyfish [V ratios; U frames]

- **Jellyfish (Aurelia):**
  - Natural pulse about 0.24 Hz (4 s); fastest-swimming rate about 0.55 Hz [V].
  - **Contraction is faster than relaxation** [V]. At high rates the bell cannot fully relax [V].
  - **Game: a 45-frame pulse** (1.5 s), stylized faster than real.

| Frame (45) | Bell | Oral arms and tentacles |
|---|---|---|
| 0 to 10 | **Contract**: bell narrows 25 to 35%, gets taller. Ease-out (fast start) | Still trailing from the last pulse, streaming back |
| 10 to 30 | **Relax / refill**: bell widens past rest by about 5%. Slow ease-in-out | Lag 4 to 8 frames, then whip outward |
| 30 to 45 | Coast: tiny overshoot settle | Drift and sway (noise), sink slightly |

- **Squid jet:** mantle contracts in 4 to 6 frames, refills in 10 to 15. The body travels **mantle-first**. Arms come together and trail. Fins fold against the mantle during the jet and undulate during the cruise.
- **Octopus crawl:**
  - Arms reach in a staggered order (no strict gait). Each arm: reach (extend, tip leads), grip (hold), pull (body slides toward it).
  - The mantle bobs and lags behind.
  - Arm tips curl. **Never move all 8 arms in sync.** Offset each by 3 to 7 frames on a 40 to 60 frame loop.

### 5.13 Idle breathing and "alive" layers [V offsets; U numbers]

- **Real breathing:** 12 to 20 breaths/min at rest (3 to 5 s). Inhale shorter than exhale at rest (about 1:1.5 to 1:2) [U]. A sigh or effort breath can have a quick exhale [V].
- **Game idle:** a **90-frame loop** (3 s) with one breath. Use 60 frames for an energetic or small creature and 120 for calm or large.

| Frame (90 loop) | Belly / chest | Shoulders | Head / neck | Notes |
|---|---|---|---|---|
| 0 | Rest (exhaled) | Rest | Rest | n/a |
| 6 | Inhale begins | n/a | n/a | Chest leads |
| 36 | **Chest peak**: scale up 1 to 3% and/or rotate back 1 to 2° | n/a | n/a | n/a |
| 39 | n/a | **Shoulder peak** (rise 0.5 to 1°) | n/a | Lags 3 frames |
| 42 | n/a | n/a | **Head peak** (tip up 0.5 to 1°) | Lags 6 frames |
| 42 to 90 | Exhale: longer, ease-in-out | Follows | Follows | n/a |
| 90 | = 0 | | | |

- **Layer on top (all loopable, §9 `key_noise_layer`):**
  - Hip/root weight drift ±0.5 to 1° at harmonic 1.
  - Head look drift ±2 to 4° at harmonics 1 to 3.
  - Tail or ear drift ±3 to 6° at harmonics 2 to 3 with its own seed.
- **Blink:** close in 2 frames, hold 1, open in 3 to 4 (about 0.2 to 0.25 s). Blink once per 2 to 6 s. Put it in a separate additive or face track so the loop length does not dictate it [U].
- **Fidgets:** separate one-shot clips (ear flick, tail swish, look around, scratch) played at random 4 to 10 s intervals at Action priority over the base idle. This beats one long idle.

---

## 6. Animation craft for game loops

### 6.1 The 12 principles, applied to game clips [V Disney via repos and Game Developer]

| Principle | Game rule | Numbers |
|---|---|---|
| Squash and stretch | Keep volume (scale Y up means scale X and Z down by 1/√). Use it on landings, impacts, jumps and blobs | 5 to 10% subtle, 15 to 25% cartoony; landing squash 2 to 4 frames |
| Anticipation | Opposite motion before the action. Shorter in player actions (responsiveness), longer in enemy tells (fairness) | Player 2 to 4 frames; enemy telegraph 8 to 20 frames |
| Staging | Pose reads from the gameplay camera (Roblox third-person, behind and above) | Test at 128 px silhouette |
| Straight-ahead vs pose-to-pose | Key poses for actions (pose-to-pose). Procedural or physics for secondary (straight-ahead) | n/a |
| Follow-through and overlap | Parts settle after the body stops. Each link lags its parent | 1 to 4 frames per link; settle 6 to 15 frames |
| Slow in / slow out | Ease at extremes. A fast middle is what reads as weight | Bezier handles 0.33 to 0.7 of the segment (§9) |
| Arcs | Every extremity on a curve. Check motion paths | n/a |
| Secondary action | Ears, tail, cloth, breath, blinks. Never competes with the primary | Amplitude 10 to 30% of the primary |
| Timing | Frame count = weight and mood. Attack: startup / active / recovery | Hit-stop 2 to 5 frames [V] |
| Exaggeration | Push 20 to 30% beyond real for game readability [V] | n/a |
| Solid drawing | Consistent volumes. No twinning (left and right identical in time and pose) | Offset left/right by 1 to 2 frames; vary angles 10 to 20% |
| Appeal | Clear silhouette, asymmetry, personality in the idle | n/a |

### 6.2 Easing curves: which and when [V d3-ease / Blender API / LottieFiles]

| Curve | Shape | Use in creature animation | Avoid for |
|---|---|---|---|
| Linear | Constant speed | Root travel in loops, spinning props, conveyor or mechanical motion, wave phase | Any limb or body pose |
| Sine in-out | Gentlest ease | **Breathing, bobbing, floating, looping sway** (the loop default) [V] | Impacts |
| Quad / Cubic | Medium / strong ease | Most character moves: limb swings, head turns. Cubic in-out = classic slow-in/slow-out | n/a |
| Quart / Quint / Expo | Very sharp | Snaps, whips, fast attacks (expo-out = sudden stop), projectiles | Organic loops |
| Circ | Sharp at one end | Jump launch (circ-out), landing approach | n/a |
| **Back** | Overshoots then settles. Default overshoot s = 1.70158, about 10% [V] | Pops, ear or tail settle, head snap-to-look, "toy" UI pops | Heavy creatures (use 0.5 to 1.0) |
| **Elastic** | Decaying sine. Default amplitude 1, period 0.3 [V] | Springy antennae, jelly wobble, cartoon boing | Realistic motion, anything heavy |
| **Bounce** | Decaying parabolic bounces | Dropped objects, a landing ball, a coin settling | Limbs |
| Bezier (custom) | Anything | **The real tool:** shape each segment with handle length and angle | n/a |

- **Directional rule:** start of a move = ease-out of the key (fast start); arriving = ease-in. Loops use sine. Rotation progress is linear [V].
- **CSS-style bezier references:** `(0.175, 0.885, 0.32, 1.275)` = back-out pop; `(0.68, −0.55, 0.265, 1.55)` = back in-out [V-repo].
- **Material feel:** rigid has 0% overshoot, rubber 15 to 25%, fluid about 5%, heavy 0% plus a longer duration [V-repo].
- **Springs:** damping ratio below 1 oscillates, 1 is the fastest no-overshoot settle, above 1 is sluggish [V-repo].

### 6.3 Weight, overlap, drag and holds [U unless marked]

- **Weight checklist:**
  1. The COM sinks on contact (down pose after contact).
  2. Heavier creatures take longer to decelerate: more frames in the down pose, less overshoot.
  3. Joints compress under load (knees, fetlock, carpus hyperextension).
  4. The head and tail lag more on heavy creatures.
  5. Big creatures move slower in absolute time. Scale the cycle by about √(size ratio) (dynamic similarity: step frequency ∝ 1/√leg length) [U].
- **Drag chain:** each link takes the parent's motion **delayed by 1 to 3 frames and scaled by 0.7 to 0.9**. At the end of a move the tip overshoots and settles. Use `bake_spring_chain()` (§9), or offset keys by i × lag frames with wraparound in loops. The spring version measured a 3-frame lag on a 5-bone tail at 2.5 Hz [M].
- **Successive breaking of joints:** in a whip or swing, the base leads and each joint reverses direction later down the chain. The tip reverses last.
- **Moving holds:** never hold a pose perfectly still. Drift 1 to 3% (or 0.5 to 1°) during a hold, and settle in over 6 to 12 frames.
- **Arcs:** check the motion path of hands, feet, nose and tail tip. Fix with in-betweens; never fix by adding linear keys.

### 6.4 Game-anim specifics [V Roblox docs; U for practice]

- **30 fps, short clips:** walk 24 to 32, run 16 to 24, idle 60 to 120, attack 15 to 30 (startup, active, recovery), jump split into start, loop and land.
- **Loops:** the last key duplicates the first, with matching tangents. Roblox does not blend last to first [V]. In Blender, play frames 1..N and key N+1 = frame 1 to check the seam (`loop_check.py` in `blender-animation`).
- **In-place vs root motion:** Roblox Humanoid moves the character, so author locomotion **in place**. Feet must slide back at exactly the WalkSpeed the clip was authored for. Default WalkSpeed is 16 studs/s [U]. Scale `AnimationTrack:AdjustSpeed(actualSpeed / authoredSpeed)` at runtime.
  - **Stride check:** stride length per cycle = speed × cycle duration. Example: at 16 studs/s, a 32-frame (1.067 s) walk cycle moves 17 studs per cycle, which is too long for a 5-stud character. So stylized Roblox walks use shorter cycles (about 20 to 24 frames) and longer legs, or a slower WalkSpeed for creatures [U-derived].
- **Priorities and layers:**
  - Core for defaults. Idle for the base idle. Movement for walk and run. Action for attacks and emotes.
  - Fidgets at Action with partial weight, or masked by only keying the bones they need: **unkeyed joints fall through to lower priorities**, the cheap way to layer [U].
- **Fades:** Play fadeTime 0.1 to 0.2 s for locomotion swaps, 0.05 for snappy attacks [V default 0.1].
- **Key only what moves.** Fewer channels means smaller assets and better layering.
- **Easing inside Roblox:** the editor offers Linear, Constant, CubicV2, Elastic and Bounce per key [V]. Blender Bezier curves only survive when the export bakes or samples them. Keep Blender `Bake Animation` on for animation FBX.

---

## 7. Per-body-plan cheat sheets: "check before keying"

### Human / R15
- [ ] Bend signs tested: knee flexion −X (R15, derived) and elbow +X; verify with one key.
- [ ] Elbows point back and knees forward. Hand palm faces the thigh at rest.
- [ ] Walk: Contact, Down, Passing, Up per step. Hips lowest at Down, highest at Up.
- [ ] Pelvis rotates with the forward leg and the chest counter-rotates. Arms swing opposite the legs.
- [ ] Planted foot does not slide. The loop seam matches.
- [ ] Head lags the chest by 1 to 2 frames. No two parts peak together.

### Dog / cat / horse
- [ ] Front: scapula slides, elbow back, **carpus folds back**. Hind: stifle forward, **hock back**. Horse stifle and hock linked.
- [ ] Footfall order LH, LF, RH, RF (walk) or diagonal (trot). Gallop has suspension.
- [ ] Two bouncing balls: hips and chest bob offset. The hips bob more.
- [ ] Tail and ears lag 2 to 4 frames. The cat tail moves constantly.
- [ ] The horse head nods in walk and canter, not at the trot. Dog and cat heads stay level.

### Bird
- [ ] Visible backward joint = ankle; the knee is hidden and points forward.
- [ ] Elbow and wrist fold together; wings Z-fold at rest.
- [ ] Downstroke shorter than upstroke. The wing folds on the upstroke. Shoulder leads, hand lags.
- [ ] Body moves opposite to the wings. The head is stabilized.
- [ ] Walking birds bob the head: thrust forward, then hold still in space while the body catches up [U].

### Fish
- [ ] Right mode chosen (anguilliform, subcarangiform, carangiform, thunniform, or fin-based).
- [ ] Wave travels head to tail. Amplitude grows to about 0.2 L peak to peak at the tail.
- [ ] Head yaw is small. The caudal fin lags about 90°.
- [ ] Pectorals folded at cruise, flapping at hover, flared to brake. Dorsal and anal sway with 1 to 2 frames lag.
- [ ] Beat frequency matches speed (f ≈ 1 to 2 × L/s).

### Snake / lizard
- [ ] Snake: path-follow (no slip), even amplitude, head lifted and steadier than the body.
- [ ] Per-bone limit about ±22.5°. Mode matches the terrain (sidewind on sand).
- [ ] Lizard: sprawl, diagonal limbs, spine C-curve toward the planted forefoot, tail counter-swing.

### Insect / spider
- [ ] Legs attach to the thorax (insect) or cephalothorax (spider), never the abdomen.
- [ ] Femur up, tibia down (tented). Tripod L1 R2 L3 / R1 L2 R3 (insect).
- [ ] Body bobs and yaws slightly per tripod. Antennae and pedipalps move constantly, offset.

### Cephalopod / jellyfish
- [ ] No fixed elbows; spline or long chains.
- [ ] Jets go mantle-first with arms trailing.
- [ ] Jelly contraction is fast and relaxation slow. Tentacles lag 4 to 10 frames.

### Every clip
- [ ] No final linear keys on body parts.
- [ ] Seam identical (values and tangents).
- [ ] Arcs checked.
- [ ] Silhouette reads at gameplay distance.
- [ ] Only needed channels keyed.
- [ ] 30 fps.
- [ ] Priority set.

---

## 8. Common directional mistakes (the ones that actually happen)

| Mistake | Why it happens | Fix |
|---|---|---|
| Knee bends backward on a biped | Roll left at default; sign guessed | Aim Z into the fold (posterior for knees), then +X = flex. Test with `bend_sign()` |
| Dog front leg bends like a human knee | The front "knee" is treated as a knee | It is a wrist: the paw folds **back and up** |
| Hock bends forward | The hock is treated as a knee | The hock is the heel: the foot swings **forward** when the hock flexes; the point of the hock goes back and up |
| Bird visible joint bends forward | The visible joint is taken for the knee | It is the ankle. The knee is hidden and points forward |
| Fish wave runs tail to head | Wrong phase sign | Phase must be `t − s/λ` (it falls with s) |
| Mirrored leg twists | Roll copied instead of mirrored | Symmetrize; check that the roll signs are opposite |
| Loop pops at the seam | Last key not equal to first, or tangents differ | Copy the first key to N; run `loop_check.py` |
| Snake waves grow toward the tail | Fish envelope applied to a snake | Use `key_serpentine()` (even amplitude, path-follow) |
| Wings flap as a plank | One bone or no fold | Shoulder, elbow and wrist chain with coupled fold; lag down the chain |
| Euler flips at 90° | Twist axis on the outside of the Euler order | Use `XYZ`/`ZYX` (Y in the middle) or quaternion for balls |

---

## 9. Procedural recipes in bpy

**Status:** all functions below were **run headless in Blender 4.5 on 2026-11-15** [M]. The self-test results:
- `+Z rotation → tail to −X`: confirmed.
- `+X → tail to +Z`: confirmed.
- Knee with Z aimed backward: `+X` moves the foot back (flexion), confirmed.
- Seams of the wave, serpentine, spring and noise layers: 0.000°.
- Spring tail tip lag: 3 frames.

Blender 5.x keeps `bpy_extras.anim_utils.action_get_channelbag_for_slot`, but this module was not run on 5.x this session. The full file is `motion_recipes.py`; paste the functions you need into an MCP `execute_blender_code` call.

```python
import bpy, math, random
from mathutils import Vector

def fcurves_of(ob):
    """F-curves of an object's action on Blender 4.4+ (slotted actions) and older."""
    act = ob.animation_data.action
    try:
        from bpy_extras import anim_utils
        cb = anim_utils.action_get_channelbag_for_slot(act, ob.animation_data.action_slot)
        if cb is not None:
            return cb.fcurves
    except (ImportError, AttributeError):
        pass
    return act.fcurves

def find_fcurve(ob, bone, prop="rotation_euler", index=0):
    path = f'pose.bones["{bone}"].{prop}'
    for fc in fcurves_of(ob):
        if fc.data_path == path and fc.array_index == index:
            return fc
    return None

def make_chain(name="Chain", n=8, length=2.0, direction=(0, 1, 0)):
    """Connected chain from the origin along `direction` (a -Y-facing fish: tail runs +Y). Z aimed up."""
    arm = bpy.data.armatures.new(name)
    ob = bpy.data.objects.new(name, arm)
    bpy.context.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode='EDIT')
    d = Vector(direction).normalized() * (length / n)
    prev, names = None, []
    for i in range(n):
        eb = arm.edit_bones.new(f"{name}_{i:02d}")
        eb.head, eb.tail = d * i, d * (i + 1)
        eb.align_roll(Vector((0, 0, 1)))       # aims local Z; lateral bend = local Z rotation
        if prev:
            eb.parent, eb.use_connect = prev, True
        prev = eb
        names.append(eb.name)
    bpy.ops.object.mode_set(mode='OBJECT')
    for n_ in names:
        ob.pose.bones[n_].rotation_mode = 'XYZ'
    return ob, names
```

### 9.1 Bend sign: never guess a direction

```python
def bend_sign(ob, bone, world_dir, axis='X', deg=10.0):
    """+1 if a positive rotation about the bone's local `axis` moves its tail toward world_dir."""
    pb = ob.pose.bones[bone]
    mode = pb.rotation_mode
    pb.rotation_mode = 'XYZ'
    old = pb.rotation_euler.copy()
    bpy.context.view_layer.update()
    t0 = ob.matrix_world @ pb.tail
    pb.rotation_euler["XYZ".index(axis)] += math.radians(deg)
    bpy.context.view_layer.update()
    t1 = ob.matrix_world @ pb.tail
    pb.rotation_euler = old
    pb.rotation_mode = mode
    bpy.context.view_layer.update()
    return 1 if (t1 - t0).dot(Vector(world_dir)) > 0 else -1

# Setting a knee so +X = flexion (character faces -Y, so "behind" = +Y):
#   in EDIT mode: arm.edit_bones["shin"].align_roll(Vector((0, 1, 0)))
#   then assert bend_sign(rig, "shin", (0, 1, 0), 'X') == 1
# Elbow: align_roll toward the front of the upper arm (where the forearm folds to).
```

### 9.2 Travelling wave (fish, tails, tentacles, fins)

```python
def envelope(s, kind):
    if kind == "quad":     return s * s                                   # carangiform / subcarangiform
    if kind == "exp":      return (math.exp(2.0 * s) - 1) / (math.exp(2.0) - 1)  # anguilliform
    if kind == "peduncle": return max(0.0, (s - 0.8) / 0.2) ** 2          # thunniform
    return s

def key_travelling_wave(ob, bones, period=20, wavelength=1.0, amp_head=1.0, amp_tail=12.0,
                        kind="quad", axis='Z', start=1, step=1, phase=0.0):
    """Per-joint angle = A(s) * sin(2pi(t/period - s/wavelength) + phase), s: 0 head .. 1 tail.
    Wave travels head->tail; frame start+period equals frame start (exact loop)."""
    n, idx = len(bones), "XYZ".index(axis)
    for f in range(0, period + 1, step):
        t = f / period
        for i, name in enumerate(bones):
            s = i / (n - 1) if n > 1 else 0.0
            a = math.radians(amp_head + (amp_tail - amp_head) * envelope(s, kind))
            pb = ob.pose.bones[name]
            pb.rotation_euler[idx] = a * math.sin(2 * math.pi * (t - s / wavelength) + phase)
            pb.keyframe_insert("rotation_euler", index=idx, frame=start + f)

# Presets (8-bone body, per-joint degrees; angles add down the chain):
#   eel:      key_travelling_wave(r, b, period=30, wavelength=0.65, amp_head=3, amp_tail=14, kind="exp")
#   trout:    key_travelling_wave(r, b, period=20, wavelength=0.9,  amp_head=1, amp_tail=12, kind="quad")
#   mackerel: key_travelling_wave(r, b, period=16, wavelength=1.0,  amp_head=0.5, amp_tail=12, kind="quad")
#   tuna:     key_travelling_wave(r, b, period=12, wavelength=1.3,  amp_head=0, amp_tail=18, kind="peduncle")
#   caudal fin bone: same call on [fin] with phase=-math.pi/2 (90 deg lag)
#   dog tail wag: key_travelling_wave(r, tail, period=8, wavelength=2.5, amp_head=15, amp_tail=25, kind="lin")
#   pectoral hover: on each fin bone, axis='X', period=14; right fin phase=0, left phase=0 (forward) or pi (turn)
#   sidewinding: lateral wave on Z plus the same wave on X with phase=math.pi/2
```

### 9.3 Path-follow serpentine (snakes: no slip, even amplitude)

```python
def key_serpentine(ob, bones, period=30, waves_on_body=1.5, lateral_amp=0.12, axis='Z', start=1):
    """In-place lateral undulation. The body lies on y = A sin(2pi u/lam); each bone's local angle is
    the tangent-angle difference to its parent, so the shape is a true sine path (not stacked sines).
    lateral_amp is in body lengths. One loop = pattern sliding one wavelength."""
    n = len(bones); lam = 1.0 / waves_on_body; seg = 1.0 / n
    k = 2 * math.pi / lam; idx = "XYZ".index(axis)
    for f in range(period + 1):
        shift = (f / period) * lam
        world = [math.atan(lateral_amp * k * math.cos(k * (shift - (i + 0.5) * seg))) for i in range(n)]
        for i, name in enumerate(bones):
            pb = ob.pose.bones[name]
            pb.rotation_euler[idx] = world[i] - (world[i - 1] if i else 0.0)
            pb.keyframe_insert("rotation_euler", index=idx, frame=start + f)
# Root motion version: also key the root moving forward by lam * body_length per period, linear.
```

### 9.4 Loopable noise layers (idles that feel alive)

```python
def loop_noise(length, harmonics=(1, 2, 3), amps=(1.0, 0.45, 0.2), seed=0):
    """Sum of sines on INTEGER harmonics of the loop length: organic but seamless."""
    rng = random.Random(seed)
    ph = [rng.uniform(0, 2 * math.pi) for _ in harmonics]
    def f(frame):
        t = frame / length
        return sum(a * math.sin(2 * math.pi * h * t + p) for h, a, p in zip(harmonics, amps, ph))
    return f

def key_noise_layer(ob, bone, length=90, deg=(1.5, 1.0, 0.8), seed=1, start=1, step=3):
    """Small drift on all three axes, a different seed per axis and per bone; sparse keys."""
    pb = ob.pose.bones[bone]
    pb.rotation_mode = 'XYZ'
    gens = [loop_noise(length, seed=seed * 10 + a) for a in range(3)]
    for f in list(range(0, length, step)) + [length]:
        for a in range(3):
            pb.rotation_euler[a] = math.radians(deg[a]) * gens[a](f) / 1.65   # 1.65 = sum(amps)
            pb.keyframe_insert("rotation_euler", index=a, frame=start + f)
```

- **Breathing:** key the chest X (or scale) with `0.5*(1-cos(2pi t))` over the loop, where t = f/length. Key shoulders with the same function shifted +3 frames and the head with +6 frames (§5.13).
- **Non-loop noise:** use the F-curve modifier `fc.modifiers.new('NOISE')` (`scale`, `strength`, `phase`, `offset`, `blend_in`, `blend_out`). It is **not loopable and does not export unless baked** [U].

### 9.5 Follow-through: damped spring chain, baked

```python
def bake_spring_chain(ob, driver_bone, chain, start=1, end=48, axis=0, freq_hz=3.0, damping=0.35,
                      fps=30, substeps=8, loop=True):
    """Each chain bone keeps its world angle (inertia) and is spring-pulled back to its parent:
    W'' = -w^2 (W - P) - 2 z w (W' - P'); local = W - P. Per axis, 1-D.
    loop=True simulates the cycle twice and keys the 2nd pass (steady-state warm-up), then forces the seam."""
    src = find_fcurve(ob, driver_bone, "rotation_euler", axis)
    length = end - start; w = 2 * math.pi * freq_hz; dt = 1.0 / (fps * substeps); n = len(chain)
    W, V, prevP, out = [0.0] * n, [0.0] * n, [None] * n, {}
    for p in range(2 if loop else 1):
        for f in range(length + 1):
            for s in range(substeps):
                tf = start + ((f + s / substeps) % length if loop else f + s / substeps)
                parent_world = src.evaluate(tf) if src else 0.0
                for i in range(n):
                    P = parent_world
                    Pv = 0.0 if prevP[i] is None else (P - prevP[i]) / dt
                    prevP[i] = P
                    V[i] += (-w * w * (W[i] - P) - 2 * damping * w * (V[i] - Pv)) * dt
                    W[i] += V[i] * dt
                    parent_world = W[i]
            if p == (1 if loop else 0):
                prev = src.evaluate(start + (f % length if loop else f)) if src else 0.0
                for i in range(n):
                    out[(i, f)] = W[i] - prev
                    prev = W[i]
    for (i, f), v in out.items():
        pb = ob.pose.bones[chain[i]]
        pb.rotation_mode = 'XYZ'
        pb.rotation_euler[axis] = v
        pb.keyframe_insert("rotation_euler", index=axis, frame=start + f)
    if loop:
        for name in chain:
            fc = find_fcurve(ob, name, "rotation_euler", axis)
            first = fc.evaluate(start)
            for kp in fc.keyframe_points:
                if abs(kp.co.x - end) < 0.01:
                    kp.co.y = first
            fc.update()
# Tuning: freq_hz 1.5-2 = heavy tail / long ears; 3-5 = light antennae, small ears; damping 0.2 floppy,
# 0.4 natural, 0.7 stiff. Run once per axis (0 = X pitch, 2 = Z yaw). Root driver must be keyed first.
```

- **Simpler offset method for loops:** copy the parent's curve to each child, shifted by `i*lag` frames with wraparound and scaled by `0.85**i`.
- **Live (non-baked) options:** Wiggle 2, Spring Bones or the Damped Track Chain add-ons (§Repos). Always **bake** before export.

### 9.6 Easing through F-curve handles and Blender easing modes

```python
def ease_segment(fc, frame_a, frame_b, ease_out=0.5, ease_in=0.5):
    """Shape the segment between two keys. 0 = handle aims at the other key (sharp, near linear),
    1/3 = Blender-like smooth, up to ~0.9 = strong slow-in/slow-out. Flat handles: no overshoot."""
    ka = next(k for k in fc.keyframe_points if abs(k.co.x - frame_a) < 0.01)
    kb = next(k for k in fc.keyframe_points if abs(k.co.x - frame_b) < 0.01)
    dx = kb.co.x - ka.co.x
    for kp in (ka, kb):
        kp.interpolation = 'BEZIER'
        kp.handle_left_type = kp.handle_right_type = 'FREE'
    ka.handle_right = (ka.co.x + dx * ease_out, ka.co.y if ease_out else kb.co.y)
    kb.handle_left  = (kb.co.x - dx * ease_in,  kb.co.y if ease_in  else ka.co.y)
    fc.update()

def set_easing(fc, frame, kind='BACK', easing='EASE_OUT', back=1.70158, amplitude=0.0, period=0.0):
    """Built-in easing for the segment that STARTS at `frame`.
    kind: SINE QUAD CUBIC QUART QUINT EXPO CIRC BACK BOUNCE ELASTIC; easing: AUTO EASE_IN EASE_OUT EASE_IN_OUT"""
    for kp in fc.keyframe_points:
        if abs(kp.co.x - frame) < 0.01:
            kp.interpolation = kind
            kp.easing = easing
            if kind == 'BACK':
                kp.back = back
            if kind == 'ELASTIC':
                kp.amplitude, kp.period = amplitude, period
    fc.update()

def make_cyclic(ob):
    """Preview only: Cycles modifier on every curve. Bake before export (modifiers do not export)."""
    for fc in fcurves_of(ob):
        if not any(m.type == 'CYCLES' for m in fc.modifiers):
            fc.modifiers.new('CYCLES')
```

**Handle cheat sheet** [V Blender API; U for shapes]:
- `AUTO_CLAMPED` = smooth with no overshoot at extremes (the safe default).
- `AUTO` can overshoot.
- `VECTOR` = sharp corner (impacts, contacts).
- `ALIGNED` = smooth but editable.
- `FREE` = independent.
- A heavy body lands with a **vector or very short in-handle** (hard stop) and a **long out-handle** on the recovery.
- A float or apex is a **long flat handle on both sides**.

### 9.7 Other patterns (code sketches) [U]

- **Coupled joints with drivers:**
  - Bird wrist follows the elbow: `d = pb_wrist.driver_add("rotation_euler", 0).driver; d.expression = "elbow*1.1"`. Add a SINGLE_PROP variable `elbow` pointing to `pose.bones["forearm"].rotation_euler[0]`.
  - Horse hock follows the stifle the same way at about 1.0.
- **Foot lock in place:** IK target bones in world space. Key them static during stance, and slide them back linearly at the walk speed for in-place clips. Bake IK to the FK deform bones before export (`bake_action.py` in `blender-animation`).
- **Procedural leg stepping (insects, spiders, robots):** raycast the target below a hip-offset point. Step when the foot is more than `step_distance` from the target and the neighbour leg is planted. The path is `lerp + sin(pi*t)*h`. Duration 4 to 8 frames. Body Z = average foot Z plus height, smoothed by 1/(1+smoothness) [V-repo].

---

## 10. Sources

### Biomechanics and anatomy (papers, reference texts, vet and zoology)
1. Lauder & Tytell 2006, *Hydrodynamics of undulatory propulsion* (swim mode definitions): https://sites.harvard.edu/glauder/files/2022/03/Lauder.Tytell.2006.pdf
2. Di Santo et al. 2021 PNAS via USGS, *Convergence of undulatory swimming kinematics across a diversity of fishes*: https://www.usgs.gov/publications/convergence-undulatory-swimming-kinematics-across-diversity-fishes
3. Zenodo record of the same dataset: https://zenodo.org/records/4623882
4. *How fish power swimming: 3D CFD* (amplitude envelope forms): https://arxiv.org/pdf/1812.02410
5. *Flow transitions and mapping for undulating swimmers*: https://arxiv.org/pdf/1912.09646
6. Taylor/Gazzola, Strouhal and tail amplitude, via *Scaling laws for caudal fin swimmers*: https://arxiv.org/html/2507.11665v2
7. Rohr & Fish 2004, *Strouhal numbers and optimization of swimming by odontocete cetaceans*, JEB: https://cob.silverchair.com/jeb/article/207/10/1633/14703/Strouhal-numbers-and-optimization-of-swimming-by
8. JEB 211:2931, pelvic fin braking role: https://cob.silverchair.com/jeb/article-pdf/211/18/2931/1558121/2931.pdf
9. Animals 2019 equine gait review (PMC6826507): https://pmc.ncbi.nlm.nih.gov/articles/PMC6826507
10. Montana State, horse locomotion: https://animalrangeextension.montana.edu/equine/locomotion.html
11. Univ. of Arizona open textbook, *Horse Gaits*: https://opentextbooks.library.arizona.edu/app/uploads/sites/274/2023/11/Horse-Gaits.pdf
12. Thoroughbred stride frequency study (JEB 209:4389): https://cob.silverchair.com/jeb/article-pdf/209/21/4389/1541743/4389.pdf
13. Cartmill et al. 2002, *Support polygons and symmetrical gaits in mammals*: https://www.originalwisdom.com/wp-content/uploads/bsk-pdf-manager/2019/10/Cartmill-et-al_2002_Support-polygons-and-symmetrical-gaits-in-mammals.pdf
14. Multi-legged locomotion framework (Hildebrand duty factor and phase): https://arxiv.org/pdf/2112.00662
15. Canine gait (Wikipedia): https://en.wikipedia.org/wiki/Canine_gait
16. Univ. of Minnesota vet anatomy gait glossary: https://vanat.ahc.umn.edu/gaits/glossary.html
17. Formenton et al. 2019, goniometry in French Bulldogs: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6923198/
18. Goniometry in Miniature Poodle, Yorkshire Terrier, Dachshund (VIN/WSAVA): https://www.vin.com/doc/?id=3860983
19. Frontiers Vet Sci 2019, Anatolian Shepherd goniometry: https://www.frontiersin.org/articles/10.3389/fvets.2019.00424
20. Catster, feline direct registering: https://www.catster.com/guides/what-is-feline-direct-registering-why-do-cats-do-it/
21. Fear Free, cat movement and gait: https://fearfreehappyhomes.com/what-movement-and-gait-tell-you-about-your-cat/
22. Bird feet and legs (Wikipedia): https://en.wikipedia.org/wiki/Bird_feet_and_legs
23. Birds-online, legs and feet (hidden knee): https://www.birds-online.de/wp/?p=20276
24. Britannica, bird skeleton: https://www.britannica.com/animal/bird-animal/Skeleton
25. Pigeon slow-flight wake (wingbeat and stroke timing): https://typeset.io/pdf/momentum-and-energy-in-the-wake-of-a-pigeon-columba-livia-in-4nt38b6vbe.pdf
26. Ros et al. 2011 PNAS, pigeon turning: https://sites.bu.edu/pierson/files/2021/05/ros2011pnas.pdf
27. Magpie and pigeon flight kinematics (upstroke flexion): https://typeset.io/pdf/flight-kinematics-of-black-billed-magpies-and-pigeons-over-a-3znrg2t2m9.pdf
28. Biewener lab, pigeon ascending and descending flight: https://biewenerlab.oeb.harvard.edu/publications/kinematics-and-power-requirements-ascending-and-descending-flight-pigeon
29. Jayne 2020, *What defines different modes of snake locomotion?*: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7391877/
30. Britannica, snake locomotion: https://www.britannica.com/animal/snake/Locomotion
31. Reilly & Delancey 1997, sprawling locomotion in *Sceloporus*: https://cob.silverchair.com/jeb/article/200/4/753/7444/Sprawling-locomotion-in-the-lizard-Sceloporus
32. Nature Sci Rep 2020, lizard rib and vertebra motion: https://www.nature.com/articles/s41598-020-64140-y
33. JEB 215:4255, *Quadrupedal gaits in hexapod animals*: https://cob.silverchair.com/jeb/article-split/215/24/4255/11167/Quadrupedal-gaits-in-hexapod-animals-inter-leg
34. NCSU General Entomology, insect locomotion: https://genent.cals.ncsu.edu/bug-bytes/thorax/locomotion
35. Wolfram demo, simplified arthropod gaits: https://demonstrations.wolfram.com/SimplifiedModelsOfTerrestrialArthropodGaits/
36. Spider joint kinematics under different ground conditions (PMC6935789): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6935789/
37. *Cupiennius salei* running coordination (PMC3689776): https://pmc.ncbi.nlm.nih.gov/articles/PMC3689776
38. Frog fore and hindlimb cooperation in jumping (PMC8216972): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8216972/
39. *Kassina maculata* jump-angle control: https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_crossref_primary_10_1242_jeb_144279
40. Jellyfish swimming frequency and kinematics (PMC6989144): https://pmc.ncbi.nlm.nih.gov/articles/PMC6989144
41. Jellyfish pulse phases across species (PMC3816424 fig): https://pmc.ncbi.nlm.nih.gov/articles/PMC3816424/figure/fig03
42. Science Friday, jet-setting cephalopods: https://www.sciencefriday.com/educational-resources/jet-setting-cephalopods/
43. Scientific American, octopus moves: https://www.scientificamerican.com/blog/octopus-chronicles/new-views-into-the-octopuse28099s-bizarre-moves/
44. JEB 209:3697, *Abdopus aculeatus* locomotion: https://cob.silverchair.com/jeb/article-split/209/19/3697/16345/Locomotion-by-Abdopus-aculeatus-Cephalopoda
45. Bipedal gait cycle (Wikipedia): https://en.wikipedia.org/wiki/Bipedal_gait_cycle
46. Univ. of Missouri PM&R, normal gait: https://medicine.missouri.edu/sites/default/files/pm-r/Normal_Gait.pdf
47. Lower-limb walking pattern (Wikipedia): https://www.wikipedia.com/wiki/Lower-limb_walking_pattern
48. Normal gait joint angle table (PMC555760 T3): https://pmc.ncbi.nlm.nih.gov/articles/PMC555760/table/T3
49. Physiopedia, running biomechanics: https://www.physio-pedia.com/Running_Biomechanics
50. AAOS-derived ROM normal values (SNCC table): https://www.sncc.ca/resources/Documents/Dragon%20Boat/2024%20CCWCs/range%20of%20motion%20normal%20values.pdf
51. Soucie et al. 2010 normative ROM (Scribd copy): https://www.scribd.com/document/632231471/soucie2010
52. Proko, human proportions in cranial units: https://proko.com/course-lesson/human-proportions-cranial-units/notes
53. Making Comics, standard proportions: https://makingcomics.com/2014/01/19/standard-proportions-human-body/
54. Plaid Online, horse head-length proportions: https://plaidonline.com/inspire-and-create/article/how-to-draw-a-horse
55. Art Nerds, horse general proportions: https://artnerds.substack.com/p/drawing-horses-general-proportions
56. Smithsonian, Muybridge and the galloping horse: https://www.smithsonianmag.com/smithsonian-institution/how-19th-century-photographer-first-gif-galloping-horse-180970990/

### Animator guides, talks and books
57. Richard Williams, *The Animator's Survival Kit* (archive text): https://dn721807.ca.archive.org/0/items/taskav-01/The__Animator%27s_Survival_Kit%5B1%5D_text.pdf
58. Monmouth Univ., walk cycle after Williams: https://animation.monmouth.edu/instruct/?p=351
59. School of Motion, walk cycle reference list: https://schoolofmotion.com/blog/walk-cycle-reference-ultimate-list-for-animators
60. Game Developer, *Animating four-legged beasts*: https://gamedeveloper.com/art/animating-four-legged-beasts
61. Agora, dog walk cycle step by step: https://agora.community/content/dog-walk-cycle-step-by-step
62. Autodesk 3ds Max help, quadruped foreleg and hind leg blocking: https://download.autodesk.com/us/3dsmax/2011/help/files/WS1a9193826455f5ff-e569a012180ce5891143f.htm
63. Toon Boom, four-legged walk basics: https://learn.toonboom.com/modules/four-legged-walk-cycle-animation/topic/four-legged-walk-basics
64. Animation Mentor, animating birds in flight: https://www.animationmentor.com/blog/tutorial-how-to-animate-birds-in-flight/
65. DreamWorks, *Flap Flap Away: animation cycle multiplexing*: https://research.dreamworks.com/wp-content/uploads/2019/10/talk_multiplexing_stage2.pdf
66. Animation Mentor, breathing and idle offsets: https://www.animationmentor.com/?p=87282
67. AnimSchool, *Breathing life into idle animations*: https://blog.animschool.edu/2024/06/14/breathing-life-into-idle-animations
68. Polycount, looping cycle tangents: https://polycount.com/discussion/193143/any-tips-or-tricks-on-how-to-properly-loop-animation-cycles
69. Game Developer, *The 12 principles of animation in video games* (Jonathan Cooper, Game Anim): https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games
70. Routledge, *Game Anim* 2nd ed.: https://www.routledge.com/Game-Anim-Video-Game-Animation-Explained/Cooper/p/book/9780367707651
71. GDC 2014 Animation Bootcamp, David Rosen, *An Indie Approach to Procedural Animation*: https://gdcvault.com/play/1020583
72. Game Developer, video of Rosen's talk: https://gamedeveloper.com/design/video-an-indie-approach-to-procedural-animation
73. Agora, *Overlapping action through the miracle of physics* (Moss): https://agora.community/content/overlapping-action-through-the-miracle-of-physics
74. easings.net cheat sheet: https://easings.net

### Blender and Roblox docs
75. Blender manual, Bone Roll: https://docs.blender.org/manual/en/latest/animation/armatures/bones/editing/bone_roll.html
76. Blender manual, bone structure: https://docs.blender.org/manual/en/latest/animation/armatures/bones/structure.html
77. Blender Python API, Keyframe (interpolation, easing, handles, back, amplitude, period): https://docs.blender.org/api/current/bpy.types.Keyframe.html
78. Blender 2.5 Character Animation Cookbook, bone orientations: https://packtpub.com/en-gb/product/blender-25-character-animation-cookbook-9781849513203/chapter/get-rigging-1/section/defining-good-orientations-for-your-bones-ch01lvl1sec08
79. CG Cookie, bone roll vs pole angle: https://cgcookie.com/community/21901-bone-roll-v-pole-angle
80. Blender bug T79092, Rigify knee bend direction: https://developer.blender.org/T79092
81. Roblox, Motor6D reference: https://create.roblox.com/docs/reference/engine/classes/Motor6D.md
82. Roblox, AnimationPriority enum: https://create.roblox.com/docs/reference/engine/enums/AnimationPriority
83. Roblox, Animation Editor (30 fps, easing styles, looping): https://create.roblox.com/docs/animation/editor.md
84. Roblox, AnimationTrack reference: https://create.roblox.com/docs/reference/engine/classes/AnimationTrack
85. robloxapi, AnimationTrack defaults: https://robloxapi.github.io/ref/class/AnimationTrack.html
86. Roblox, character body specifications: https://create.roblox.com/docs/art/avatar/specifications
87. Roblox, rigging overview: https://create.roblox.com/docs/art/modeling/rigging.md
88. Roblox, HumanoidRigDescription: https://create.roblox.com/docs/reference/engine/classes/HumanoidRigDescription.md
89. Roblox, characters overview: https://create.roblox.com/docs/characters.md

---

## 11. Repos cloned

There are 24 repos, all opened and read (README or SKILL). Each is at `C:\Users\Eriol\skills-library\anatomy-motion\<owner>_<repo>` with `.git` deleted. No downloaded code was run.

1. **dylantarre/animation-principles**: 144 Claude skills on the 12 principles. `01-by-domain/game-development` and `03-by-role-persona/game-designer` give game mappings (hit-stop 2 to 5 frames, exaggerate 20 to 30%).
2. **LottieFiles/motion-design-skill**: agent skill with timing and easing tables, spring stiffness and damping, overshoot budgets, material-based easing (`reference/timing-easing-tables.md`).
3. **ai/easings.net**: source of the standard easing cheat sheet (names and curve shapes).
4. **d3/d3-ease**: exact easing math. Back overshoot 1.70158, elastic amplitude 1 and period 0.3, bounce. Copy formulas from `src/`.
5. **argonautcode/animal-proc-anim**: tiny Processing sketches of a fish, snake and lizard on a distance-constrained chain with a ±π/8 joint clamp. The cleanest reference for chain-follow bodies and fin placement.
6. **nerk987/FishSim**: Blender add-on that simulates fish swimming on a Rigify shark or goldfish rig. Read `FishSim.py` for tail period, max angles, a 90° tail-fin phase, and pectoral hover parameters.
7. **Sopiro/Unity-Procedural-Animation**: IK-driven 4-legged, 6-legged and dog procedural walkers. Step trigger and sin-arc foot path.
8. **lchaumartin/SpiderProceduralAnimation**: Unity spider with raycast leg targets, alternating steps, and body alignment from leg normals.
9. **lchaumartin/HumanoidProceduralAnimation**: fully procedural humanoid walk (foot planting, step length, body bob).
10. **CBerry22/Godot-4.0-Procedural-Animation**: Godot spider bot. Its `step_distance` plus "adjacent leg not stepping" rule is the simplest readable version.
11. **jegor377/ProceduralWalk**: Godot humanoid procedural walk system (video linked).
12. **keijiro/CharacterRigTest**: Unity Animation Rigging procedural walk with no clips.
13. **keijiro/PuppetTest**: procedural dance from a few sine curves plus Perlin noise on an IK rig. Proof that layered noise reads as alive.
14. **xloveee/jiggle-physics**: reference standard for spring-bone jiggle. Closed-form damped oscillator `x'' = -ω²x - 2ζωx' - a_parent`, with ω ∝ 1/√size and seeded per bone so regions wobble out of sync.
15. **Vaei/StylizedDynamics**: UE5 stylized overlap and follow-through solver (inertia, velocity and acceleration influence, exaggeration). Its loop trick is a steady-state warm-up before baking.
16. **shengmingu/Damped-Track-Chain-For-Blender**: one-click Damped Track constraints down a bone chain with graded influence. Quick drag chains.
17. **shteeve3d/blender-wiggle-2**: Blender wiggle-bone physics with pinning, collision, and loop-aware baking to keys.
18. **artellblender/springbones**: early Blender spring-bone add-on (bouncy child bones, NLA bake). A toy, but simple to read.
19. **modenaxe/awesome-biomechanics**: curated list of biomechanics datasets, gait mocap, joint kinematics and animal anatomy. The place to find real data.
20. **TK-DZ/Roblox-IK-R15**: Blender R15 IK rig plus the RbxAnimations exporter workflow. A reference for IK controls on R15 and export steps.
21. **dillydog580/animate-roblox-characters**: full Claude/Codex skill for R6/R15 animation in Blender (phases, front/side review, no linear finals, foot-drift and loop thresholds, 24 to 32 frames at 30 fps). Its rules are worth copying even if you skip its toolchain.
22. **arjun988/blender-skills**: 94-skill pack. The `animation`, `rigging` and `creature-artist` skills hold the locomotion frame table (walk 24 to 32, run 16 to 24, idle 60 to 120) and the IK/FK table.
23. **buildwithhanif/claude-animation-skill**: 2D code animation skill with an anatomical ant rig on a real tripod gait. Good example of insect leg segments (femur, knee, tibia, tarsus) in a rig.
24. **bikotoru/roblox-ai-genkidama-pipeline**: Spanish setup guide for an AI R6 animation plus VFX pipeline (Blender MCP plus Studio MCP). It only lists other skills; low value beyond pointers.

`OpenQuadruped/spot_mini_mini` (Bezier gait generator) was started but abandoned at over 450 MB, and the partial clone was deleted.
