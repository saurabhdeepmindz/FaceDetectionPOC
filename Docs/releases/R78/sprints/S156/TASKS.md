# Tasks R78 / S156 - Wiring, proof and close

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. The wiring, the by-hand proof and the close of the same release.

- [x] Task 1: Baseline: run every test of S01 to S155 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S155.
  - Completed: 2026-12-09 - baseline = S155 closing

- [x] Task 2: Real model parts wired behind `PIPELINE_STAND_INS=false`; model folder setting; OpenCV added to the locked dependencies (P0)  [US-API01-001, US-API02-001]
  - Tests first: `test_real_wiring.py` (`TC-API01-011-P01`, `P02`)
  - Files: `pipeline_wiring.py`, `config/models.py`, `pyproject.toml`, `uv.lock`
  - Acceptance: with the switch off the device API installs the real parts; a missing model file is 503 on the call.
  - Completed: 2026-12-09 - built

- [x] Task 3: Model folder mounted into the device API on the PC, manifest of SHA-256, fetch script (P0)  [US-SEC01-024]
  - Tests first: `test_deploy_files.py`
  - Files: `docker-compose.deploy.yml`, `models/models.manifest.json`, `models/fetch-models.sh`
  - Acceptance: the service starts only with the listed, unchanged files.
  - Completed: 2026-12-09 - built

- [x] Task 4: By-hand check of the real models and a run through the API with real photos (P0)  [US-API02-001]
  - Tests first: `scripts/smoke_real_models.py`; API run (enrol, verify match 0.966, small face refused, blank refused)
  - Files: `scripts/smoke_real_models.py`
  - Acceptance: same face about 0.92 to 0.97 alike, a different face about 0.08; gate and liveness figures shown.
  - Completed: 2026-12-09 - done

- [x] Task 5: RUN-LOCAL step 43 and DEVICE-API-TEST.md for the real models (P1)  [US-API05-001]
  - Tests first: none
  - Files: `Docs/runbook/*`
  - Acceptance: a tester can run both modes.
  - Completed: 2026-12-09 - written

- [x] Task 6: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R78/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1311, Playwright 284
