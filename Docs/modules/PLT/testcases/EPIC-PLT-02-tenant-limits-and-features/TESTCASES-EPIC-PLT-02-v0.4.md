# Test cases - EPIC-PLT-02 User Stories · EPIC-PLT-02 Tenant limits and features (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 12 |
| Acceptance criteria | 43 |
| Criteria with at least one proposed case | 43 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 136 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 5 |
| Functional cases added by S21: error and edge | 46 |
| Functional cases added by S21: contract | 3 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 1 |
| Security cases added by S23: control 4, abuse 7, sweep 0, status matrix 0 | 11 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-PLT02-001 - Platform user reads the limits and capabilities of a tenant

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-001-01 (AC-PLT-06-02) | Given a tenant is chosen, when the read call is made, then it returns the current request limit per minute (per API key), the monthly allowance, and the optional capabilities with their on or off state. | TC-PLT02-001-J01 (unit), TC-PLT02-001-P01 (API) | Proposed |
| AC-US-PLT02-001-02 (AC-PLT-06-14) | Given a View-only Support user, when they call the read route, then they receive the limits and features; the change route stays closed to them (US-PLT02-003). | TC-PLT02-001-J02 (unit), TC-PLT02-001-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-001-P03 | alternative flow | API | Unknown or Offboarded tenant: not found. |
| TC-PLT02-001-P04 | alternative flow | API | A tenant role calls the route: refused. |
| TC-PLT02-001-P05 | alternative flow | API | A suspended tenant: readable; whether it can be changed is open (Appendix B point 10, TBD-PLT02-10). |
| TC-PLT02-001-P06 | named error | API | NotFound: Unknown or Offboarded tenant -> 404 |
| TC-PLT02-001-P07 | named error | API | Forbidden: Tenant role -> 403 |
| TC-PLT02-001-C01 | contract | contract | C-PLT02-01: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT02-002 - Platform user gets the list of tenants for the picker

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-002-01 (AC-PLT-06-01) | Given the menu item, when it is chosen, then the picker list is available first and the form stays empty until a tenant is chosen (decision P-D2). | TC-PLT02-002-J01 (unit), TC-PLT02-002-P01 (API) | Proposed |
| AC-US-PLT02-002-02 (AC-PLT-06-15) | Given the picker, when it is opened, then Active and Suspended tenants are listed (a suspended one marked) and Offboarded tenants are not. | TC-PLT02-002-J02 (unit), TC-PLT02-002-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-002-P03 | alternative flow | API | No tenant exists: an empty list; the page shows an empty picker. |
| TC-PLT02-002-P04 | alternative flow | API | A tenant role calls the route: refused. |
| TC-PLT02-002-C01 | contract | contract | C-PLT02-02: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT02-003 - Platform administrator saves limits and switches together

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-003-01 (AC-PLT-06-04) | Given valid values, when the save call is sent, then the limits and switches are saved together, and the answer says they apply from the next request. | TC-PLT02-003-J01 (unit), TC-PLT02-003-P01 (API) | Proposed |
| AC-US-PLT02-003-02 (AC-PLT-06-05) | Given a request limit or allowance that is empty, zero, negative, not a whole number or outside the allowed range, when the save call is sent, then the field is named, nothing is saved and the old limits stay in force. The allowed range is not stated. | TC-PLT02-003-J02 (unit), TC-PLT02-003-P02 (API) | Proposed |
| AC-US-PLT02-003-03 (AC-SEC-PLT-06-01) | Given a user who is not a Platform Super Administrator (View-only Support, tenant administrator, tenant viewer, or no session), when they call the limits or features update directly on the API, then the server refuses with the standard error and writes an audit entry; a tenant administrator cannot change the limits of their own tenant. | TC-PLT02-003-S01 (security) | Proposed |
| AC-US-PLT02-003-04 (AC-SEC-PLT-06-02) | Given a limit, allowance or switch with a wrong type or range (text, decimal, negative, zero, very large, a switch that does not exist), when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-PLT02-003-S02 (security) | Proposed |
| AC-US-PLT02-003-05 (AC-SEC-PLT-06-03) | Given a tenant identifier in the address that does not exist or belongs to an Offboarded tenant, when a change is sent, then the standard not-found or refusal error is returned and nothing changes. | TC-PLT02-003-S03 (security) | Proposed |
| AC-US-PLT02-003-06 (AC-SEC-PLT-06-07) | Given two administrators who opened the same tenant, when the second saves after the first, then the second save is refused with a message to reload instead of silently overwriting. | TC-PLT02-003-S04 (security) | Proposed |
| AC-US-PLT02-003-07 (AC-SEC-PLT-06-08) | Given a failure while saving limits and switches together, when it happens, then neither is changed and the administrator gets the standard error. | TC-PLT02-003-S05 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT02-003-V01 | requests_per_minute: whole positive number within the allowed range -> 400 VALIDATION_FAILED naming the field | Proposed |
| TC-PLT02-003-V02 | monthly_allowance: whole positive number -> 400 VALIDATION_FAILED | Proposed |
| TC-PLT02-003-V03 | features: only known switches, true or false -> 400 VALIDATION_FAILED | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-003-P03 | alternative flow | API | View-only Support, tenant administrator, tenant viewer or no session: refused and an audit entry written; a tenant administrator cannot change the limits of their own tenant. |
| TC-PLT02-003-P04 | alternative flow | API | A number that is empty, zero, negative, decimal, text or very large, or a switch that does not exist: refused naming the field. |
| TC-PLT02-003-P05 | alternative flow | API | Two administrators edit at once: the second save is refused with a message to reload (suggested). |
| TC-PLT02-003-P06 | alternative flow | API | A suspended tenant: allowed (suggested); an Offboarded tenant: refused (Appendix B point 10, TBD-PLT02-10). |
| TC-PLT02-003-P07 | alternative flow | API | A lower allowance than already used this month: allowed; the tenant is then over the limit at once (Appendix B point 11). |
| TC-PLT02-003-P08 | named error | API | Forbidden: Not a Super Administrator -> 403 and an audit entry |
| TC-PLT02-003-P09 | named error | API | StaleVersion: Saved by someone else -> 409 reload message |
| TC-PLT02-003-P10 | named error | API | NotFound: Unknown or Offboarded tenant -> 404 |
| TC-PLT02-003-C01 | contract | contract | C-PLT02-03: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT02-004 - A saved change applies from the next request and is recorded

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-004-01 (AC-SEC-PLT-06-06) | Given a role or permission change or a limit change, when the next request arrives, then the new value is in force, and an entry with who, what, when, the tenant, the old and new values and the result is written; the entry cannot be changed unseen. | TC-PLT02-004-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-004-P01 | alternative flow | API | Counters already running in the current minute: the new limit applies from the next request; counters restart at the next minute (Appendix B point 15, TBD-PLT02-15). |
| TC-PLT02-004-P02 | alternative flow | API | A change made while a check that uses a switch is in progress: that check finishes under the old value (Appendix B). |

