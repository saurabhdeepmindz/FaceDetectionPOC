# Tasks R81 / S161 - Real models on Railway

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's request to let the customer test the real service.

- [x] Task 1: Baseline: run every test of S01 to S160 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R80.
  - Completed: 2026-12-10 - baseline = R80 gate (backend 3734, Vitest 1322, Playwright 288, PostgreSQL 80)

- [x] Task 2: Image build fetches the four model files, checks each SHA-256 and writes the manifest; the device API on Railway runs the real models (P0)  [US-SEC01-024]
  - Tests first: `test_enroll_startup_integrity.py`; Railway deployment of the recognition API
  - Files: `Dockerfile.railway-recognition`, `models/fetch_models.py`, Railway variable `PIPELINE_STAND_INS=false`
  - Acceptance: a changed file stops the build; the service starts and answers.
  - Completed: 2026-12-10 - built and deployed

- [x] Task 3: Real-photo check on the PC with four photos of the owner (enrol, verify, identify, refusals) (P0)  [US-API02-001]
  - Tests first: by hand through the device API
  - Files: none
  - Acceptance: good photos match; a small or blurred face is refused with its code.
  - Completed: 2026-12-10 - done: 0.96 and 0.97 on own photos, 0.78 between two photos, ROAMING_TOO_FAR and TOO_BLURRY refused
