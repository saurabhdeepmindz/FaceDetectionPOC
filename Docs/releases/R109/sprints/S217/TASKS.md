# Tasks R109 / S217

Version 0.1 - cut 10 December 2026. Status: **Done (10 December 2026)**. Cut by the owner's instruction to build the P2 and P3 gaps while away, on the recommendations accepted by default.

- [x] Task 1: Tests first: ring ratio on synthetic flow (with the border, against a still background, no movement, capped), pattern strength on synthetic grids, noise and blur, rules 6 and 7 including the edges, the order of the old rules, the switch (P1)  [US-API03-020]
  - Completed: 10 December 2026 - built

- [x] Task 2: `BurstSignals` gets `ring_ratio` and `moire` (default 0, so nothing built before changes) (P1)  [US-API03-020]
  - Completed: 10 December 2026 - built

- [x] Task 3: `OpenCvBurstSignalsService` measures both (ring band 0.12 to 0.88 of the picture outside the face area; frequency band 0.12 to 0.5 cycles per pixel) (P1)  [US-API03-020]
  - Completed: 10 December 2026 - built

- [x] Task 4: `BurstDecisionPolicy` rules 6 and 7 (`PLANAR_MOTION_SPOOF_DETECTED`, `SCREEN_GLARE_SPOOF_SUSPECTED`); settings `rule6_*`, `rule7_moire_min` 30, `surround_rules_enabled` (P1)  [US-API03-020]
  - Completed: 10 December 2026 - built

- [x] Task 5: Default of the pattern limit set from real pictures: natural pictures of the owner gave 4.5 to 10 (15 when blurred), synthetic screen grids 29 to 510 (P1)  [US-API03-020]
  - Completed: 10 December 2026 - built
