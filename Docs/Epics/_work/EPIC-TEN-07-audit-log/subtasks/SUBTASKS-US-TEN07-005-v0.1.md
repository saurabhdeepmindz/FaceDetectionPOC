# Sub-tasks US-TEN07-005 Read the log with an administrator-scope key (GET /v1/telemetry/logs)

{blue}Text in blue is Suggested by Deepmindz for ABC to confirm; black text is stated in the story, the LLD, the decision register or agreed.{/blue}

## 1. Purpose and status

This document gives the developer one card for every sub-task the LLD reserved for this story. A card names the file, the class and method, what to do, what it needs, the test to write first and when it is done. IDs are fixed by the LLD and are not changed here.

| Item | Value |
|---|---|
| Story | US-TEN07-005 Read the log with an administrator-scope key (GET /v1/telemetry/logs) (back end) |
| Epic | EPIC-TEN-07 Audit log (screen TEN-14, module M007) |
| Built from | `LLD-EPIC-TEN-07-audit-log-v0.1.md` (slices 6.4); `stories.json` of the epic; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins where the LLD differs) |
| Sub-tasks | 6 (`ST-TEN07-005-BE-01` to `ST-TEN07-005-BE-06`) |
| Acceptance criteria | 3 (2 security) |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD table its method steps come from |
| Closing card (test pack) | `ST-TEN07-005-BE-05` |
| Version | v0.1 draft, 5 December 2026 |

## 2. Acceptance criteria and tests

Test letters: J = pytest unit test; P = pytest API test; S = security test (one per security criterion); C = contract test (one per story, listed on the closing card). Test-case id form `TC-TEN07-005-<letter><nn>`.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN07-005-AC01 | AC-TEN-14-06 | Given a call with the key of tenant A, when it reads the log through `GET /v1/telemetry/logs`, then only tenant A's rows are returned. | TC-TEN07-005-J01, TC-TEN07-005-P01 | `ST-TEN07-005-BE-01`, `ST-TEN07-005-BE-03`, `ST-TEN07-005-BE-05` |
| TEN07-005-AC02 | AC-SEC-TEN-14-04 | Given the key-based call GET /v1/telemetry/logs, when it is called with a missing, wrong, revoked or device-scope key, then it is refused (401 or 403) and the tenant is always the tenant of the key. | TC-TEN07-005-S01 | `ST-TEN07-005-BE-05` |
| TEN07-005-AC03 | AC-SEC-TEN-14-10 | Given a page size above 200 or more requests per minute than the key's limit, when it is sent, then it is refused or limited with the standard error (429 with the wait time). | TC-TEN07-005-S02 | `ST-TEN07-005-BE-05` |

Each security test (S) is written first from the criterion's Given / When / Then as a placeholder that becomes real as the control cards are built. It runs in the security suite and saves under `.../test-results/security/`.

## 3. What must exist first

**Sub-tasks of other stories this story builds on**

| Needs | Used by | Why |
|---|---|---|
| `ST-TEN07-001-BE-07` (check_log_service.py) | `ST-TEN07-005-BE-05` | `CheckLogService.write(tenant_id, facts)` (the read methods are rows of slice B) |

**Platform and other-epic pieces (reuse, never rebuilt here)**

| Piece | Owner | Used by | If not built yet |
|---|---|---|---|
| `ApiKeyAuthenticationService` | EPIC-SEC-01 | `BE-05` | Stand-in of LLD section 8 (fake in `tests/`) |
| `KeyVerificationService` | EPIC-TEN-05 | `BE-05` | Stand-in of LLD section 8 (fake in `tests/`) |
| `RateLimitService` | EPIC-SEC-01 | `BE-05` | Stand-in of LLD section 8 (fake in `tests/`) |
| `RolePermissionPolicy` | EPIC-SEC-01 | `BE-05` | Stand-in of LLD section 8 (fake in `tests/`) |

