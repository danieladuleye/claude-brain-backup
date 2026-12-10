# Research method and evidence limits

## What was done

Both requested ChatGPT conversations were read through the available chat retrieval. The new research then used web searches, direct primary-source retrieval, Roblox's public chart and games APIs, the official Creator Hub source repository, original research papers or abstracts, public practitioner essays, and Developer Forum discussions. A collection script recorded retrieval metadata and text hashes. No account cookies or credentials were used.

The 500-resource requirement is met by distinct publicly identified resources in the register. Counts are broken out by instructional/documentary resources and game listings. A listing is not a research paper. Search-result pages, alternate mirrors, failed pages, and untranscribed videos do not become additional substantive text sources merely to raise the count.

The exact audited counts are generated in `00-START-HERE.md` and `audit.json`; they take precedence over provisional progress messages. The registry contains failed and limited-access leads for transparency, with `counts_as_checked_resource=false` where appropriate. They can still be useful later without being counted as completed reading.

## Depth is recorded, not implied by a large number

| Label | Meaning |
|---|---|
| Synthesis source | A source or relevant portion explicitly used in the written analysis |
| Text screened | Substantive text was retrieved and screened for topic, availability, and source type; not a claim of line-by-line study |
| Listing reviewed | Creator description and API metadata checked; not a gameplay test |
| Chart snapshot | Rank and public counters retrieved at a recorded time |
| Video lead | Title, public description, or old secondary summary; full viewing not claimed |
| Limited/unavailable | Missing, blocked, empty, maintenance page, or too little substantive text |

Automated breadth and concentrated synthesis are different activities. The collector makes the breadth auditable; the chapters make explicit interpretations and practical tests. A count is not an indication of equal evidentiary weight.

## Source classes

Official current documentation is the best source for documented platform behavior. It is still general guidance and may contain errors or change. Original empirical research supports conclusions in its studied populations and designs. Practitioner reports provide useful design reasoning and experience, but can suffer from selection, hindsight, and commercial incentives. Community threads reveal problems and possible explanations; their outcomes are seldom independently measured.

Game descriptions are marketing claims. A public counter is an observation. Our explanations of why mechanics might appeal are hypotheses. A low-poly screenshot supplies almost no direct evidence of development cost. These distinctions remain in force even when a game is very popular.

## Chart sampling

The sample uses the first 25 entries from each of 14 genre-trending sorts exposed by Roblox's public sitemap, plus five general sorts: Top Trending, Up-and-Coming, Top Playing Now, Fun with Friends, and Top Revisited. Full retrieved responses are retained in the working snapshot; the published atlas presents 25 entries per surface. Universe IDs deduplicate games appearing in several sorts. Each game's creator description was fetched in batched public Games API requests.

The session was unauthenticated. The public sort response defaulted to Computer and inferred location context, while Top Playing Now explicitly described all devices and locations. No country or device override was sent in these requests. Do not relabel the entire sample worldwide, Canadian-mobile, or representative of all users. The data retains the actual request URLs and response subtitles.

The current genre taxonomy also includes Education, Social, and Utility & Other. No equivalent working dedicated trending surface for those categories was exposed in this collection. A Music endpoint also failed; Music is represented through relevant parent categories in the documented taxonomy. No independent ranking for these gaps is claimed.

Trending rank does not equal CCU rank. One snapshot cannot establish sustained growth, D1, profit, acquisition spend, or causal effects. Historical counts mentioned in the chats were not combined into a fabricated time series. Public counters can also be affected by update timing and platform events.

## Duplicate handling

The publisher normalizes ordinary URL variants, documentation index routes, forum post paths, and identifiable mirrors. A Creator Hub document and its GitHub source count once. Identified alternate versions of the same paper or transcript are grouped. Repeated appearances of the same game count once, using universe ID when available and place ID for supplemental listings.

A revised essay and an older version are not automatically independent evidence. The register groups obvious cases. Distinct chapters of a tutorial remain distinct resources, but they are labeled instructional implementation material rather than independent psychological evidence. Do not infer “500 studies agree” from this collection.

## Video coverage

The October 15 vault contains a 21-video Tizzy transcript synthesis. That secondary synthesis was reviewed, with its original date and creator-claim caveats retained. Current attempts to retrieve those third-party caption pages returned placeholder text. A public YouTube page exposed caption metadata, but its caption response was empty. No authentication or access-control bypass was attempted.

A later direct browser transcript export succeeded for three videos: Tizzy's game-design and game-metrics talks, and Roblox's core-loop explainer. Their complete exported transcripts were read and analyzed with timestamps in chapter 7. Tizzy's two exports are auto-generated captions, so names and exact wording can contain errors. These are newly reviewed transcripts, with no claim to full audiovisual viewing. Direct exports for the monetization, longevity, and onboarding videos returned no transcript. Those remain viewing leads.

Official companion documentation, accessible creator articles, and available presentation slides also supply text evidence. The viewing guide identifies further videos and a concrete analysis task for each. Video titles about guaranteed success, earnings, or a historical algorithm are not treated as proof. Raw transcripts remain working evidence and are excluded from the shared packet.

## What remains outside this edition

No newly conducted playthroughs across all reference games, timed player observations, recruited interviews, controlled game experiments, private analytics, revenue audits, or spending tests. These are the next evidence layer for a selected concept. This limitation prevents turning a desk-research judgment into a readiness claim; it does not prevent making a practical prototype recommendation.

The original Round 1–3 files referenced by the ChatGPT research conversation were not locally available, so their exact citations and cumulative source counts were not imported. The accessible chat narrative was reviewed. The prior Word GDD was available in the earlier review, but it is not used as an authoritative source for current policy or market claims.

## Reliability checks before publication

The packet is checked for unique canonical resource identities, count exclusions, explicit video labels, links to real local files, source URLs, missing sections, chart coverage, and the probability examples. Raw third-party bodies, install dependencies, and caches are excluded from the distributable ZIP. The text is original synthesis with linked attribution rather than a compilation of copied articles.

## Continuing the research usefully

Choose one decision and three to five comparison games: a leader, an emerging entrant, a smaller or unsuccessful example, and a structurally adjacent game. Play their first session, revisit a mature profile, inspect the purchase flow, and test alone where possible. Record exactly what changed after an hour and what remains desirable after ten hours. Watch recent unedited footage alongside edited creator videos.

Then test the smallest version of the uncertain mechanism in our own project. Further browsing should answer a decision that the existing library cannot answer. Research volume is valuable when it improves a build or kills a bad commitment, not when it postpones observation indefinitely.
