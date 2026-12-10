# Tasks R96 / S191 - Purge of held photos: repository and service

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R96 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S190 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R95.
  - Completed: 2026-12-10 - baseline = R95 gate (backend 3878, Vitest 1344, Playwright 293, PostgreSQL 84)

- [x] Task 2: Repository: `stale_jobs(cutoff)` and `expire_job(...)` (refuse the waiting rows with a reason, delete the held photos, close the job) in the contract, the database repository and the memory fake (P0)  [US-API07-006]
  - Tests first: `TC-API07-006-P70`, `P71` on PostgreSQL
  - Files: `upload_job/contract.py`, `database.py`, `fakes.py`
  - Acceptance: an old unfinished job loses its photos; counts and state stay true.
  - Completed: 2026-12-10 - built

- [x] Task 3: `HeldPhotoPurgeService`: one pass and an hourly loop; each job closed in its own tenant session; audit note with counts only (P0)  [US-API07-006]
  - Tests first: `test_held_photo_purge_service.py` (`TC-API07-006-P01`..`P04`, `S01`, `S02`)
  - Files: `held_photo_purge_service.py`
  - Acceptance: fresh and finished jobs are untouched; a second pass finds nothing.
  - Completed: 2026-12-10 - built