This epic reserves no foundation sub-task (`ST-TEN07-000-..` does not exist in the LLD); the thin foundation of LLD 6.0 is reuse of platform and shared pieces.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-TEN07-005-BE-05` | all: J01, P01, S01, S02 (red) | `logs_router.list_logs` (key guard, admin scope, rate limit, one service call) |
| 2 | `ST-TEN07-005-BE-01` | J01, P01 | `DeviceLogQuerySchema.to_filter` (same rules, calls the same `LogFilterPolicy`) |
| 3 | `ST-TEN07-005-BE-02` | supporting test only | `DeviceLogPageSchema` (envelope `data.rows[]`, `data.next_cursor`) |
| 4 | `ST-TEN07-005-BE-03` | J01, P01 | `DeviceLogPagePresenter.present(page, request_id)` |
| 5 | `ST-TEN07-005-BE-04` | supporting test only | `get_group_names` (same port, same stand-in) |
| 6 | `ST-TEN07-005-BE-06` | supporting test only | `create_app` includes the telemetry logs router |

## 5. The sub-tasks

### ST-TEN07-005-BE-01 DeviceLogQuerySchema.to_filter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/telemetry/log_query_schema.py` - New |
| Classes and methods | `DeviceLogQuerySchema.to_filter` (same rules, calls the same `LogFilterPolicy`) |
| What to do | 1. Write the schema classes named in the class row with types, lengths and allowed characters from the story's field tables.<br>2. Refuse unknown names; the error names the field. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Write first: J01 in `backend/tests/unit/audit/test_device_log_read.py`; P01 in `backend/tests/api/audit/test_device_log_read_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 (Slice D: key-based read), file table row of `ST-TEN07-005-BE-01` |
| Done when | the tests J01, P01 of story 005 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-005-BE-02 DeviceLogPageSchema

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/schemas/telemetry/log_page_schema.py` - New |
| Classes and methods | `DeviceLogPageSchema` (envelope `data.rows[]`, `data.next_cursor`) |
| What to do | 1. Write the schema classes named in the class row with types, lengths and allowed characters from the story's field tables.<br>2. Refuse unknown names; the error names the field. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-005 and the card it supports. Closing card of the story: `ST-TEN07-005-BE-05` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 (Slice D: key-based read), file table row of `ST-TEN07-005-BE-02` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-005-BE-03 DeviceLogPagePresenter.present(page, request_id)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/presenters/log_page_presenter.py` - New |
| Classes and methods | `DeviceLogPagePresenter.present(page, request_id)` |
| What to do | 1. Shape the reply from the service view with the allowed fields only.<br>2. Drop anything not on the list; no secret, no image, no stack text. |
| Depends on | `ST-TEN07-005-BE-01`; `ST-TEN07-005-BE-02` |
| Test first | Write first: J01 in `backend/tests/unit/audit/test_device_log_read.py`; P01 in `backend/tests/api/audit/test_device_log_read_api.py`. Test cases are named in section 2 |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 (Slice D: key-based read), file table row of `ST-TEN07-005-BE-03` |
| Done when | the tests J01, P01 of story 005 pass; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

