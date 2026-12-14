STUDIED 2026-12-14
# Fixing AI Roblox animations (`Studio MCP` + `IK`): 4-step stunt direction, live wall `IK`, and hit-freeze frames
6:55 (414.9s) long, 60 fps. Practical guide to avoiding stiff/clipping Claude-generated Roblox animations by pairing Studio MCP with procedural `IK` targets, momentum-linked clips, and melee hitstop.

## What the frames show
- **0:00–2:14 (Blind prompt failure -> `Move the Platform` IK proof):** shows a bare `"do parkour"` prompt climbing thin air (`0:00.0`), then switches to live **procedural `IK`** (`2:14.3`) so raising or shifting the wall platform automatically keeps hands planted on the real top edge (`4:28.6` *"Follow the Structure"*).
- **4:28 (Stunt-director workflow, hitstop & rigged NPCs):** contrasts robotic continuous sword passes against crisp **micro hit-freeze (hitstop)** on blade contact, and demonstrates pre-rigged custom creatures (monkeys/bosses/armor) running the shared combat/traversal state machine.

## Technique (my words)
1. **Direct AI animations in 4 strict steps:**
   - **One move per prompt** (act like a stunt director: exact hands, hips, landing).
   - **Tie limb endpoints to real geometry via `IK`** instead of hardcoding world heights.
   - **Chain entry/exit velocities (`Run -> Vault -> Climb`)** so transitions never stall momentum.
   - **Review visually from the gameplay camera** describing visible flaws plainly (`"grip off, slash crosses behind back"`).
2. **Add brief hit-freeze (`hitstop`) frames on melee impact:** instantly gives lightweight procedural/AI swings heavy impact weight.

## What I take / fix
- **Real-world `IKControl` target raycasts + hitstop impact frames + gameplay-camera review** are mandatory whenever generating or tuning Roblox combat/parkour systems via Studio MCP.
