# Tasks R96 / S192 - Job, proof pack and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Job and close.

- [x] Task 1: Baseline: run every test of S01 to S191 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S191.
  - Completed: 2026-12-10 - baseline = S191 closing

- [x] Task 2: Run the job beside the API (`purge_job` in the bulk composition, started in `main.py`) (P0)  [US-API07-006]
  - Tests first: the admin API start-up tests
  - Files: `bulk_uploads_composition.py`, `main.py`
  - Acceptance: the job runs every hour with the API.
  - Completed: 2026-12-10 - built

- [x] Task 3: Privacy proof pack: the limit line is changed and a proof row added (P1)  [US-API07-006]
  - Tests first: `test_privacy_proof.py`
  - Files: `scripts/privacy_proof.py`, `Docs/privacy/PRIVACY-PROOF-PACK.md`
  - Acceptance: the pack tells the truth about held photos.
  - Completed: 2026-12-10 - written

- [x] Task 4: Deploy the admin API to Railway; regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R96/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3884, Vitest 1344, Playwright 293, PostgreSQL 86