## US-PLT02-005 - Calls over the tenant's limit are refused with 429 and the quota headers

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-005-01 (AC-PLT-06-06) | Given a tenant with a limit of N requests per minute per API key, when a key makes the (N plus 1)th call in that minute, then the call is refused with HTTP 429 and the reply RATE_LIMIT_EXCEEDED. | TC-PLT02-005-J01 (unit), TC-PLT02-005-P01 (API) | Proposed |
| AC-US-PLT02-005-02 (AC-PLT-06-07) | Given any reply of the device API for a key with a limit, when it is read, then it carries headers showing the limit and the remaining quota; on the refusal it also says when to retry. | TC-PLT02-005-J02 (unit), TC-PLT02-005-P02 (API) | Proposed |
| AC-US-PLT02-005-03 (AC-PLT-06-08) | Given tenant A is over its limit, when tenant B makes calls, then B's calls are not slowed or refused because of A. | TC-PLT02-005-J03 (unit), TC-PLT02-005-P03 (API) | Proposed |
| AC-US-PLT02-005-04 (AC-SEC-PLT-06-04) | Given a limit of N per minute per key, when a caller sends more than N calls in a minute with one key, then the extra calls are refused and the reply carries only the limit, the remaining quota and the retry hint, no other tenant's figures and no internal detail. | TC-PLT02-005-S01 (security) | Proposed |
| AC-US-PLT02-005-05 (AC-SEC-PLT-06-09) | Given an error inside the limit or permission check (for example the counter store is down), when a call arrives, then it is refused with the standard error, never allowed without a limit. | TC-PLT02-005-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-005-P04 | alternative flow | API | Reply code conflict: FR-003.2 says RATE_LIMIT_EXCEEDED, Annex D.5 lists RATE_LIMITED (Appendix B point 1, TBD-PLT02-01). |
| TC-PLT02-005-P05 | alternative flow | API | The tenant limit and a key's own limit disagree: the tenant limit is the ceiling (assumed; Appendix B point 8). |
| TC-PLT02-005-P06 | alternative flow | API | A call at the moment of the change uses the old or new value, never both. |

