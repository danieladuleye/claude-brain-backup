STUDIED 2026-12-10
# Character run cycles, with breakdowns of anime run cycles (sakuga)
11:40 long. The creator's own run cycle of an armoured character, then construction overlays drawn on clips of professional anime runs (studied for technique only).

## What the frames show (every ~21 s)
- **0:20:** the pipeline: rough, then tie-down, then cleanup and colour.
- **0:40–1:20, arcs and spacing overlays:**
  - pink arcs traced by the elbow, knee and hand around the shoulder and hip pivots. **Limbs swing like pendulums and keep their length**;
  - orange spacing ticks along the arm arc: **bunched at the ends of the swing, wide in the middle**;
  - "FAVORING": at each end of the arm swing, two consecutive frames are nearly the same position.
- **2:20–3:50, the key pose sheet:** contact, then passing (the planted leg under the body, the back leg mid-swing), then down (the foot fully planted, the knee bent, the head lowest), then up (on the back toes, the knee bent, the front leg swung forward), then the next contact. **8 frames per stride** (6 for faster).
- **4:00–6:00, construction overlays on his close-up run:**
  - torso and pelvis drawn as tilted boxes with ellipses;
  - **at contact the torso tilts toward the camera and the pelvis away; on the other contact they swap; at passing both face forward.** They counter-rotate;
  - cylinder limbs with ellipse joints; small "flag" icons label the boxes' orientation.
- **6:00–8:30, a pro anime run:**
  - **6 frames on twos = only 3 drawings**: contact, down/passing combined, up held 2 frames;
  - the torso is completely horizontal to the ground; the near leg kicks above the body at contact; the body drops a lot at down;
  - the arms angle outward; the up pose is held 2 frames.
- **9:00–11:00, an FX-heavy run:** the figure is reduced to a construction pose (contact, down, up, contact) with a pink speed trail; the poses are extreme and the trail carries the speed.

## Technique (my words)
1. **Run = walk keys, faster:** contact, down, passing, up. Pro anime often skips the both-feet-off flight pose and goes straight from up to the next contact.
2. **8 frames per stride for a normal run, 6 for fast. On twos, a fast run can be only 3 drawings** if the poses are extreme.
3. **Limbs swing on arcs around fixed pivots with a constant length.** Track the elbow and knee paths.
4. **Ease the arm swing ends** (two near-identical frames at the extremes), with fast middles.
5. **Torso and pelvis counter-rotate** every stride (toward and away from the camera); at passing both are square.
6. **The bigger the speed, the more horizontal the torso** and the bigger the drop at down.

## What I change
- My run (run_poses.py) had the torso at a constant 20–22° lean with no counter-rotation, even arm spacing, and a flight pose drawn at mid-height.
- **Fix:**
  - lean 35–60° for a sprint;
  - put two near-identical frames at the arm extremes;
  - drop the body hard at down;
  - skip the flight frame;
  - consider 3 extreme drawings on twos for a fast sprint.
