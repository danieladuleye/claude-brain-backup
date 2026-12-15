# T08: Seven gray Cubes `OWN6huwRFro`, "Modeling LOW POLY muscle car in Blender - FULL TUTORIAL" (54:18)

The subject is a 1970 Plymouth Barracuda (Hemi 'Cuda), built from the-blueprints.com sheets (L 4742, WB 2743 mm). The video has **no voice-over**: whisper only picked up the outro. It was studied from on-screen captions and frames sampled every 30 s (`tutorial_sheets.png`).

## His method (4 parts plus paint)
1. Add the blueprint as a reference image, then scale and centre it on the grid.
   - Start from a cube and give it a name.
   - Add loop cuts, then match the rows to the side view first, then the top and front views.
   - "We are only blocking shape, but still, be precise."
   - Delete the bottom face in perspective view, then mirror.
2. Pull the greenhouse up from the roof faces.
   - "A lot of tiny adjustments makes a difference."
   - Add a couple of loop cuts for arch definition, plus more geometry where it's missing.
   - Fix triangles by merging vertices; G G slides a vertex along its edge.
   - Push the arch faces inward to make the wheel well.
3. Front end: a grille with horizontal slats, round quad headlights in bezels, and a hood vent.
   - "Move the centre of the frame a bit up."
4. Window, rear end and rims.
   - "Define the grid on the light by adding loop cuts as it shows": the taillight bars.
5. Paint: **mark sharp** on the panel edges, then materials from a library. His final is sage green with a black vinyl roof.

## Our build (`build_cuda.py`, headless, stages S1 to S5)
- **S1:** a box section lofted through 13 blueprint stations.
- **S2:** a 7-point section (hood crown, fender top, belt crease, side bulge, rocker tuck) plus a 4-ring greenhouse that sits on the belt.
- **S3:** 12-sided arch cutters (EXACT boolean with material transfer), so the cutter walls become the dark wheel wells.
- **S4:**
  - the nose inset into a grille recess, with 5 chrome slats, a centre divider and quad 12-gon headlights in chrome bezels
  - a hood vent with a dark mouth
  - an inset tail panel and red taillights with chrome bars
  - straight chrome bumpers with angled end pieces
  - mirrors
- **S5:** glass panels inset so the paint-coloured frames form the pillars, 16-sided tyres, 10-sided rims and hubs, and the sage and black palette.
- About 1.7k triangles in total, flat shaded, no bevels.

## Mistakes made and fixed
- **Greenhouse ring order.** The first ring ran centre → right → left, so one quad spanned the bottom and the left roof panel was missing. An open shell sitting on the body must run **left base → left roof edge → centre → right roof edge → right base**.
- **Cabin too short.** The first greenhouse ran from -0.55 to 1.02 m and looked like a stubby pickup cab. The 'Cuda's windshield foot is about -0.78 and its rear-window foot about +1.30, so the greenhouse is about 2.1 m long: nearly half the car.