## US-PLT02-006 - A tenant that has used its whole monthly allowance is refused

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-006-01 (AC-PLT-06-09) | Given a tenant that has used its whole monthly allowance, when another check arrives, then the check is refused with the 429 reply of FR-003.2. Whether checks stop at the allowance or only warn, and the reply code (Annex D lists ALLOWANCE_EXCEEDED), are open. | TC-PLT02-006-J01 (unit), TC-PLT02-006-P01 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-006-P02 | alternative flow | API | The FRD only warns at 80%; Annex D.5 lists ALLOWANCE_EXCEEDED; whether checks stop or only warn is open (Appendix B point 3, TBD-PLT02-03). |
| TC-PLT02-006-P03 | alternative flow | API | A check of several photos counts once (decision P-D6, Q-001 and Q-014 open). |
| TC-PLT02-006-P04 | alternative flow | API | Lowering the allowance below the used count refuses the next check at once. |

## US-PLT02-007 - A capability switched off for a tenant is refused on every route

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-007-01 (AC-PLT-06-10) | Given the optional capabilities (infrared check, standalone live-person check), when a switch is turned on or off and saved, then the capability is available or not for that tenant from the next request. | TC-PLT02-007-J01 (unit), TC-PLT02-007-P01 (API) | Proposed |
| AC-US-PLT02-007-02 (AC-PLT-06-11) | Given a capability that is switched off for a tenant, when a call asks for it, then the call is refused with a clear reply that says the capability is not enabled; the reply code is not defined in Annex D. | TC-PLT02-007-J02 (unit), TC-PLT02-007-P02 (API) | Proposed |
| AC-US-PLT02-007-03 (AC-SEC-PLT-06-05) | Given a capability switched off for a tenant, when a caller sends the capability flag in the request body or asks for it by another route, then the call is still refused on the server; a tenant cannot switch a capability on for itself. | TC-PLT02-007-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-007-P03 | alternative flow | API | A switch is turned off while a check that uses it is in progress: that check finishes. |
| TC-PLT02-007-P04 | alternative flow | API | Reply code is not defined in Annex D.5; FEATURE_NOT_ENABLED suggested (Appendix B point 7, TBD-PLT02-07). |
| TC-PLT02-007-P05 | alternative flow | API | The full list of switches is open (Appendix B point 6, TBD-PLT02-06). |

## US-PLT02-008 - Tenant administrator is warned when 80% of the monthly allowance is used

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-008-01 (AC-PLT-06-12) | Given a tenant that has used 80% of its monthly allowance, when the check runs, then the tenant administrator is warned, and the tenant appears in the Close to their allowance list of the Platform Overview. | TC-PLT02-008-J01 (unit), TC-PLT02-008-P01 (API) | Proposed |
| AC-US-PLT02-008-02 (AC-PLT-06-13) | Given the 80% warning, when the month changes, then the warning can be raised again in the new month, once per month per tenant. How the tenant administrator is warned (message in the console, e-mail, or both) is not stated. | TC-PLT02-008-J02 (unit), TC-PLT02-008-P02 (API) | Proposed |
| AC-US-PLT02-008-03 (AC-SEC-PLT-06-10) | Given the warning to the tenant administrator, when it is created or sent, then it shows only that tenant's figures and goes only to that tenant's administrators. | TC-PLT02-008-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-008-P03 | alternative flow | API | The tenant crosses 80% again in the same month: no second warning (suggested). |
| TC-PLT02-008-P04 | alternative flow | API | The month changes: the warning can be raised again. |
| TC-PLT02-008-P05 | alternative flow | API | How the administrator is warned (console, e-mail, or both) is open (Appendix B point 5, TBD-PLT02-05). |
| TC-PLT02-008-P06 | alternative flow | API | The allowance is lowered below 80% used: the next run warns. |

