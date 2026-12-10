# Tasks R104 / S207 - Low-light relief

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (10 December 2026)**. Cut by the owner's instruction to implement the P1 action items of the gap analysis.

- [x] Task 1: Tests first: dim and normal crops, relief limits, floors, a dark picture never raising a pass (P0)  [US-API03-017]
  - Completed: 10 December 2026 - built

- [x] Task 2: Build `LowLightEnhancerService` (gamma and local contrast on the face crop when its mean grey level is under 78) (P0)  [US-API03-017]
  - Completed: 10 December 2026 - built

- [x] Task 3: Pass the dim flag through the model port and the burst and single-photo services (P0)  [US-API03-017]
  - Completed: 10 December 2026 - built

- [x] Task 4: Burst decision: a dim face may lower the pass mark by 0.07 (burst) or 0.06 (single photo), never under 0.45 or 0.30 (P0)  [US-API03-017]
  - Completed: 10 December 2026 - built

- [x] Task 5: Add `LivenessSettings.low_light_*` with ranges (P0)  [US-API03-017]
  - Completed: 10 December 2026 - built
