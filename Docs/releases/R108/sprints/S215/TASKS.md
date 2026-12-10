# Tasks R108 / S215

Version 0.1 - cut 10 December 2026. Status: **Done (10 December 2026)**. Cut by the owner's instruction to build the P2 and P3 gaps while away, on the recommendations accepted by default.

- [x] Task 1: Tests first: clear match, close runner-up, margin edge, a miss, a group of one, top_k 1, the reply and the admin-only candidate list (P1)  [US-API02-018]
  - Completed: 10 December 2026 - built

- [x] Task 2: Setting `RecognitionSettings.ambiguous_margin` (0.04, range 0 to 0.3, 0 switches it off) (P1)  [US-API02-018]
  - Completed: 10 December 2026 - built

- [x] Task 3: `IdentifyService` looks one place further than top_k so the runner-up is always seen, and sets `IdentifyResult.ambiguous` (P1)  [US-API02-018]
  - Completed: 10 December 2026 - built

- [x] Task 4: Reply field `ambiguous_match` in the pipeline result, the presenter and the schema (P1)  [US-API02-018]
  - Completed: 10 December 2026 - built
