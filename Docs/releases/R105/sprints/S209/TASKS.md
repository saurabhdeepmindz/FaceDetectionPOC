# Tasks R105 / S209 - Duplicate-face guard at enrolment

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (10 December 2026)**. Cut by the owner's instruction to implement the P1 action items of the gap analysis.

- [x] Task 1: Tests first: service, wiring, tenant isolation, the same employee excluded, no name in the reply (P0)  [US-API01-016]
  - Completed: 10 December 2026 - built

- [x] Task 2: Build `nearest_other` on the vector search (contract, database SQL, uses the HNSW index) and `DuplicateFaceService` (P0)  [US-API01-016]
  - Completed: 10 December 2026 - built

- [x] Task 3: Call the guard in `EnrollmentPipelineService` after the quality and live checks; reply `DUPLICATE_FACE_DETECTED` (422) (P0)  [US-API01-016]
  - Completed: 10 December 2026 - built

- [x] Task 4: Add `RecognitionSettings.duplicate_check_enabled` (on) and `duplicate_threshold` (0.52); regenerate `REASON-CODES.md` (P0)  [US-API01-016]
  - Completed: 10 December 2026 - built

- [x] Task 5: PostgreSQL test of the new query on a real database (4 cases) (P0)  [US-API01-016]
  - Completed: 10 December 2026 - built