### ST-TEN07-005-BE-04 get_group_names

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/group_name_dependency.py` - New |
| Classes and methods | `get_group_names` (same port, same stand-in) |
| What to do | 1. Write the dependency function named in the class row; it calls the platform class and returns a context or refuses.<br>2. If the check itself fails, refuse; never allow by default. |
| Depends on | Nothing else; starts from the LLD and the tests |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-005 and the card it supports. Closing card of the story: `ST-TEN07-005-BE-05` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 (Slice D: key-based read), file table row of `ST-TEN07-005-BE-04` |
| Decision register | DR-08: group names come from the `sites` table; group id is the site id as text. |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN07-005-S01 to S02 and the P/E cases of section 2. Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-005-BE-05 logs_router.list_logs

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/routers/telemetry/logs_router.py` - Extend (skeleton) |
| Classes and methods | `logs_router.list_logs` (key guard, admin scope, rate limit, one service call) |
| What to do | 1. Key in `X-API-Key`; refuse missing, wrong, revoked (401); tenant and scope come from the key (A01)<br>2. Require scope `admin`; a device-scope key gets 403<br>3. Requests per minute per key; over the limit gives 429 with `Retry-After` (A04)<br>4. Same schema rules and the same policy as the console<br>5. Same query<br>6. Reply in the EPIC-API-05 envelope with `request_id`; no image |
| Depends on | `ST-TEN07-001-BE-07`; `ST-TEN07-005-BE-01`; `ST-TEN07-005-BE-03`; `ST-TEN07-005-BE-02`; `ST-TEN07-005-BE-04`; Reuse ApiKeyAuthenticationService (EPIC-SEC-01); Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse RateLimitService (EPIC-SEC-01); Reuse KeyVerificationService (EPIC-TEN-05) |
| Test first | Closing card: write all test cases of this story first, red: J01, P01, S01, S02. J in `backend/tests/unit/audit/test_device_log_read.py`. P in `backend/tests/api/audit/test_device_log_read_api.py`. S in `backend/tests/security/test_audit_log_security.py`. C in `backend/tests/contract/audit/test_device_log_read_contract.py`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 (Slice D: key-based read), steps table `logs_router.list_logs` |
| OWASP | A01 · AC-SEC-TEN-14-04 · Key-based route: missing, wrong, revoked or device-scope key refused; tenant is the key's tenant / A04 · AC-SEC-TEN-14-10 · Key-based route is rate limited per key |
| Decision register | DR-05: key verification is `KeyVerificationService` of EPIC-TEN-05 (EPIC-SEC-01 only supplies `SecureTokenService`); this card calls it and builds none of it. |
| Done when | the tests J01, P01, S01, S02 of story 005 pass; the security test S01 of AC-SEC-TEN-14-04 and S02 of AC-SEC-TEN-14-10 passes, and `@owasp A01 AC-SEC-TEN-14-04 @owasp A04 AC-SEC-TEN-14-10` is in the class block of the pseudo-code; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | Branch table: each answer class (400, 401, 403, 405, 429, 500, network) has one test, ids TC-TEN07-005-S01 to S02 and the P/E cases of section 2; Identifiers in the path: no path identifier on this route (query values only, each checked by the schema); the route is added to the hostile-input sweep and to the company-scope manifest (EPIC-SEC-01). Rollback test, credential question and late call: not applicable unless named above |

### ST-TEN07-005-BE-06 create_app

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/main.py` - Extend (skeleton) |
| Classes and methods | `create_app` includes the telemetry logs router |
| What to do | 1. Add one line to `create_app` that includes the router of this epic; touch nothing else in the file. |
| Depends on | `ST-TEN07-005-BE-05` |
| Test first | Supporting unit test (no own test-case id); it carries story US-TEN07-005 and the card it supports. Closing card of the story: `ST-TEN07-005-BE-05` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 (Slice D: key-based read), file table row of `ST-TEN07-005-BE-06` |
| Done when | its supporting unit test passes and the closing card's tests do not break; file limits hold (class 250 lines, method 30 lines); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built |
| Prevention checks | None apply to this card (no shared client or guard, no multi-row write, no date rule, no path identifier, no form, no sign-out) |

## 6. Trace

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| `ST-TEN07-005-BE-01` | TEN07-005-AC01 | J01, P01 | `log_query_schema.py` | 6.4 |
| `ST-TEN07-005-BE-02` | (supporting) | - | `log_page_schema.py` | 6.4 |
| `ST-TEN07-005-BE-03` | TEN07-005-AC01 | J01, P01 | `log_page_presenter.py` | 6.4 |
| `ST-TEN07-005-BE-04` | (supporting) | - | `group_name_dependency.py` | 6.4 |
| `ST-TEN07-005-BE-05` | TEN07-005-AC01, TEN07-005-AC02, TEN07-005-AC03 | J01, P01, S01, S02 | `logs_router.py` | 6.4 |
| `ST-TEN07-005-BE-06` | (supporting) | - | `main.py` | 6.4 |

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
| 1 | TBD-Future: which scope may call it (Appendix B point 1) | {blue}`RolePermissionPolicy.allows` (scope) Administrator scope only Architect{/blue} | Open |
| 2 | The LLD reserves no separate test sub-task for this story. The closing card is `ST-TEN07-005-BE-05`; test file paths are Suggested (LLD section 10 names the tools only). | {blue}Keep the closing card as chosen; if the team wants test sub-tasks, add them at sprint planning without changing a reserved id.{/blue} | Open |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task, pseudo-code pending (pass 2) | Deepmindz |
