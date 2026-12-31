# Movement and camera: swinging, flying, running up walls

Open this when you build a movement power, a camera, or a dash. Most of it is from the lead gameplay programmer of Marvel's Spider-Man, who shows what failed first ([Insomniac 0:02](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=2s)).

**Everything here is their experience in their own engine. The Roblox lines are my reading and nothing was tested in Studio.**

## The one rule
Start with real physics, then cheat in the player's favour, and never let them see the cheat. Go too far from real physics and people notice and hate it ([Insomniac 17:39](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=1059s)).

## 1. The player says where, the game finds how
**Do:** the stick gives a direction. The game picks the point to swing from.
**How they pick it:** give each point a score and take the best. The score looks at: does it lie where I'm pushing, is the line about the right length, is the angle about right, is it a corner (extra points when turning) ([Insomniac 8:51](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=531s)).
**What failed:** shooting a fan of rays. At 50 metres the gaps were 20 metres wide, so it missed flagpoles and whole corners ([Insomniac 3:17](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=197s)). They wrapped buildings in simple boxes and worked out points on the box sides, with one ray at the end to confirm.
**In Roblox:** tag simple invisible boxes on buildings, get the near ones with a spatial query, score points on their faces, then one raycast. Their search took about 2 milliseconds on a PS4 in a dense area ([Insomniac 57:48](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=3468s)), so don't do it every frame.

## 2. The invisible cheats
Every one fixed something players complained about.

| Players said | What they did |
|---|---|
| I can't swing in a straight line | The real pivot sits away from the wall, more in line with where you're going. The web you see still sticks to the wall ([Insomniac 18:29](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=1109s)) |
| No web near a roof | The hidden pivot may be higher than the building ([Insomniac 20:04](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=1204s)) |
| I clip the corner | Checks ahead push you a little sideways and soften the steering, so you "just made it" ([Insomniac 20:53](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=1253s)) |
| I hit the top of the building | The line gets shorter slowly, just enough to clear it ([Insomniac 21:42](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=1302s)) |
| I crash into cars and signs | An invisible floor lifts you over the street ([Insomniac 22:29](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=1349s)) |
| I'm thrown sideways after touching a corner | A small extra move turns you back the way you were going ([Insomniac 45:46](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=2746s)) |

**For flying:** same idea. A soft push away from walls, and a small lift over roof edges.

## 3. Let the speed carry over
**What failed:** for two years a jump off the web reached a planned height, by changing gravity each time. People called it heavy and slow, also in public after a demo. They dropped the plan, kept gravity the same, and used whatever speed you had. Fun went up at once ([Insomniac 23:17](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=1397s)).
**So:** don't tune a launch to a height. Tune it to feel like the speed you just built.

## 4. More control than physics would give
**What failed:** stiff steering in the air, to make a release "matter". Players circled around the place they wanted to land on.
**What worked:** much faster turning in the air, and strong braking when you pull back, from full speed to nothing in a moment ([Insomniac 40:12](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=2412s)). People never plan their braking, they go flat out until they're there.
**For flying in Roblox:** pull back should stop you hard. Test: can a new player land on a marked roof on the first try?

## 5. One thought, one button
**What failed:** three moves with three button combinations for "go to that thing". In the player's head it was one action. They merged them into one input ([Insomniac 42:35](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=2555s)).
**On a phone:** this matters twice. One button that does the right thing for what's in front of you.

## 6. The camera does half the work
- **Follow like you're being pulled, not like you're looking.** A camera that always turns to face your speed swings around wildly, and the controls turn with it. They let the player drag it on a pole behind them ([Insomniac 31:14](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=1874s)).
- **Wider view as you go faster.** The strongest sign of speed they found ([Insomniac 34:28](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=2068s)).
- **For a sudden burst, let the camera fall behind and catch up.** Don't jump the view angle around, it looks strange ([Insomniac 34:28](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=2068s)).
- **Same rules for every move.** Special camera shots per move looked great alone and like noise in a row ([Insomniac 36:06](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=2166s)).
- **Tilt a little in turns, with a switch to turn it off.** Too much makes people sick ([Insomniac 33:41](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=2021s)).
- **Down on the way down, up on the way up.** Move the character on the screen too, so you feel the arc ([Insomniac 32:50](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=1970s)).

## 7. Animations: cut them where the speed changes
**What failed:** one long animation stretched over the whole swing. On slow swings the kick looked limp.
**What worked:** three pieces. Way down, kick, way up. The two long ones may stretch. The kick always plays at full speed, started at the right moment by working out when you'll reach the bottom ([Insomniac 28:06](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=1686s)).
**For punches and landings:** the hit itself never gets stretched. Stretch the wind up. It also gives variety, since each piece can be swapped.

## 8. Start simple and find the problems by watching
Three things he'd tell any developer ([Insomniac 47:17](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=2837s)):
1. Build the simple version, and add a rule only when a real problem shows up.
2. Don't defend a design with reasons. If players feel it's wrong, it's wrong.
3. You're the worst tester of your own game, you play it the way you built it.

**The size of it:** a whole team worked on this, one of them for about two years only on wall crawling ([Insomniac 55:27](https://www.youtube.com/watch?v=OEaGEaCUq3g&t=3327s)), and they still call it a side feature because the camera has nowhere to go. One person should pick **one** way to move and make it great. (My reading.)
