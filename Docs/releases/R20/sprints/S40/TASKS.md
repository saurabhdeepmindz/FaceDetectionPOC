# Tasks R20 / S40 - EPIC-API: API04-003, API04-005

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [ ] Task 1: Baseline: run every test of S01 to S39 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: PresenceGateSettings (P0)  [ST-API04-003-BE-04]
  - Story: US-API04-003 Gate limits per group, with standard values when none are set
  - Tests first: `TC-API04-003-J02`, `TC-API04-003-P02` (SC-API04-003-02). A settings test: each value has its default and is read from configuration. Supporting test.
  - Files: `backend/config/presence_gate.py` (New - folder holds .gitkeep only)
  - Pseudo-code: `backend/config/presence_gate.py`
  - Depends on: none
  - Acceptance: the cases TC-API04-003-J02, TC-API04-003-P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - PresenceGateSettings (FDAPI_PRESENCE_, ranges so no rule can be switched off)

- [x] Task 3: PresenceLimitsPolicy: standard and resolve (P0)  [ST-API04-003-BE-02]
  - Story: US-API04-003 Gate limits per group, with standard values when none are set
  - Tests first: `TC-API04-003-J01`, `TC-API04-003-P01`, `TC-API04-003-J02`, `TC-API04-003-P02` (SC-API04-003-01, SC-API04-003-02). Written in the files named by the test-pack card `ST-API04-003-BE-05` (see section 2)
  - Files: `backend/libs/presence_gate/policies/presence_limits_policy.py` (New)
  - Pseudo-code: `backend/libs/presence_gate/policies/presence_limits_policy.py`
  - Depends on: ST-API04-001-BE-01; ST-API04-003-BE-04
  - Acceptance: the cases TC-API04-003-J01, TC-API04-003-P01, TC-API04-003-J02, TC-API04-003-P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - PresenceLimitsPolicy: standard and resolve; unknown names and non-positive or non-finite values ignored; enrol minimum height 20

