# Frame-by-frame study notes

One file per video, written after actually looking at the frames. Started 2026-12-10, after Daniel pointed out that none of the 393 videos had been studied frame by frame.

## Method used for every video
1. **Script:** read `transcript.txt` (timestamps) to find where the real demonstration happens.
2. **Pass:** look at the existing 4-second contact sheets, `sheet_NN.jpg` (9 tiles = 36 s each).
3. **Frame by frame:** extract the key demo at full frame rate with `dense.py` (`step 1` = every frame), cropping to the canvas when it's a screen recording. Count the frames, the drawings, the holds and the spacing.
4. **Write the note:** what is shown frame by frame (numbers), the technique in my own words, and what to change in my own work. Then add `STUDIED` on the first line of the video folder's notes so `video_index.py` counts it.

## Order
1. tier1_foundations
2. tier2_body_mechanics
3. tier4_smears_2dfx
4. tier3_anime_sakuga
5. tier5_krita_tools
6. rbx_* (Roblox rigs/IK/combat)
7. extra_gamefeel_design, ui
8. Brainrot / Blender modelling folders

The running list of lessons that change how I animate is in [LESSONS.md](LESSONS.md).
