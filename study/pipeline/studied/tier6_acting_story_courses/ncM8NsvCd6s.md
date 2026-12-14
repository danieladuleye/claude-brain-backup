STUDIED 2026-12-14
# Combining 2D Animation with Live-Action Footage (Tracking, Compositing & Camera Match) — `15:37, 23.98 fps, Howard (Animator Guild)`

## What the frames show
- **00:31.2–03:38.6:** Opens with 3D-camera/2D hybrid test shots (`maiden 3d test shot.fla`, blue hand-animated figure diving across 3D wooden stairs in `sheet_08.jpg` `00:31.5–00:35.5` and rising over live grass), alongside industry benchmarks (*Who Framed Roger Rabbit* shadow/light matching, live-action + CG/2D stunts).
- **04:09.8–08:19.5:** Demonstrates **live-action-to-2D workflow inside Flash/Animate (`Memories of the Past`)**: shoots plates (`parking-deck rooftop`, hand holding stylus, actor turning from studio wall `08:19.5`), exports video as an image sequence (`05:12.2–05:43.4`), imports into timeline (`06:14.7–07:48.3` `sheet_95.jpg` showing painted animated airplane streaks & hand interactions directly registered to live plates), and composites keyed live-action actor over an illustrated/3D alien window vista (`sheet_110.jpg` `08:10.5–08:14.5`) matching warm amber rim reflections across the floor.
- **08:50.8–15:05.4:** Breaks down hybrid music videos (*Royal Blood - Out of the Black* `08:50.8–09:22.0`, *Space Ghost* TV-frame comedy `10:55.7–11:26.9`, *Take On Me* portal match-cuts `15:05.4`), then explains **Part 3: Transition & Camera Matching (`10:24.4–14:37.0`)**: running **After Effects `3D Camera Tracker`** on moving sidewalks (`sheet_160.jpg` `11:59.0`), matching lens **Depth of Field (`sheet_182.jpg` `f/2.8` shallow vs `f/5.6` vs `f/11` deep)**, shutter motion blur (`13:31.8`), and matching Photoshop painted sky/city grading (`sheet_195.jpg` `14:33.0–14:37.0`) to live camera optics.

## Technique (my words)
1. **Image-sequence live plates right into Flash/Animate (`05:43.4–07:48.3`):** Rather than guessing parallax or perspective shifts over moving footage, import the live shot as an image sequence guide layer and draw 2D effects/characters registered pixel-for-pixel to real landmarks (`hands, horizon, floor shadows`).
2. **Match Camera Optics (`Tracker + Shutter + DOF f-stop`), not just Art Style:** 2D characters only look like they inhabit live-action worlds (*Roger Rabbit* rule) when 3D Camera Tracker pins ground planes (`sheet_160.jpg`), foreground/background blur follows the lens aperture (`f/2.8` vs `f/11` in `sheet_182.jpg`), and rim colors bounce across floors/walls (`sheet_110.jpg`).
3. **Separate Transition Beats Intentionally (`10:24.4`):** Blend live-action and 2D smoothly through shared framing (`mirror/window/TV portals` like *Take On Me* or *Space Ghost*) or matched camera movement rather than arbitrary jarring cuts.

## What I take / fix
- Always match simulated `Depth of Field` blur (`f/2.8` background falloff vs sharp focus plane) and floor contact shadows/reflections whenever compositing 2D cutouts onto real or 3D plates.
- Export live reference/plate footage at locked `24/25 fps` image sequences before drawing over them in Flash/Animate so timing never drifts from After Effects.