- [x] Task 4: GateLimitsAdapterService (P0)  [ST-API04-003-BE-05]
  - Story: US-API04-003 Gate limits per group, with standard values when none are set
  - Tests first: Write first, from the criteria, as failing placeholders: `TC-API04-003-C03`, `TC-API04-003-J01`, `TC-API04-003-J02`, `TC-API04-003-P01`, `TC-API04-003-P02`, `TC-API04-003-S01`. Files: J cases in `backend/libs/presence_gate/policies/test_presence_limits_policy.
  - Files: `backend/libs/pipeline/services/gate_limits_adapter_service.py` (New - file in the pipeline lib)
  - Pseudo-code: `backend/libs/pipeline/services/gate_limits_adapter_service.py`
  - Security: A01 · AC-SEC-API-04-02 · The tenant comes from the key only; a foreign tenant or group name is ignored
  - Depends on: ST-API04-003-BE-01; ST-API04-003-BE-02
  - Acceptance: every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-04-02 passes, and `@owasp A01 AC-SEC-API-04-02` is in the class block of the pseudo-code; pseudo-code copied from the  Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - GateLimitsAdapterService: tenant from the key only, fraction to percent once

- [x] Task 5: Inspect-frame request schema (P0)  [ST-API04-005-BE-03]
  - Story: US-API04-005 Inspect-frame guidance call
  - Tests first: `TC-API04-005-J01`, `TC-API04-005-P01`, `TC-API04-005-J02`, `TC-API04-005-P02`, `TC-API04-005-S02` (SC-API04-005-01, SC-API04-005-02, SC-API04-005-08). Written in the files named by the test-pack card `ST-API04-005-BE-01` (see section 2)
  - Files: `backend/apps/recognition_api/schemas/presence_gate/inspect_frame_request_schema.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/presence_gate/inspect_frame_request_schema.py`
  - Security: A03 · AC-SEC-API-04-05 · Image checked by content and size, `mode` checked against the list; refused with INVALID_IMAGE or 413
  - Depends on: none
  - Acceptance: the cases TC-API04-005-J01, TC-API04-005-P01, TC-API04-005-J02, TC-API04-005-P02, TC-API04-005-S02 pass; the security test S02 of AC-SEC-API-04-05 passes, and `@owasp A03 AC-SEC-API-04-05` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elabora Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - InspectFrameRequest: base64 only, mode verify or enroll, unknown fields (tenant, group) refused

- [x] Task 6: Inspect-frame reply schema (P0)  [ST-API04-005-BE-04]
  - Story: US-API04-005 Inspect-frame guidance call
  - Tests first: `TC-API04-005-J01`, `TC-API04-005-P01` (SC-API04-005-01). Written in the files named by the test-pack card `ST-API04-005-BE-01` (see section 2)
  - Files: `backend/apps/recognition_api/schemas/presence_gate/inspect_frame_response_schema.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/schemas/presence_gate/inspect_frame_response_schema.py`
  - Depends on: ST-API04-001-BE-03
  - Acceptance: the cases TC-API04-005-J01, TC-API04-005-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - InspectFrameResponse schema

- [x] Task 7: Inspect-frame presenter (P0)  [ST-API04-005-BE-05]
  - Story: US-API04-005 Inspect-frame guidance call
  - Tests first: `TC-API04-005-J01`, `TC-API04-005-P01`, `TC-API04-005-J03`, `TC-API04-005-P03`, `TC-API04-005-S04` (SC-API04-005-01, SC-API04-005-03, SC-API04-005-10). Written in the files named by the test-pack card `ST-API04-005-BE-01` (see section 2)
  - Files: `backend/apps/recognition_api/presenters/inspect_frame_presenter.py` (New)
  - Pseudo-code: `backend/apps/recognition_api/presenters/inspect_frame_presenter.py`
  - Security: A02 · AC-SEC-API-04-07 · Reply and presenter carry only codes, figures and the request id; no image, template or key; A09 · AC-SEC-API-04-07 · Logs and metrics keep no image, template or key; inspect-frame is not logged
  - Depends on: ST-API04-005-BE-04
  - Acceptance: the cases TC-API04-005-J01, TC-API04-005-P01, TC-API04-005-J03, TC-API04-005-P03, TC-API04-005-S04 pass; the security test S04 of AC-SEC-API-04-07 passes, and `@owasp A02 AC-SEC-API-04-07`; `@owasp A09 AC-SEC-API-04-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@ Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - InspectFramePresenter: only ready, code, hint, figures

- [x] Task 8: InspectFrameService: guide the person (P0)  [ST-API04-005-BE-06]
  - Story: US-API04-005 Inspect-frame guidance call
  - Tests first: `TC-API04-005-J01`, `TC-API04-005-P01`, `TC-API04-005-J02`, `TC-API04-005-P02`, `TC-API04-005-J03`, `TC-API04-005-P03`, `TC-API04-005-J04`, `TC-API04-005-P04`, `TC-API04-005-J05`, `TC-API04-005-P05`, `TC-API04-005-J06`, `TC-API04-005-P06` (SC-API04-005-01, SC-
  - Files: `backend/libs/presence_gate/services/inspect_frame_service.py` (New)
  - Pseudo-code: `backend/libs/presence_gate/services/inspect_frame_service.py`
  - Depends on: ST-API04-001-BE-13; ST-API04-001-BE-14; ST-API04-002-BE-02; ST-API04-003-BE-02; ST-API04-003-BE-05
  - Acceptance: the cases TC-API04-005-J01, TC-API04-005-P01, TC-API04-005-J02, TC-API04-005-P02, TC-API04-005-J03, TC-API04-005-P03, TC-API04-005-J04, TC-API04-005-P04, TC-API04-005-J05, TC-API04-005-P05, TC-API04-005-J06, TC-API04-005-P06 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elabora Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - InspectFrameService: ready or hint with figures, no log, no state; model failure 503

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S40, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - regression 2088 passed, 4 xfailed, 0 failed; gates pass

- [x] Task 10: Release gate R20: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R20/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - R20 gate: PG 16 run 8 passed, dependency audit pass, Go
