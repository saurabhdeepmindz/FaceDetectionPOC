# Tasks R18 / S36 - EPIC-API: API03-002, API03-006, API03-007, API03-008

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done (7 Dec 2026)**; `/dev` takes the first open task.

- [ ] Task 1: Baseline: run every test of S01 to S35 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: Wire the rate limit on the challenge route (P0)  [ST-API03-006-BE-08]
  - Story: US-API03-006 Integrator developer asks for a single-use challenge before a capture
  - Tests first: `TC-API03-006-S02` (AC-US-API03-006-03). Written in the files named by the test-pack card `ST-API03-006-BE-04` (see section 2)
  - Files: No new file (reuse). Built by: backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01). Wired in: rate_limit_dependency.require_rate_limit on challenge_router.issue (a flood is counted and refused 429). Action: reuse and wire
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A04 · AC-SEC-API-03-19 · Challenge requests count against the same per-minute limit; a flood is refused 429 and stored challenges expire
  - Depends on: ST-API03-006-BE-02
  - Acceptance: the cases TC-API03-006-S02 pass; the security test S02 of AC-SEC-API-03-19 passes, and `@owasp A04 AC-SEC-API-03-19` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD d Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - RateLimitGuard (app.state.rate_limiter, 503 when missing, 429 from the limiter) wired on the challenge route

- [x] Task 3: WeakerTierPolicy and the fail-closed path (P0)  [ST-API03-007-BE-01]
  - Story: US-API03-007 Integrator developer is never let through when the cache is down
  - Tests first: `TC-API03-007-J01`, `TC-API03-007-P01`, `TC-API03-007-S01` (AC-US-API03-007-01, AC-US-API03-007-02). Written in the files named by the test-pack card `ST-API03-007-BE-02` (see section 2)
  - Files: `backend/libs/liveness/policies/weaker_tier_policy.py` (New)
  - Pseudo-code: `backend/libs/liveness/policies/weaker_tier_policy.py`
  - Security: A04 · AC-SEC-API-03-15 · When the cache is down a burst whose challenge cannot be checked is refused and never allowed (the rate limit falls back to the in-process counter, DR-15); the single-photo tier is offered only if the tenant policy 
  - Depends on: ST-API03-001-BE-02
  - Acceptance: the cases TC-API03-007-J01, TC-API03-007-P01, TC-API03-007-S01 pass; the security test S01 of AC-SEC-API-03-15 passes, and `@owasp A04 AC-SEC-API-03-15` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines a Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - WeakerTierPolicy: unchecked challenge never allowed; single photo only with the tenant's permission

- [x] Task 4: Stage adapter LivePersonStageService (P0)  [ST-API03-002-BE-07]
  - Story: US-API03-002 Integrator developer sends a burst of photos and gets the burst check by default
  - Tests first: `TC-API03-002-J02`, `TC-API03-002-P02`, `TC-API03-002-J04`, `TC-API03-002-P04` (AC-US-API03-002-02, AC-US-API03-002-04). Written in the files named by the test-pack card `ST-API03-002-BE-10` (see section 2)
  - Files: `backend/libs/pipeline/services/live_person_stage_service.py` (New)
  - Pseudo-code: `backend/libs/pipeline/services/live_person_stage_service.py`
  - Depends on: ST-API03-002-BE-06; ST-API03-006-BE-04; ST-API03-007-BE-01
  - Acceptance: the cases TC-API03-002-J02, TC-API03-002-P02, TC-API03-002-J04, TC-API03-002-P04 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - LivePersonStageService satisfies LivePersonPort; store failure refuses (503); infrared tier measured; spoof carries code and fixed text

- [x] Task 5: Wire CallRecordService for every live-person call (P0)  [ST-API03-008-BE-03]
  - Story: US-API03-008 Tenant Admin sees every live-person call and repeated spoof attempts in the log
  - Tests first: `TC-API03-008-J01`, `TC-API03-008-P01`, `TC-API03-008-S01` (AC-US-API03-008-01, AC-US-API03-008-02). Written in the files named by the test-pack card `ST-API03-008-BE-02` (see section 2)
  - Files: No new file (reuse). Built by: backend/libs/pipeline/services/call_record_service.py (EPIC-API-01; writes through CheckLogService of EPIC-TEN-07). Wired in: LivenessOnlyPipelineService.run and the challenge route (outcome, tier, score, reason, no image). Action: reuse and wire
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Security: A09 · AC-SEC-API-03-10 · One unchangeable log row per live-person or challenge call with outcome, tier, score band and reason code; no image
  - Depends on: none
  - Acceptance: the cases TC-API03-008-J01, TC-API03-008-P01, TC-API03-008-S01 pass; the security test S01 of AC-SEC-API-03-10 passes, and `@owasp A09 AC-SEC-API-03-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines a Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.
  - Completed: 2026-12-07 - challenge route and LivenessOnlyPipelineService.run_recorded write one log row each (no image); no log installed = 503

- [x] Task 6: Regression and close of the sprint: re-run every test of S01 to S36, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 - regression 1989 passed, 4 xfailed, 0 failed; gates pass

- [x] Task 7: Release gate R18: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R18/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.
  - Completed: 2026-12-07 - R18 gate: PG 16 run 8 passed, dependency audit pass, Go
