# Sub-tasks US-API01-011: Security reviewer sees the service refuse to start with a tampered model or a risky dependency

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As a security reviewer, I want the service to stay not-ready when a model file differs from its recorded checksum, and the build to stop for a known critical or high dependency finding, so that enrolment never runs on altered or vulnerable parts.*

| Item | Value |
|---|---|
| Story | US-API01-011 Security reviewer sees the service refuse to start with a tampered model or a risky dependency (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned |
| Sub-tasks (cards) | 4 (BE-01, BE-02, BE-03, BE-04) |
| Test-pack card | ST-API01-011-BE-02 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-011-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-011-01 | AC-SEC-API-01-13 | Given the service starts or a build is made, when a model file differs from its recorded checksum, or a dependency has a known critical or high finding with a fix, then the service does not become ready, or the build stops. | TC-API01-011-S01 (security test, `backend/tests/security/test_enroll_startup_integrity.py`) | ST-API01-011-BE-03, ST-API01-011-BE-04, ST-API01-011-BE-02 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse ModelIntegrityService.verify_all (EPIC-SEC-01) | ST-API01-011-BE-03 |
| Reuse PipelineGates.dependency_audit (EPIC-SEC-01) | ST-API01-011-BE-04 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-011-BE-02 | all cases of the story as placeholders: TC-API01-011-S01 | tests of backend/tests/security/test_enroll_startup_integrity.py |
| 2 | ST-API01-011-BE-01 | cases of the test-pack card stay green | backend/apps/recognition_api/main.py |
| 3 | ST-API01-011-BE-03 | TC-API01-011-S01 | ModelIntegrityService.verify_all |
| 4 | ST-API01-011-BE-04 | TC-API01-011-S01 | PipelineGates.dependency_audit |

## 5. The sub-tasks

### ST-API01-011-BE-01 main.create_app

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/main.py` (Extend; same file, start-up check); the same file is also touched by ST-API01-001-BE-07, ST-API01-009-BE-01 |
| Classes and methods | main.create_app (call ModelIntegrityService.verify_all before ready) |
| What to do | Write the code named in Class and methods.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-011-BE-02 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-011-BE-02 TestStartupIntegrity.test_tampered_model_not_ready

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/security/test_enroll_startup_integrity.py` (New) |
| Classes and methods | TestStartupIntegrity.test_tampered_model_not_ready |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass. |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-011-S01; named tests: TestStartupIntegrity.test_tampered_model_not_ready |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-011-BE-03 Wire ModelIntegrityService.verify_all

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/main.py` (the wiring site, main.create_app start-up and the readiness probe); built in backend/libs/ml_runtime/ (EPIC-SEC-01, model fetch and integrity check; name suggested) (not changed here) |
| Classes and methods | ModelIntegrityService.verify_all (platform class; contract -) |
| What to do | Do not rebuild `ModelIntegrityService.verify_all`. Call it from main.create_app start-up and the readiness probe (built by backend/libs/ml_runtime/ (EPIC-SEC-01, model fetch and integrity check; name suggested)). The card is the wiring and the test that proves the control.<br>Controls to prove: Model files are checked against their recorded checksum at start-up; a mismatch keeps the service not ready |
| Depends on | Reuse ModelIntegrityService.verify_all (EPIC-SEC-01) |
| Test first | TC-API01-011-S01 (written first in ST-API01-011-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 reuse table (wiring row of ModelIntegrityService.verify_all) |
| OWASP | A08 · AC-SEC-API-01-13 · Model files are checked against their recorded checksum at start-up; a mismatch keeps the service not ready |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-01-13` passes, and `@owasp A08 AC-SEC-API-01-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-011-BE-04 Wire PipelineGates.dependency_audit

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in the build; stops on a critical or high finding that has a fix; built in build pipeline gate of make check (EPIC-SEC-01; name suggested) (not changed here) |
| Classes and methods | PipelineGates.dependency_audit (platform class; contract -) |
| What to do | Do not rebuild `PipelineGates.dependency_audit`. Call it from the build; stops on a critical or high finding that has a fix (built by build pipeline gate of make check (EPIC-SEC-01; name suggested)). The card is the wiring and the test that proves the control.<br>Controls to prove: The build stops on a critical or high dependency finding that has a fix |
| Depends on | Reuse PipelineGates.dependency_audit (EPIC-SEC-01) |
| Test first | TC-API01-011-S01 (written first in ST-API01-011-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 reuse table (wiring row of PipelineGates.dependency_audit) |
| OWASP | A06 · AC-SEC-API-01-13 · The build stops on a critical or high dependency finding that has a fix |
| Prevention checks | Branch table: every answer class of the guard: 401, 403, 413, 429, 503; one case each (TC-API01-011-S01). |
| Done when | the security test `S01` of `AC-SEC-API-01-13` passes, and `@owasp A06 AC-SEC-API-01-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-011-BE-01 | supporting | covered by ST-API01-011-BE-02 | backend/apps/recognition_api/main.py | 6.5 |
| ST-API01-011-BE-02 | supporting | covered by ST-API01-011-BE-02 | backend/tests/security/test_enroll_startup_integrity.py | 6.5 |
| ST-API01-011-BE-03 | AC-US-API01-011-01 | TC-API01-011-S01 | ModelIntegrityService.verify_all | 6.5 |
| ST-API01-011-BE-04 | AC-US-API01-011-01 | TC-API01-011-S01 | PipelineGates.dependency_audit | 6.5 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 gives the file; until then use the LLD method steps named on the card). `@status` moves pseudo -> elaborated -> built; `/dev` does not mark a class built before its security test passes.
- Test first: the test-pack card writes every case of the story as a placeholder; each other card starts by making its own cases real.
- Update the LLD with the code when a name, path or step changes; the register of decisions wins over the LLD.
- A method stays under 30 lines and a service under 250 lines; split as the card says.
- No secrets, photos, templates or vectors in logs, errors or replies (secure coding baseline). Reuse the platform classes; do not copy them.
- The routes have no identifier in the path; the credential question (forms) and the late call after a sign-out do not apply to this API-only story.
- Sizes are relative; hours are shared out at sprint planning.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | None for this story beyond the LLD open points. | - | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