## US-PLT02-009 - Platform user opens the limits of a tenant from the list or the menu

Type FE | workflow W14 | screens PLT-06 · HF-PLT-06-tenant-limits-and-features.html#main

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-009-01 (AC-PLT-06-01) | Given the Tenant List, when the Super Administrator chooses Limits on a row, then the screen opens for that tenant with its name and code in the title; and given the menu item, when it is chosen, then a tenant picker comes first and the form is empty until a tenant is chosen (decision P-D2). | TC-PLT02-009-E01 (end-to-end), TC-PLT02-009-J01 (unit) | Proposed |
| AC-US-PLT02-009-02 (AC-PLT-06-02) | Given a tenant is chosen, when the screen opens, then it shows the current request limit per minute (per API key), the monthly allowance, and the optional capabilities with their on or off state. | TC-PLT02-009-E02 (end-to-end), TC-PLT02-009-J02 (unit) | Proposed |
| AC-US-PLT02-009-03 (AC-PLT-06-12) | Given the 80% rule, when the screen is read, then it states that the tenant administrator is warned at 80% of the monthly allowance. | TC-PLT02-009-E03 (end-to-end), TC-PLT02-009-J03 (unit) | Proposed |
| AC-US-PLT02-009-04 (AC-PLT-06-14) | Given a View-only Support user, when they open the screen, then they read the limits and features, the fields are disabled and Save and apply is not shown (decision P-D7). | TC-PLT02-009-E04 (end-to-end), TC-PLT02-009-J04 (unit) | Proposed |
| AC-US-PLT02-009-05 (AC-PLT-06-15) | Given the picker, when it is opened, then Active and Suspended tenants are listed (a suspended one marked) and Offboarded tenants are not. | TC-PLT02-009-E05 (end-to-end), TC-PLT02-009-J05 (unit) | Proposed |
| AC-US-PLT02-009-06 (AC-SEC-PLT-06-01) | Given a View-only Support user, a tenant administrator or a tenant viewer, when they look for the change controls, then Save and apply is not shown and a tenant administrator has no such page for their own tenant; the server refusal, not the hidden button, is the control. | TC-PLT02-009-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-009-E06 | alternative flow | end-to-end | Read fails: the standard error banner. |
| TC-PLT02-009-E07 | alternative flow | end-to-end | The tenant is Offboarded or unknown: not found message. |
| TC-PLT02-009-E08 | alternative flow | end-to-end | A tenant role opening the address: refused. |
| TC-PLT02-009-E09 | alternative flow | end-to-end | Markup in a tenant name is shown as text. |
| TC-PLT02-009-E10 | named error | end-to-end | NOT_FOUND: Unknown or Offboarded tenant -> Not found message |
| TC-PLT02-009-E11 | named error | end-to-end | FORBIDDEN: Tenant role -> Standard message |

## US-PLT02-010 - Platform administrator edits limits and switches and saves them

