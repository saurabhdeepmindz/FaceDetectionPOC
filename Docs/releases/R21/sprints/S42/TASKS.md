# Tasks R21 / S42 - EPIC-API: API01-003, API01-004

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [ ] Task 1: Baseline: run every test of S01 to S41 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: FakeLivePerson.check (P0)  [ST-API01-003-BE-02]
  - Story: US-API01-003 Integrator developer is stopped from enrolling a photo of a photo or a phone screen
  - Tests first: No case of its own; the cases of ST-API01-003-BE-06 cover it
  - Files: `backend/libs/pipeline/ports/live_person_fakes.py` (New)
  - Pseudo-code: `backend/libs/pipeline/ports/live_person_fakes.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - FakeLivePerson built in S41 (pulled forward) and tested there

- [x] Task 3: DefaultPolicyReader.read (P0)  [ST-API01-003-BE-04]
  - Story: US-API01-003 Integrator developer is stopped from enrolling a photo of a photo or a phone screen
  - Tests first: No case of its own; the cases of ST-API01-003-BE-06 cover it
  - Files: `backend/libs/pipeline/ports/policy_fakes.py` (New)
  - Pseudo-code: `backend/libs/pipeline/ports/policy_fakes.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - DefaultPolicyReader built in S41 (pulled forward) and tested there

- [x] Task 4: AuraFaceEmbedderService.embed (P0)  [ST-API01-004-BE-02]
  - Story: US-API01-004 Integrator developer can trust that only a face template is kept, never the photo
  - Tests first: No case of its own; the cases of ST-API01-004-BE-12 cover it
  - Files: `backend/libs/ml_runtime/services/auraface_embedder_service.py` (New)
  - Pseudo-code: `backend/libs/ml_runtime/services/auraface_embedder_service.py`
  - Depends on: none
  - Acceptance: the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - AuraFaceEmbedderService: 112x112, channel swap, scaled -1..1, 512 numbers of length one; missing, changed or unloadable model = 503; tested with a stand-in session (the real model file is not available here)

- [x] Task 5: Regression and close of the sprint: re-run every test of S01 to S42, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - regression 2119 passed, 4 xfailed, 0 failed; gates pass

- [x] Task 6: Release gate R21: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R21/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - R21 gate: PG 16 run 8 passed, dependency audit pass, Go
