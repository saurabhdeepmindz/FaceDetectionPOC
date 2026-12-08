# Sub-tasks US-API02-011: Integrator developer is limited by a per-minute rate and a monthly allowance

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want a key over its limit to get 429 and a used-up allowance to get ALLOWANCE_EXCEEDED, so that one caller cannot slow the service for others.*

| Item | Value |
|---|---|
| Story | US-API02-011 Integrator developer is limited by a per-minute rate and a monthly allowance (BE) |
| Epic | EPIC-API-02 Recognition API |
| Built from | LLD-EPIC-API-02-recognition-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API02-01, C-API02-02 |
| Sub-tasks (cards) | 1 (BE-01) |
| Test-pack card | ST-API02-011-BE-01 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API02-011-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API02-011-01 | AC-SEC-API-02-07 | Given a key that has used its requests per minute (default 600), when another call arrives in the same minute, then the server answers 429 with Retry-After and the rate-limit headers, does no image work, and the count restarts with the next minute; a monthly allowance that is used up refuses with ALLOWANCE_EXCEEDED. | TC-API02-011-S01 (security test, `backend/tests/security/test_recognition_rate_limit.py`) | ST-API02-011-BE-01 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

No card of another story is needed first.

Platform classes this story reuses and does not rebuild:

| Platform class | Used by |
|---|---|
| Reuse RateLimitService.check_rate (EPIC-SEC-01) | ST-API02-011-BE-01 |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API02-011-BE-01 | all cases of the story as placeholders: TC-API02-011-S01 |  and backend/tests/security/test_recognition_rate_limit.py |

## 5. The sub-tasks

### ST-API02-011-BE-01 Wire RateLimitService.check_rate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | Wiring in rate_limit_dependency.require_rate_limit on both routers; built in backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01) (not changed here); also New (Suggested, the LLD names no test file for this story): `backend/tests/security/test_recognition_rate_limit.py` |
| Classes and methods | RateLimitService.check_rate (platform class; contract -) |
| What to do | Do not rebuild `RateLimitService.check_rate`. Call it from rate_limit_dependency.require_rate_limit on both routers (built by backend/libs/cache/services/rate_limit_service.py (EPIC-SEC-01)). The card is the wiring and the test that proves the control.<br>Controls to prove: 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED; no image work is done<br>**Per DR-15:** When Redis is down the device API falls back to an in-process counter (sign-in is different: it fails closed). Test it. |
| Depends on | Reuse RateLimitService.check_rate (EPIC-SEC-01) |
| Test first | Writes all cases of the story first: TC-API02-011-S01 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 reuse table (wiring row of RateLimitService.check_rate) |
| OWASP | A04 · AC-SEC-API-02-07 · 600 requests a minute per key by default (429 with Retry-After); used-up allowance gives ALLOWANCE_EXCEEDED; no image work is done |
| Prevention checks | Branch table: 429 with Retry-After; ALLOWANCE_EXCEEDED; cache down: in-process counter (DR-15); one case each (TC-API02-011-S01). Date rule: monthly allowance rolls over at the month change: use the shared day helper; test with the clock at 23:00 local time on the last day of the month. |
| Done when | the security test `S01` of `AC-SEC-API-02-07` passes, and `@owasp A04 AC-SEC-API-02-07` is in the class block of the pseudo-code; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-15 value above is used, not the LLD value. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API02-011-BE-01 | AC-US-API02-011-01 | TC-API02-011-S01 | RateLimitService.check_rate | 6.5 |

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
| 1 | The LLD reserves no test-file card for this story; the test-pack card is ST-API02-011-BE-01. | {blue}Add the test file `backend/tests/security/test_recognition_rate_limit.py`{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
