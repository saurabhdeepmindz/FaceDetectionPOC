# Sub-tasks US-API02-012: Integrator developer gets safe replies, secure transport and failures that never allow a check

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want replies, logs and errors free of secrets and any failure to end in a refusal or 503, so that nothing leaks and nothing is allowed by mistake.*

| Item | Value |
|---|---|
| Story | US-API02-012 Integrator developer gets safe replies, secure transport and failures that never allow a check (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-01, C-API02-02 |
| Sub-tasks (cards) | 3 (BE-01, BE-02, BE-03) |
| Test-pack card | ST-API02-012-BE-01 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-012-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-012-01 | AC-SEC-API-02-08 | Given any reply, error body, log line or trace of POST /v1/faces/verify or /v1/faces/identify, when it is read, then it holds no photo, no face template, no key secret, no token and no stack, query, path or library name; the log scan of the pipeline finds none. | TC-API02-012-S01 (security test, `backend/tests/security/test_recognition_safe_replies.py`) | ST-API02-012-BE-01 |
| AC-US-API02-012-02 | AC-SEC-API-02-09 | Given a request made over plain HTTP, when it reaches the entry point, then it is refused or redirected and no image is read; the database, cache and outside connections use secure transport. | TC-API02-012-S02 (security test, `backend/tests/security/test_recognition_safe_replies.py`) | ST-API02-012-BE-02, ST-API02-012-BE-01 |
| AC-US-API02-012-03 | AC-SEC-API-02-11 | Given an error inside a security check (key lookup, scope check, cache) or in the service, when the request is handled, then it is refused or answered 503 with the standard failure body and is never allowed; a multi-step write is undone completely. | TC-API02-012-S03 (security test, `backend/tests/security/test_recognition_safe_replies.py`) | ST-API02-012-BE-03, ST-API02-012-BE-01 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse ErrorBodyService and ErrorPresenter (EPIC-SEC-01) | ST-API02-012-BE-01 |
| Reuse AppSettings.require_secure_transport (EPIC-SEC-01) | ST-API02-012-BE-02 |
| Reuse api_key_dependency.require_api_key (EPIC-SEC-01) | ST-API02-012-BE-03 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-012-BE-01 | all cases of the story as placeholders: TC-API02-012-S01, TC-API02-012-S02, TC-API02-012-S03 |  and backend/tests/security/test_recognition_safe_replies.py |
| 2 | ST-API02-012-BE-02 | TC-API02-012-S02 | AppSettings.require_secure_transport |
| 3 | ST-API02-012-BE-03 | TC-API02-012-S03 | api_key_dependency.require_api_key |

## 5. The sub-tasks

### ST-API02-012-BE-01 Wire ErrorBodyService and ErrorPresenter (EPIC-SEC-01)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/main.py` (the wiring site, main.create_app handler); built in EPIC-SEC-01 (ErrorBodyService and ErrorPresenter; the LLD says backend/libs/common/errors/base_exception.py (EPIC-SEC-01)) (not changed here); also New (Suggested, the LLD names no test file for this story): `backend/tests/security/test_recognition_safe_replies.py` |
| Classes and methods | ErrorBodyService and ErrorPresenter (EPIC-SEC-01) per DR-10; the LLD says BaseApiException.to_failure_body (platform class; contract -) |
| What to do | Do not rebuild `ErrorBodyService and ErrorPresenter` (EPIC-SEC-01). Call it from main.create_app handler. The card is the wiring and the test that proves the control (the LLD named `BaseApiException.to_failure_body`).<br>**Per DR-10:** The one failure body is built by ErrorBodyService and ErrorPresenter (EPIC-SEC-01); BaseApiException only carries the code. Register the handler with those two classes. |
| Depends on | Reuse ErrorBodyService and ErrorPresenter (EPIC-SEC-01) |
| Test first | Writes all cases of the story first: TC-API02-012-S01, TC-API02-012-S02, TC-API02-012-S03 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 reuse table (wiring row of BaseApiException.to_failure_body) |
| OWASP | A05 · AC-SEC-API-02-08 · One standard failure body; no stack, query, path or library name |
| Prevention checks | Branch table: 400, 401, 403, 413, 429, 500 and 503 all use the one failure body; no stack or path; one case each (TC-API02-012-S01). |
| Done when | the security test `S01` of `AC-SEC-API-02-08` passes, and `@owasp A05 AC-SEC-API-02-08` is in the class block of the pseudo-code; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-10 value above is used, not the LLD value. |

### ST-API02-012-BE-02 Wire AppSettings.require_secure_transport

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Extend `backend/apps/recognition_api/main.py` (the wiring site, main.create_app); built in backend/config/ (EPIC-SEC-01, Settings) (not changed here) |
| Classes and methods | AppSettings.require_secure_transport (platform class; contract -) |
| What to do | Do not rebuild `AppSettings.require_secure_transport`. Call it from main.create_app (built by backend/config/ (EPIC-SEC-01, Settings)). The card is the wiring and the test that proves the control.<br>Controls to prove: Plain HTTP is refused or redirected before any image is read; database, cache and outside links use secure transport |
| Depends on | Reuse AppSettings.require_secure_transport (EPIC-SEC-01) |
| Test first | TC-API02-012-S02 (written first in ST-API02-012-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 reuse table (wiring row of AppSettings.require_secure_transport) |
| OWASP | A02 · AC-SEC-API-02-09 · Plain HTTP is refused or redirected before any image is read; database, cache and outside links use secure transport |
| Prevention checks | Branch table: plain HTTP refused or redirected before any image is read; one case each (TC-API02-012-S02). |
| Done when | the security test `S02` of `AC-SEC-API-02-09` passes, and `@owasp A02 AC-SEC-API-02-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API02-012-BE-03 Wire api_key_dependency.require_api_key

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in both routers (an error inside a security check refuses; it never allows); built in backend/apps/recognition_api/dependencies/ (EPIC-SEC-01) (not changed here) |
| Classes and methods | api_key_dependency.require_api_key (platform class; contract -) |
| What to do | Do not rebuild `api_key_dependency.require_api_key`. Call it from both routers (an error inside a security check refuses; it never allows) (built by backend/apps/recognition_api/dependencies/ (EPIC-SEC-01)). The card is the wiring and the test that proves the control.<br>Controls to prove: An error inside the key, scope or cache check refuses or answers 503; it never allows the check |
| Depends on | Reuse api_key_dependency.require_api_key (EPIC-SEC-01) |
| Test first | TC-API02-012-S03 (written first in ST-API02-012-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 reuse table (wiring row of api_key_dependency.require_api_key) |
| OWASP | A05 · AC-SEC-API-02-11 · An error inside the key, scope or cache check refuses or answers 503; it never allows the check |
| Prevention checks | Branch table: 401, 403 and 503: an error inside the check refuses, never allows; one case each (TC-API02-012-S03). |
| Done when | the security test `S03` of `AC-SEC-API-02-11` passes, and `@owasp A05 AC-SEC-API-02-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-012-BE-01 | AC-US-API02-012-01 | TC-API02-012-S01 | BaseApiException.to_failure_body | 6.5 |
| ST-API02-012-BE-02 | AC-US-API02-012-02 | TC-API02-012-S02 | AppSettings.require_secure_transport | 6.5 |
| ST-API02-012-BE-03 | AC-US-API02-012-03 | TC-API02-012-S03 | api_key_dependency.require_api_key | 6.5 |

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
| 1 | LLD open point 17: Security gaps from the baseline. G-1 (effort), G-2 and Q-018 (no penetration test), G-5 (plain vector); TLS version differs (FR-044.2 says 1.3, HLD says 1.2 or higher). | {blue}As suggested in the baseline section 8; decide the TLS minimum.{/blue} | |
| 2 | ST-API02-012-BE-01: LLD says BaseApiException.to_failure_body. The register (DR-10) is used on the card. | {blue}Fold DR-10 into LLD v0.2{/blue} | |
| 3 | The LLD reserves no test-file card for this story; the test-pack card is ST-API02-012-BE-01. | {blue}Add the test file `backend/tests/security/test_recognition_safe_replies.py`{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
