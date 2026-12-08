# Sub-tasks US-TEN07-003 Detail of one check: scores and time by step

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-003 Detail of one check: scores and time by step (back end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.2); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 5 (`ST-TEN07-003-BE-01` to `ST-TEN07-003-BE-05`) |
| Acceptance criteria | 4 (2 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-003-BE-05` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = pytest unit test; P = pytest API test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-003-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-003-AC01 | AC-TEN-14-02 | Given a row, when the detail is requested, then it holds outcome, key, employee, group, number of photos (counted as one check), match score with the strictness used, live-person score with the pass mark, and the time of each step (decode, detect, live-person check, embed, search, record). | TC-TEN07-003-J01, TC-TEN07-003-P01 | `ST-TEN07-003-BE-01`, `ST-TEN07-003-BE-03`, `ST-TEN07-003-BE-04`, `ST-TEN07-003-BE-05` |
| TEN07-003-AC02 | AC-TEN-14-03 | Given the detail reply, when it is read, then no photo and no face data is in it. | TC-TEN07-003-J02, TC-TEN07-003-P02 | `ST-TEN07-003-BE-03`, `ST-TEN07-003-BE-04` |
| TEN07-003-AC03 | AC-SEC-TEN-14-01 | Given a signed-in user of tenant A, when they change the check identifier in the detail call to one of tenant B, then nothing of tenant B is returned, the standard error is returned and the attempt is recorded. | TC-TEN07-003-S01 | `ST-TEN07-003-BE-01` |
| TEN07-003-AC04 | AC-SEC-TEN-14-12 | Given the detail reply, when it is read, then it holds no photo, no face template, no password, no key secret and no token; the key shows its prefix only. | TC-TEN07-003-S02 | `ST-TEN07-003-BE-04` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN07-001-BE-07` (check_log_service.py) | `ST-TEN07-003-BE-01` | `CheckLogService.write(tenant_id, facts)` (the read methods are rows of slice B) |
| `ST-TEN07-002-BE-07` (check_log_service.py) | `ST-TEN07-003-BE-01` | `CheckLogService.read(tenant_id, flt, group_names)` |
| `ST-TEN07-002-BE-12` (log_row_presenter.py) | `ST-TEN07-003-BE-04` | `LogRowPresenter.present_page(page)` |
| `ST-TEN07-002-BE-13` (logs_router.py) | `ST-TEN07-003-BE-05` | `logs_router.list_logs` (guard, `LogQuerySchema`, one service call) |

**Platform and other-epic pieces (reuse, never rebuilt here)**

None named in this story's cards.

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-003-BE-05` | all: J01, J02, P01, P02, S01, S02 (red) | `logs_router.get_log_detail` |
| 2 | `ST-TEN07-003-BE-01` | J01, P01, S01 | `CheckLogService.read_one(tenant_id, check_id, group_names)` |
| 3 | `ST-TEN07-003-BE-02` | supporting test only | `CheckNotFoundException` (code NOT_FOUND, same body for unknown and foreign ids) |
| 4 | `ST-TEN07-003-BE-03` | J01, J02, P01, P02 | `LogDetailSchema`, `LogStepsSchema` |
| 5 | `ST-TEN07-003-BE-04` | J01, J02, P01, P02, S02 | `LogRowPresenter.present_detail(view)` |

## 5. The sub-tasks

### ST-TEN07-003-BE-01 CheckLogService.read_one(tenant_id, check_id, group_names)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/audit/services/check_log_service.py` - New (same file) |
| Classes and methods | `CheckLogService.read_one(tenant_id, check_id, group_names)` |
| What to do | 1. Validate `check_id` as text of at most 64 characters.<br>2. Call `CheckLogRepository.get_one(tenant_id, check_id, not_before=oldest_available)`.<br>3. No row (unknown, other tenant or expired) raises `CheckNotFoundException` with one and the same body.<br>4. Build `CheckLogDetailView` from the stored values (strictness and pass mark as stored, not today's policy). |
| Depends on | `ST-TEN07-001-BE-07`; `ST-TEN07-002-BE-07` |
| Test first | Write first: J01 in `backend/tests/unit/audit/test_check_log_detail.py`; P01 in `backend/tests/api/audit/test_check_log_detail_api.py`; S01 in `backend/tests/security/test_audit_log_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-003-BE-01` (steps written for this card from the LLD text below the tables) |
| OWASP | A01 · AC-SEC-TEN-14-01 · Detail by id: unknown and foreign ids give the same NOT_FOUND |
| Done when | the tests J01, P01, S01 of story 003 pass; the security test S01 of AC-SEC-TEN-14-01 passes, and `@owasp A01 AC-SEC-TEN-14-01` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Identifiers in the path: `check_id` is text of at most 64 characters (letters, digits, dash, underscore); a bad one is refused with VALIDATION_ERROR before the query. Others: not applicable |

### ST-TEN07-003-BE-02 CheckNotFoundException

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/audit/errors/check_not_found_exception.py` - New |
| Classes and methods | `CheckNotFoundException` (code NOT_FOUND, same body for unknown and foreign ids) |
| What to do | 1. Create the exception with the code named in the class row; it carries the code and a plain message, no query, path or stack.<br>2. The platform exception handler turns it into the standard failure body. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-003 and the card it supports. Closing card of the story: `ST-TEN07-003-BE-05` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-003-BE-02` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-003-BE-03 LogDetailSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/admin_api/schemas/monitoring/log_detail_schema.py` - New |
| Classes and methods | `LogDetailSchema`, `LogStepsSchema` |
| What to do | 1. Write the schema classes named in the class row with types, lengths and allowed characters from the story's field tables.<br>2. Refuse unknown names; the error names the field. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01, J02 in `backend/tests/unit/audit/test_check_log_detail.py`; P01, P02 in `backend/tests/api/audit/test_check_log_detail_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-003-BE-03` |
| Done when | the tests J01, J02, P01, P02 of story 003 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-003-BE-04 LogRowPresenter.present_detail(view)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/presenters/log_row_presenter.py` - New (same file) |
| Classes and methods | `LogRowPresenter.present_detail(view)` |
| What to do | 1. Shape the reply from the service view with the allowed fields only.<br>2. Drop anything not on the list; no secret, no image, no stack text. |
| Depends on | `ST-TEN07-002-BE-12`; `ST-TEN07-003-BE-03` |
| Test first | Write first: J01, J02 in `backend/tests/unit/audit/test_check_log_detail.py`; P01, P02 in `backend/tests/api/audit/test_check_log_detail_api.py`; S02 in `backend/tests/security/test_audit_log_security.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-003-BE-04` |
| OWASP | A02 · AC-SEC-TEN-14-12 · it holds no photo, no face template, no password, no key secret and no token; the key shows its prefix only (built here for this story; the LLD 7a row sits on another card) |
| Done when | the tests J01, J02, P01, P02, S02 of story 003 pass; the security test S02 of AC-SEC-TEN-14-12 passes, and `@owasp A02 AC-SEC-TEN-14-12` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-003-BE-05 logs_router.get_log_detail

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/monitoring/logs_router.py` - Extend (same file) |
| Classes and methods | `logs_router.get_log_detail` |
| What to do | 1. Add the route function named in the class row: guard, request schema, one service call, presenter.<br>2. No query and no business rule in the router (rule B4). |
| Depends on | `ST-TEN07-002-BE-13`; `ST-TEN07-003-BE-03`; `ST-TEN07-003-BE-04`; `ST-TEN07-003-BE-01` |
| Test first | Closing card: write all test cases of this story first, red: J01, J02, P01, P02, S01, S02. J in `backend/tests/unit/audit/test_check_log_detail.py`. P in `backend/tests/api/audit/test_check_log_detail_api.py`. S in `backend/tests/security/test_audit_log_security.py`. C in `backend/tests/contract/audit/test_check_log_detail_contract.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 (Slice B: read and filter, and detail), file table row of `ST-TEN07-003-BE-05` |
| Done when | the tests J01, P01 of story 003 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: 400, 401, 403, 404 (same body for unknown and foreign ids), 405, 429, 500 each have one test (S01, P01, P02 of section 2). Identifiers in the path: `check_id` format as in `ST-TEN07-003-BE-01`, checked by the shared identifier check of EPIC-SEC-01; the route is added to the hostile-input sweep and the company-scope manifest |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-003-BE-01` | TEN07-003-AC01, TEN07-003-AC03 | J01, P01, S01 | `check_log_service.py` | 6.2 |
| `ST-TEN07-003-BE-02` | (supporting) | - | `check_not_found_exception.py` | 6.2 |
| `ST-TEN07-003-BE-03` | TEN07-003-AC01, TEN07-003-AC02 | J01, J02, P01, P02 | `log_detail_schema.py` | 6.2 |
| `ST-TEN07-003-BE-04` | TEN07-003-AC01, TEN07-003-AC02, TEN07-003-AC04 | J01, J02, P01, P02, S02 | `log_row_presenter.py` | 6.2 |
| `ST-TEN07-003-BE-05` | TEN07-003-AC01 | J01, P01 | `logs_router.py` | 6.2 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 is not written yet: until it is, build the method from the steps named in the card).
- Test first: write the story's tests (closing card) and the card's own tests before the code, and see them fail.
- Update the LLD with the code in the same change; the LLD and the code never drift.
- Status values of a class block: pseudo -> elaborated -> built. A control class is not marked built before its security test passes and its `@owasp` tag is in the block.
- No secret, photo, template, password or token in a log line, a reply or a test fixture.
- Reuse platform classes by name (EPIC-SEC-01); do not write a second copy. Where the decision register and the LLD differ, the register applies and the card says so.
- Classes stay within 250 lines and methods within 30 lines; routers hold no query and no business rule.

## 8. Open points

| No. | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | TBD-Future: detail path (Appendix B point 1) | {blue}Router path constant `LOG_DETAIL_PATH` `/admin/v1/logs/{check_id}` Architect{/blue} | Open |
| 2 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-003-BE-05`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