Type FE | workflow W14 | screens PLT-06 · HF-PLT-06-tenant-limits-and-features.html#unsaved-changes, PLT-06 · HF-PLT-06-tenant-limits-and-features.html#saved

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-010-01 (AC-PLT-06-03) | Given the administrator changes a value, when they edit it, then the page shows 'You have unsaved changes'; when they press Cancel, then the saved values come back. | TC-PLT02-010-E01 (end-to-end), TC-PLT02-010-J01 (unit) | Proposed |
| AC-US-PLT02-010-02 (AC-PLT-06-04) | Given valid values, when Save and apply is pressed, then the limits and switches are saved together, the page says 'Saved, applied at once', the new limits are used from the next request, and the change is recorded with the administrator's name and the time. | TC-PLT02-010-E02 (end-to-end), TC-PLT02-010-J02 (unit) | Proposed |
| AC-US-PLT02-010-03 (AC-PLT-06-05) | Given a request limit or allowance that is empty, zero, negative, not a whole number or outside the allowed range, when Save is pressed, then the field is marked, nothing is saved and the old limits stay in force. The allowed range is not stated. | TC-PLT02-010-E03 (end-to-end), TC-PLT02-010-J03 (unit) | Proposed |
| AC-US-PLT02-010-04 (AC-PLT-06-10) | Given a switch for the infrared check or the standalone live-person check, when it is turned on or off and saved, then the page shows the new state and the capability applies from the next request. | TC-PLT02-010-E04 (end-to-end), TC-PLT02-010-J04 (unit) | Proposed |
| AC-US-PLT02-010-05 (AC-SEC-PLT-06-02) | Given a limit, allowance or switch with a wrong type or range, when it is sent, then the page shows the server's refusal naming the field and nothing is saved. | TC-PLT02-010-S01 (security) | Proposed |
| AC-US-PLT02-010-06 (AC-SEC-PLT-06-07) | Given two administrators who opened the same tenant, when the second saves after the first, then the page shows a message to reload instead of silently overwriting. | TC-PLT02-010-S02 (security) | Proposed |
| AC-US-PLT02-010-07 (AC-SEC-PLT-06-08) | Given a failure while saving limits and switches together, when it happens, then the page shows the standard error and both parts keep their old values. | TC-PLT02-010-S03 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT02-010-V01 | Request limit per minute: whole positive number -> Field marked with the server's message | Proposed |
| TC-PLT02-010-V02 | Monthly allowance: whole positive number -> Field marked with the server's message | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-010-E05 | alternative flow | end-to-end | Leaving with unsaved changes discards them; an ask-before-leaving prompt is suggested (Appendix B point 13, TBD-PLT02-13). |
| TC-PLT02-010-E06 | alternative flow | end-to-end | Save pressed twice: the button is disabled while the call runs. |
| TC-PLT02-010-E07 | alternative flow | end-to-end | Server refusal (403): the standard message; a View-only user never sees the button. |
| TC-PLT02-010-E08 | alternative flow | end-to-end | Session ended: sign-in. |
| TC-PLT02-010-E09 | named error | end-to-end | VALIDATION_FAILED: Wrong number or switch -> Field marked |
| TC-PLT02-010-E10 | named error | end-to-end | STALE_VERSION: Saved by someone else -> Reload message |
| TC-PLT02-010-E11 | named error | end-to-end | FORBIDDEN: Not a Super Administrator -> Standard message |

## US-PLT02-011 - Limits, switches and the 80% warning work end to end with the device API and the dashboards

Type INT | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-011-01 (AC-PLT-06-06) | Given a tenant with a limit of N requests per minute per API key, when a key makes the (N plus 1)th call in that minute, then the call is refused with HTTP 429 and the reply RATE_LIMIT_EXCEEDED. | TC-PLT02-011-E01 (end-to-end), TC-PLT02-011-P01 (API) | Proposed |
| AC-US-PLT02-011-02 (AC-PLT-06-07) | Given any reply of the device API for a key with a limit, when it is read, then it carries headers showing the limit and the remaining quota; on the refusal it also says when to retry. | TC-PLT02-011-E02 (end-to-end), TC-PLT02-011-P02 (API) | Proposed |
| AC-US-PLT02-011-03 (AC-PLT-06-12) | Given a tenant that has used 80% of its monthly allowance, when the check runs, then the tenant administrator is warned, and the tenant appears in the Close to their allowance list of the Platform Overview. | TC-PLT02-011-E03 (end-to-end), TC-PLT02-011-P03 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-011-P04 | alternative flow | API | EPIC-API-05, EPIC-API-03 and EPIC-TEN-01 are not yet built: the test runs against stubs of their assumed interface and is repeated when they exist. |
| TC-PLT02-011-P05 | alternative flow | API | The reply code differs (RATE_LIMIT_EXCEEDED or RATE_LIMITED): the test reads the code from one place (TBD-PLT02-01). |

### Journey W14 added by S22 (TC-PLT02-011-E04)

Case TC-PLT02-011-E04 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 8 steps | Proposed

