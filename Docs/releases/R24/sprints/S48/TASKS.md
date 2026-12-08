# Tasks R24 / S48 - EPIC-API: API01-015, API02-004

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done** (7 December 2026).

- [x] Task 1: Baseline: run every test of S01 to S47 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Result (7 Dec 2026): baseline 2342 passed, 3 xfailed = closing of S47 (copied unchanged).
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: EnrollLoadScript.run (P0)  [ST-API01-015-IN-02]
  - Result (7 Dec 2026): `EnrollLoadScript.run(n)` and `LoadReport` (mean, p50, p95, p99, stage means); `python -m tests.load.enroll_load_test 1000` result saved in `test-results/load/enroll_1000_run.txt` (1000 of 1000 succeeded; on stand-ins, so software only). `TC-API01-015-P04`, `E04`.
  - Story: US-API01-015 Test engineer measures the quality gate and the enrolment time on ABC pictures
  - Tests first: TC-API01-015-P04, TC-API01-015-E04 (written first in ST-API01-015-IN-01)
  - Files: `backend/tests/load/enroll_load_test.py` (New)
  - Pseudo-code: `backend/tests/load/enroll_load_test.py`
  - Depends on: none
  - Acceptance: the tests named in Class and methods are written first, run and fail for the right reason, then pass when the covered cards are built; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: add (P0)  [ST-API01-015-IN-03]
  - Result (7 Dec 2026): done in S47: set `enrollment_quality` (DS-09, 21 cases) added to `tests/data/datasets.json`; `seed_test_data.py` counts it.
  - Story: US-API01-015 Test engineer measures the quality gate and the enrolment time on ABC pictures
  - Tests first: No case of its own; the cases of ST-API01-015-IN-01 cover it
  - Files: `backend/tests/data/datasets.json` (Extend; exists; sets are accounts, tenants, states, masters, employees, check-log, evaluations, volumes)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: add (P0)  [ST-API01-015-IN-04]
  - Result (7 Dec 2026): no new tool added: the load script uses the standard test client already in the dev group (`httpx`), so no new dependency, no lock-file change and nothing new for the dependency audit. Decision row WV-39.
  - Story: US-API01-015 Test engineer measures the quality gate and the enrolment time on ABC pictures
  - Tests first: No case of its own; the cases of ST-API01-015-IN-01 cover it
  - Files: `backend/pyproject.toml` (Extend; exists; dev group has pytest, ruff, mypy, httpx)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: TemplateIndexRow (P0)  [ST-API02-004-BE-01]
  - Result (7 Dec 2026): `TemplateIndexRow` (frozen, read-only, from a result row of the search statement, `to_candidate()`); no table, no migration.
  - Story: US-API02-004 Integrator developer gets a fast search that stays inside the tenant and group
  - Tests first: TC-API02-004-J01, TC-API02-004-P01 (written first in ST-API02-004-BE-07)
  - Files: `backend/libs/recognition/models/template_index_model.py` (New)
  - Pseudo-code: `backend/libs/recognition/models/template_index_model.py`
  - Depends on: none
  - Acceptance: the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: Regression and close of the sprint: re-run every test of S01 to S48, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Result (7 Dec 2026): closing 2349 passed, 3 expected xfail, 0 failed; gates pass; `test-results/regression/2026-12-07_closing/`.
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 7: Release gate R24: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R24/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Result (7 Dec 2026): release gate: see `R24/RELEASE.md`; PostgreSQL 16 up/down/up and 15 tests pass; dependency audit pass.
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
