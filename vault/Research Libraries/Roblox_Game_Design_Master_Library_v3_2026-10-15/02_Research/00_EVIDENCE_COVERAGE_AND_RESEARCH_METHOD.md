# Evidence coverage, verification and research workflow

## What was actually checked

- **21 caption pages**, one per Tizzy upload visible in the [indexed channel catalog](https://prepublish.ai/youtube-channel/tizzyrblx12), were opened via web research. Direct caption links and individual notes are in the transcript atlas and CSV.
- The **four highest-priority caption sources** (design taxonomy, five viral qualities, measuring stats, monetization) and **LiveOps** were inspected in particular detail. Other recordings receive more concise summaries; the atlas is not a sentence-by-sentence annotation.
- Official Creator Hub docs were checked for core loops, design for Roblox, discovery, funnels, monetization, economies and paid random items. These should supersede influencer videos on policy or platform algorithm details.
- Relevant Game Maker's Toolkit, GDC, Razbuten, GameAnalytics and open-source reference resources were separately identified. **Most of these additional videos are curated for future study, not claimed to be transcript-reviewed.**
- `_JyiKfNNqls`: both the YouTube page and an alternate transcript URL failed to resolve. The correct title/content remains **unknown**.

## What this library means by 'analyzed'

**For a transcript-backed entry:** source page found, captions available, claim/theme extracted, design action derived, caveat documented, link preserved. **Not** proof the speaker's financial figures are true, a product remains current, or their exact demonstration was independently reproduced in Roblox Studio.

**For a supplementary video:** title, origin and link verified where possible, plus a reason to watch. These are called *curated*, not *fully analyzed*.

**For game examples:** unless directly tested, examples reflect a speaker's account of a game at the time of recording. Do not treat them as the current mechanics of the live game.

## Reliability order

1. A live playable build, instrumented outcomes and observed representative users are the best evidence of **that build's** actual player experience.
2. Official platform documentation is the best evidence for Roblox API/policy/discovery definitions.
3. Original developer GDC talks/postmortems and creator video captions offer situated experience, not controlled scientific proof.
4. Aggregators and public comments offer ideas and cross-references, often not independently checked.
5. Our design prescriptions are **hypotheses** until tested.

## How to capture new videos (repeatable protocol)

1. Record the canonical YouTube URL, creator, publication date, duration and topic.
2. Try video captions or an accessible authorized transcript page. Store **the URL**, not a full republished copyrighted transcript.
3. Extract speaker's **claim**, **evidence/example**, **hidden assumption**, **condition where it fails**, **principle**, and **testable design implication**.
4. Tag claims by area: `IDEA`, `FANTASY`, `ACTION`, `LOOP`, `RNG`, `TENSION`, `LEVEL`, `FTUE`, `PROGRESSION`, `SOCIAL`, `LIVEOPS`, `DATA`, `DISCOVERY`, `MARKETING`, `MONETIZATION`, `PROCESS`.
5. If a creator gives a numeric benchmark, note the date, sample, cohort and whether it is a stated target, anecdote or verified measurement.
6. Compare any current platform-specific advice to **official** docs; mark differences and expiration risk.
7. Write one mini-experiment that might disprove the advice. Save outcome with date, cohort/device and build version.

### Source-analysis card

```text
Source ID:
Video/link:
Creator, publication date:
Transcript access: full captions / partial / none
Main claim:
Example the speaker gives:
What the source actually demonstrates:
What it DOES NOT demonstrate:
Game genres where this might apply:
Alternative explanation:
Low-cost test (player action, condition, metric, guardrail):
Source confidence: primary / transcript / indirect / hypothesis
Next check date:
```

## Common errors to avoid

**Survivorship bias:** a successful creator discusses their hits, not the full distribution of unseen failures. **Selection bias:** players who reach late zones are already unusual. **Causal confusion:** a retention increase that coincided with a patch may come from traffic-source changes. **Overgeneralization:** an action game's useful chase mechanic may make a cozy game worse. **Metric gaming:** AFK playtime can grow without improved enjoyment. **Compliance drift:** Roblox paid-item and discovery requirements can change.

## Revisit schedule (manual checklist, not an automatic service)

- Before every release: official monetization, paid RNG, input, performance and current analytics definitions.
- Every 30–60 days during active research: creator channel uploads and major discovery documentation changes.
- After each player test: update tested hypotheses and add observed player behavior to the decision log.
