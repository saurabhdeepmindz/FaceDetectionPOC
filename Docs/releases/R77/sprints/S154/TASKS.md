# Tasks R77 / S154 - Railway, models, how to test and close

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. The Railway deployment, the model download and the close of the same release.

- [x] Task 1: Baseline: run every test of S01 to S153 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S153.
  - Completed: 2026-12-09 - baseline = S153 closing

- [x] Task 2: Railway service `recognition-api` (own address, Swagger) with the stand-in parts (P0)  [US-API08-001]
  - Tests first: live check: health, `/docs`, 401 without a key
  - Files: `backend/Dockerfile.railway-recognition`
  - Acceptance: the service answers on its public address; calls without a key are refused.
  - Completed: 2026-12-09 - deployed

- [x] Task 3: Model files downloaded and recorded (names, sources, SHA-256) for the wiring of R78 (P1)  [US-SEC01-024]
  - Tests first: none
  - Files: `source-code/models/README.md`, `.gitignore`
  - Acceptance: four files present locally, never committed, hashes written down.
  - Completed: 2026-12-09 - done

- [x] Task 4: How to test: `DEVICE-API-TEST.md` and RUN-LOCAL step 43 (P1)  [US-API05-001]
  - Tests first: none
  - Files: `Docs/runbook/DEVICE-API-TEST.md`, `RUN-LOCAL.md`
  - Acceptance: a tester can enrol, verify and identify with the stand-in faces.
  - Completed: 2026-12-09 - written

- [x] Task 5: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R77/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1311, Playwright 284
