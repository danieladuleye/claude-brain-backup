---
tags: [roblox, research-inbox, game-design, solo-production]
status: unverified prototype hypothesis; verified public listing snapshot
reviewed: 2026-11-05
---

# Arcade train dispatch and solo production screening

Proposed disposable test: **Don't Crash the Trains!** A player flips a physical turnout to divert a toy train out of a collision. One board, fixed angled camera, switch and hold/release, three reviewed timings, instant retry. Use train tail clearance and occupied blocks to force different decisions. No vehicle physics, route editor, saves, packages or monetization for the first test.

## Evidence and caveats

- [Official Roblox Charts](https://www.roblox.com/charts?device=all&country=all), ~08:29 UTC November 5, all devices/locations confirmed by Explore response: 473 rows / 333 distinct experiences across five nonempty sorts. Native omni-search returned 40 ranked listings for each of 28 distinct terms across the two passes after retries. A point snapshot does not establish retention, spend, or originality.
- **Direct competitor comes from a functional synonym.** Searching “train signal” uncovered [UK Signaller](https://www.roblox.com/games/106462336149416) (41 CCU; timely route assignment, panel, AI covers empty roles) and [Signal Box Simulator](https://www.roblox.com/games/14083738037) (61 CCU; switches and crash sandbox, ~9.27M visits). [Toy Trains](https://www.roblox.com/games/17367418320) (754) shares physical route changes and toy trains. [Stop The Train](https://www.roblox.com/games/80603493249773) (1,542) shares the train spectacle but advertises blocking trains with carried objects. Distinguish the same job, the same input, and the same packaging when checking collisions.
- [Conduct](https://www.northplay.co/project/conduct), [Train Conductor World](https://www.voxelagents.com/), and [Routes](https://play.google.com/store/apps/details?id=master.routes.all.aboard) are independent implementations of timed train routing off-platform. On Roblox, [LINE UP! Metro Tycoon](https://www.roblox.com/games/76792629643884) (~5.7k) and [Overcrowded!](https://www.roblox.com/games/134664803444813) (60) show why subject interest and an imported mechanic must be assessed separately. Metadata only, no sessions played.
- Flood gate defense was parked: [Stop The Tsunami!](https://www.roblox.com/games/71586501620185) already sells protecting a town, and plausible water effects are a cost risk. One-charge demolition was parked: [Demolition Contracts](https://www.roblox.com/games/134382555200905) covers the job, and [Destruction Engine Testing](https://www.roblox.com/games/104624310093499) sets a spectacle expectation that lightweight staged collapse may not meet.

## Transferable lessons

- A rules-first art budget pays off when one **physical arrangement** can produce several different correct actions. Show why the previous answer fails before making another level. Author a safe input sequence and common failure for every shipped scenario. Daily selection among checked cases is cheaper and safer than generating arbitrary timed schedules.
- In a small skill game, test whether a short earned artifact is equipped before budgeting cosmetic content or monetization. Acquiring content and wanting to display it are different outcomes.
- Pipeline: one Studio blockout with a recoverable baseline; one Blender import probe for an asset that improves the silhouette; a phone-sized reference mock and editable Studio templates; client-only effects against server-validated outcomes; a complete cold start and clean reset before expansion. [Beyond the Dark architecture](https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture) and [Roblox's external UI workflow](https://devforum.roblox.com/t/integrating-external-applications-into-your-ui-design/3266163/1) support the workflow choices. The concept-specific pipeline remains untested.
- Gate: 6–10 hours max for the first test. Track thumbnail comprehension, first action, voluntary third attempt and changed decisions separately. After one focused retest, shelve if it is legible and people still don't repeat. EXPLODE, LAST and EARN all remain hypotheses.

Related: [[Roblox Experience Teardown and Iteration Method]], [[2026-10-29 - Evergreen Roblox Games - Replay Value and Solo Production]], [[2026-11-02 - ChatGPT research distilled]], [[2026-11-01 - Concept screen - puzzle, word and pool lanes]].
