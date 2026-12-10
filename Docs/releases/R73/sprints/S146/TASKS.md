# Tasks R73 / S146 - Evaluation command and the start and stop scripts

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. The command, the scripts and the deployment of the same release.

- [x] Task 1: Baseline: run every test of S01 to S145 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S145.
  - Completed: 2026-12-09 - baseline = S145 closing

- [x] Task 2: Scoring: FAR, FRR, APCER, BPCER, the two curves and the result digest (P0)  [US-TEN10-006]
  - Tests first: `test_evaluation_scoring_service.py` (`TC-TEN10-006-P01`, `P02`)
  - Files: `evaluation_scoring_service.py`
  - Acceptance: numbers only; unknown kinds, scores outside 0 to 1 and sets with no pair are refused.
  - Completed: 2026-12-09 - built

- [x] Task 3: Write one run (run, results, points) in one transaction (P0)  [US-TEN10-006]
  - Tests first: `test_accuracy_on_postgres.py` (`TC-TEN10-006-E01`)
  - Files: `evaluation_write/*`
  - Acceptance: a failure part way leaves no partial run.
  - Completed: 2026-12-09 - built; PostgreSQL proof

- [x] Task 4: Run service with the audit at start and end (P0)  [US-TEN10-006]
  - Tests first: `test_evaluation_run_service.py` (`TC-TEN10-006-S01`, `S03`)
  - Files: `evaluation_run_service.py`
  - Acceptance: who, when, data set and model version are audited.
  - Completed: 2026-12-09 - built

- [x] Task 5: The command `scripts/evaluate.py` and the guide (P0)  [US-TEN10-006]
  - Tests first: `scripts/test_evaluate.py`
  - Files: `scripts/evaluate.py`, `Docs/runbook/EVALUATION-COMMAND.md`
  - Acceptance: only two columns are read; the owner role writes; no console or API route writes.
  - Completed: 2026-12-09 - built

- [x] Task 6: Start and stop scripts, START-STOP.md, deployment on this machine (P0)  [none]
  - Tests first: run on this machine
  - Files: `source-code/start-stop-scripts/*`, `Docs/runbook/START-STOP.md`
  - Acceptance: init, start, stop, status, first-admin in .sh and .ps1.
  - Completed: 2026-12-09 - built; stack started with them

- [x] Task 7: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R73/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1286, Playwright 279
