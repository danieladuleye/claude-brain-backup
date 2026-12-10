---
name: client-scaleto-streaming-law
description: never animate a replicated model with client ScaleTo under StreamingEnabled; parts that stream in mid-animation get multiplied and stay huge
metadata:
  node_type: memory
  type: feedback
  originSessionId: 45465b72-f902-4c96-82e6-ad03a8b5644c
  modified: 2026-11-06T01:47:11.147Z
---

Client-side squash/pop animations must not use `Model:ScaleTo` on a server-replicated model when StreamingEnabled is on (My Soccer Card Empire, 2026-11-05). ScaleTo is relative to the parts present at the time it runs. A part that streamed in while the bag was popped down to 5% got blown up 20x by the final "restore" ScaleTo, and it stayed that way. Daniel saw it as the counter bag suddenly going huge and blocking the till view. I first misdiagnosed it as a camera occluder.

**Why:** with ModelStreamingMode Default, parts arrive one by one. Relative scaling compounds on whatever is there. Re-reading `GetScale()` mid-animation also captures an inflated "rest" value.

**How to apply:**
- Snapshot each part's rest Size and pivot-relative offset once (add newly arrived parts at their server state). Set them absolutely every frame from that snapshot.
- Set `ModelStreamingMode = Atomic` on models the client animates.
- Stop touching the model once it changes hands, for example when it's renamed or reparented to an NPC.

The fix lives in CheckoutV3Client's `restOf`/`poseBag`/`animateBag`. Related: [[plot-growth]] (ScaleTo is ABSOLUTE), [[card-shop-rework-handoff]].
