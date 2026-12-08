# Test cases - EPIC-PLT-02 User Stories · EPIC-PLT-02 Tenant limits and features (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 12 |
| Acceptance criteria | 43 |
| Criteria with at least one proposed case | 43 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 75 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 5 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-PLT02-001 - Platform user reads the limits and capabilities of a tenant

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-001-01 (AC-PLT-06-02) | Given a tenant is chosen, when the read call is made, then it returns the current request limit per minute (per API key), the monthly allowance, and the optional capabilities with their on or off state. | TC-PLT02-001-J01 (unit), TC-PLT02-001-P01 (API) | Proposed |
| AC-US-PLT02-001-02 (AC-PLT-06-14) | Given a View-only Support user, when they call the read route, then they receive the limits and features; the change route stays closed to them (US-PLT02-003). | TC-PLT02-001-J02 (unit), TC-PLT02-001-P02 (API) | Proposed |

## US-PLT02-002 - Platform user gets the list of tenants for the picker

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-002-01 (AC-PLT-06-01) | Given the menu item, when it is chosen, then the picker list is available first and the form stays empty until a tenant is chosen (decision P-D2). | TC-PLT02-002-J01 (unit), TC-PLT02-002-P01 (API) | Proposed |
| AC-US-PLT02-002-02 (AC-PLT-06-15) | Given the picker, when it is opened, then Active and Suspended tenants are listed (a suspended one marked) and Offboarded tenants are not. | TC-PLT02-002-J02 (unit), TC-PLT02-002-P02 (API) | Proposed |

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

## US-PLT02-004 - A saved change applies from the next request and is recorded

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-004-01 (AC-SEC-PLT-06-06) | Given a role or permission change or a limit change, when the next request arrives, then the new value is in force, and an entry with who, what, when, the tenant, the old and new values and the result is written; the entry cannot be changed unseen. | TC-PLT02-004-S01 (security) | Proposed |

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

## US-PLT02-006 - A tenant that has used its whole monthly allowance is refused

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-006-01 (AC-PLT-06-09) | Given a tenant that has used its whole monthly allowance, when another check arrives, then the check is refused with the 429 reply of FR-003.2. Whether checks stop at the allowance or only warn, and the reply code (Annex D lists ALLOWANCE_EXCEEDED), are open. | TC-PLT02-006-J01 (unit), TC-PLT02-006-P01 (API) | Proposed |

## US-PLT02-007 - A capability switched off for a tenant is refused on every route

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-007-01 (AC-PLT-06-10) | Given the optional capabilities (infrared check, standalone live-person check), when a switch is turned on or off and saved, then the capability is available or not for that tenant from the next request. | TC-PLT02-007-J01 (unit), TC-PLT02-007-P01 (API) | Proposed |
| AC-US-PLT02-007-02 (AC-PLT-06-11) | Given a capability that is switched off for a tenant, when a call asks for it, then the call is refused with a clear reply that says the capability is not enabled; the reply code is not defined in Annex D. | TC-PLT02-007-J02 (unit), TC-PLT02-007-P02 (API) | Proposed |
| AC-US-PLT02-007-03 (AC-SEC-PLT-06-05) | Given a capability switched off for a tenant, when a caller sends the capability flag in the request body or asks for it by another route, then the call is still refused on the server; a tenant cannot switch a capability on for itself. | TC-PLT02-007-S01 (security) | Proposed |

## US-PLT02-008 - Tenant administrator is warned when 80% of the monthly allowance is used

Type BE | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-008-01 (AC-PLT-06-12) | Given a tenant that has used 80% of its monthly allowance, when the check runs, then the tenant administrator is warned, and the tenant appears in the Close to their allowance list of the Platform Overview. | TC-PLT02-008-J01 (unit), TC-PLT02-008-P01 (API) | Proposed |
| AC-US-PLT02-008-02 (AC-PLT-06-13) | Given the 80% warning, when the month changes, then the warning can be raised again in the new month, once per month per tenant. How the tenant administrator is warned (message in the console, e-mail, or both) is not stated. | TC-PLT02-008-J02 (unit), TC-PLT02-008-P02 (API) | Proposed |
| AC-US-PLT02-008-03 (AC-SEC-PLT-06-10) | Given the warning to the tenant administrator, when it is created or sent, then it shows only that tenant's figures and goes only to that tenant's administrators. | TC-PLT02-008-S01 (security) | Proposed |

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

## US-PLT02-011 - Limits, switches and the 80% warning work end to end with the device API and the dashboards

Type INT | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-011-01 (AC-PLT-06-06) | Given a tenant with a limit of N requests per minute per API key, when a key makes the (N plus 1)th call in that minute, then the call is refused with HTTP 429 and the reply RATE_LIMIT_EXCEEDED. | TC-PLT02-011-E01 (end-to-end), TC-PLT02-011-P01 (API) | Proposed |
| AC-US-PLT02-011-02 (AC-PLT-06-07) | Given any reply of the device API for a key with a limit, when it is read, then it carries headers showing the limit and the remaining quota; on the refusal it also says when to retry. | TC-PLT02-011-E02 (end-to-end), TC-PLT02-011-P02 (API) | Proposed |
| AC-US-PLT02-011-03 (AC-PLT-06-12) | Given a tenant that has used 80% of its monthly allowance, when the check runs, then the tenant administrator is warned, and the tenant appears in the Close to their allowance list of the Platform Overview. | TC-PLT02-011-E03 (end-to-end), TC-PLT02-011-P03 (API) | Proposed |

## US-PLT02-012 - Limits test pack: one tenant's overload and a failed counter never open the door

Type INT | workflow W14 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT02-012-01 (AC-PLT-06-08) | Given tenant A is over its limit, when tenant B makes calls, then B's calls are not slowed or refused because of A. | TC-PLT02-012-E01 (end-to-end), TC-PLT02-012-P01 (API) | Proposed |
| AC-US-PLT02-012-02 (AC-SEC-PLT-06-04) | Given a limit of N per minute per key, when a caller sends more than N calls in a minute with one key, then the extra calls are refused and the reply carries only the limit, the remaining quota and the retry hint, no other tenant's figures and no internal detail. | TC-PLT02-012-S01 (security) | Proposed |
| AC-US-PLT02-012-03 (AC-SEC-PLT-06-09) | Given an error inside the limit or permission check (for example the counter store is down), when a call arrives, then it is refused with the standard error, never allowed without a limit. | TC-PLT02-012-S02 (security) | Proposed |