**Journey W14 - Review platform usage, limits and administrators.** Trigger: A month-end review, a tenant near its allowance or a new support colleague. Precondition: Tenants exist and have made checks. Outcome: Usage is known, limits are right and the right people have access.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | ACC-P1 Asha Rao (Platform Super Administrator) | Opens the platform overview (person acts) | Platform Overview | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 2 | ACC-P1 Asha Rao (Platform Super Administrator) | Reads checks per tenant and exports them (person acts) | Platform Usage Report | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 3 | ACC-P1 Asha Rao (Platform Super Administrator) | Changes the limits of a tenant (person acts) | Tenant Limits and Features | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 4 | the FDAPI platform | Saves the limits and applies them at once (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 5 | ACC-P1 Asha Rao (Platform Super Administrator) | Adds a platform administrator with a role (person acts) | Platform Administrator Users | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 6 | the FDAPI platform | Sends the invitation and records the action (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 7 | Platform Super Admin | Usage, limits and access are up to date (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: A platform administrator is locked after repeated failed sign-ins and must be unlocked (FR-005.3).

{blue}Negative steps (suggested, role by role): ACC-T1 (Tenant Administrator) calls the first platform step: refused.{/blue}

Data: DS-01, DS-02, DS-06 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


## US-PLT02-012 - Limits test pack: one tenant's overload and a failed counter never open the door

Type INT | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-012-01 (AC-PLT-06-08) | Given tenant A is over its limit, when tenant B makes calls, then B's calls are not slowed or refused because of A. | TC-PLT02-012-E01 (end-to-end), TC-PLT02-012-P01 (API) | Proposed |
| AC-US-PLT02-012-02 (AC-SEC-PLT-06-04) | Given a limit of N per minute per key, when a caller sends more than N calls in a minute with one key, then the extra calls are refused and the reply carries only the limit, the remaining quota and the retry hint, no other tenant's figures and no internal detail. | TC-PLT02-012-S01 (security) | Proposed |
| AC-US-PLT02-012-03 (AC-SEC-PLT-06-09) | Given an error inside the limit or permission check (for example the counter store is down), when a call arrives, then it is refused with the standard error, never allowed without a limit. | TC-PLT02-012-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT02-012-P02 | alternative flow | API | The default is below the planning load: the pack reports it for a decision. |

### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-PLT02-012-S03 | A06: N/A |  | `@owasp A06   (N/A)` |
| TC-PLT02-012-S04 | A07: N/A |  | `@owasp A07   (N/A)` |
| TC-PLT02-012-S05 | A08: N/A |  | `@owasp A08   (N/A)` |
| TC-PLT02-012-S06 | A10: N/A |  | `@owasp A10   (N/A)` |

#### Abuse cases for the routes of this epic

Routes: C-PLT02-01 GET /admin/v1/tenants/{tenant_id}; C-PLT02-02 GET /admin/v1/tenants/picker; C-PLT02-03 PUT /admin/v1/tenants/{tenant_id}/limits-and-features

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-PLT02-012-S07 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-PLT02-012-S08 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-PLT02-012-S09 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-PLT02-012-S10 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-PLT02-012-S11 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-PLT02-012-S12 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-PLT02-012-S13 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Only a Platform Super Administrator may change limits; any other caller is refused on the server and the refusal is written to the audit log | AC-SEC-PLT-06-01 | TC-PLT02-003-S01, TC-PLT02-009-S01 | `@owasp A01 AC-SEC-PLT-06-01  (Only a Platform Super Administrator may change lim)` |
| A01 | The Save button is hidden for other roles; this is only a convenience, the server refusal is the control | AC-SEC-PLT-06-01 | TC-PLT02-003-S01, TC-PLT02-009-S01 | `@owasp A01 AC-SEC-PLT-06-01  (The Save button is hidden for other roles; this is)` |
| A01 | Unknown or Offboarded tenant identifier: standard not-found, nothing changes | AC-SEC-PLT-06-03 | TC-PLT02-003-S03 | `@owasp A01 AC-SEC-PLT-06-03  (Unknown or Offboarded tenant identifier: standard )` |
| A01 | A capability switched off is refused on the server whatever the body or route says; a tenant cannot switch a capability on for itself | AC-SEC-PLT-06-05 | TC-PLT02-007-S01 | `@owasp A01 AC-SEC-PLT-06-05  (A capability switched off is refused on the server)` |
| A01 | A warning goes only to that tenant's administrators and shows only that tenant's figures | AC-SEC-PLT-06-10 | TC-PLT02-008-S01 | `@owasp A01 AC-SEC-PLT-06-10  (A warning goes only to that tenant's administrator)` |
| A02 | Contact addresses of tenant administrators are used only for that tenant's warning and never written to a log or another tenant's reply | AC-SEC-PLT-06-10 | TC-PLT02-008-S01 | `@owasp A02 AC-SEC-PLT-06-10  (Contact addresses of tenant administrators are use)` |
| A03 | Every limit, allowance and switch is checked for type and range on the server; the field is named; nothing is saved | AC-SEC-PLT-06-02 | TC-PLT02-003-S02, TC-PLT02-010-S01 | `@owasp A03 AC-SEC-PLT-06-02  (Every limit, allowance and switch is checked for t)` |
| A03 | The page checks the same rules before sending and shows the server message under the field | AC-SEC-PLT-06-02 | TC-PLT02-003-S02, TC-PLT02-010-S01 | `@owasp A03 AC-SEC-PLT-06-02  (The page checks the same rules before sending and )` |
| A04 | A call over the limit is refused with 429; the reply carries only this key's limit, remaining quota and retry hint | AC-SEC-PLT-06-04 | TC-PLT02-005-S01, TC-PLT02-012-S01 | `@owasp A04 AC-SEC-PLT-06-04  (A call over the limit is refused with 429; the rep)` |
| A04 | A save with an old version is refused so two administrators never overwrite each other silently | AC-SEC-PLT-06-07 | TC-PLT02-003-S04, TC-PLT02-010-S02 | `@owasp A04 AC-SEC-PLT-06-07  (A save with an old version is refused so two admin)` |
| A04 | The page shows a reload message on a stale save instead of overwriting | AC-SEC-PLT-06-07 | TC-PLT02-003-S04, TC-PLT02-010-S02 | `@owasp A04 AC-SEC-PLT-06-07  (The page shows a reload message on a stale save in)` |
| A04 | Limits and switches are saved in one unit of work; a failure leaves both unchanged | AC-SEC-PLT-06-08 | TC-PLT02-003-S05, TC-PLT02-010-S03 | `@owasp A04 AC-SEC-PLT-06-08  (Limits and switches are saved in one unit of work;)` |
| A04 | The page sends one request and shows the standard error when the save fails | AC-SEC-PLT-06-08 | TC-PLT02-003-S05, TC-PLT02-010-S03 | `@owasp A04 AC-SEC-PLT-06-08  (The page sends one request and shows the standard )` |
| A04 | A failed limit lookup or counter store refuses the call and never allows it without a limit | AC-SEC-PLT-06-09 | TC-PLT02-005-S02, TC-PLT02-012-S02 | `@owasp A04 AC-SEC-PLT-06-09  (A failed limit lookup or counter store refuses the)` |
| A05 | Over-limit reply headers hold only limit, remaining and retry hint; no internal detail or other tenant's figure | AC-SEC-PLT-06-04 | TC-PLT02-005-S01, TC-PLT02-012-S01 | `@owasp A05 AC-SEC-PLT-06-04  (Over-limit reply headers hold only limit, remainin)` |
| A06 | N/A |  | TC-PLT02-012-S03 | `@owasp A06   (N/A)` |
| A07 | N/A |  | TC-PLT02-012-S04 | `@owasp A07   (N/A)` |
| A08 | N/A |  | TC-PLT02-012-S05 | `@owasp A08   (N/A)` |
| A09 | Each change of limits or switches is recorded with who, what, when, tenant, old and new values and result; the entry cannot be changed unseen | AC-SEC-PLT-06-06 | TC-PLT02-004-S01 | `@owasp A09 AC-SEC-PLT-06-06  (Each change of limits or switches is recorded with)` |
| A09 | The new value is in force from the next request, and the first request after a save is tested to see it | AC-SEC-PLT-06-06 | TC-PLT02-004-S01 | `@owasp A09 AC-SEC-PLT-06-06  (The new value is in force from the next request, a)` |
| A10 | N/A |  | TC-PLT02-012-S06 | `@owasp A10   (N/A)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

