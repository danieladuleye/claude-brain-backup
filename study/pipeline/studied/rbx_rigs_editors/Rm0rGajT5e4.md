STUDIED 2026-12-14
# Roblox Studio Curve/Graph Editor for weapon reloads: axis colors, weight, and avoiding spaghetti
3:12 long, 30 fps. Practical walkthrough of Roblox Studio's built-in Graph/Curve Editor using a gun reload animation.

## What the frames show
- **0:00–0:28:** opens a blocky pistol reload animation in Roblox Animation Editor and clicks the **Curve Editor** toggle button (`0:26`) to convert timeline keys into editable spline curves.
- **0:31–1:34 (rotation channels on `RightArm`):**
  - **Orange/Red curve (pitch / up-down rotation):** pulling the curve up then sharply down creates a snappy **"pistol whip" or mag-flick** (`0:52`); scooping the curve **downward first then back up** adds **heavy weight** (`1:07–1:22`).
  - **Blue curve (yaw / sideways twist):** useful for eject/tilt flicks (`1:26–1:31`).
  - **Purple curve (roll / side-to-side tilt)** (`1:34`).
- **1:37–2:15 (translation channels):** the bottom three curves control `X/Y/Z` position relative to keyframe space — **Green curve = up/down translation** (`2:01`), which should sag/dip lower when carrying a heavy gun/magazine so the arm feels burdened.
- **2:20–2:55 (`THE COMPLAINT`):** warns that `Ctrl`-selecting multiple limbs at once turns the Graph Editor into unreadable **"spaghetti"** (`2:28`) — edit **one limb/part at a time** so you can read individual pitch/position arcs cleanly.

## Technique (my words)
1. **Scoop curves downward for weight, peak upward for snappy flicks:** dipping rotation and `Y`-translation curves down before rising sells heavy weapons; sharp upward spikes sell light snappy actions like mag ejects.
2. **Always filter to one limb in the Curve Editor:** multi-selecting parts overlays 6+ curves per limb into spaghetti; polish `Torso` -> `RightArm` -> `LeftArm` individually.

## What I take / fix
- **Downward-scoop = heavy, upward-spike = snappy flick** is a great mental rule when polishing Roblox Curve Editor reloads, heavy swings, or carry animations.
- Never try to read multi-selected limbs in Studio's Curve Editor; isolate one joint at a time.
