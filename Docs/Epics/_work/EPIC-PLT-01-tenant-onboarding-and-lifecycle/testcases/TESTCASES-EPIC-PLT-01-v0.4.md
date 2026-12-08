# Test cases - EPIC-PLT-01 User Stories · EPIC-PLT-01 Tenant onboarding and lifecycle (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 14 |
| Acceptance criteria | 79 |
| Criteria with at least one proposed case | 79 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 236 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 17 |
| Functional cases added by S21: error and edge | 72 |
| Functional cases added by S21: contract | 6 |
| Functional cases added by S21: keyboard | 3 |
| Journeys added by S22 (one per workflow) | 4 |
| Security cases added by S23: control 2, abuse 7, sweep 0, status matrix 0 | 9 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-PLT01-001 - Platform administrator reads the tenant list with search and status filter

Type BE | workflow W2 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-001-01 (AC-PLT-04-01) | Given tenants exist, when a platform user calls the list, then every tenant is returned with name, code, delivery type, status (Active, Suspended or Offboarded) and last activity. | TC-PLT01-001-J01 (unit), TC-PLT01-001-P01 (API) | Proposed |
| AC-US-PLT01-001-02 (AC-PLT-04-02) | Given the list, when q holds part of a name or code, or status is given, then only matching tenants are returned; when nothing matches, the answer is an empty list. | TC-PLT01-001-J02 (unit), TC-PLT01-001-P02 (API) | Proposed |
| AC-US-PLT01-001-03 (AC-PLT-04-13) | Given a View-only Support user, when they call the list, then they can read it; the answer is the same list. | TC-PLT01-001-J03 (unit), TC-PLT01-001-P03 (API) | Proposed |
| AC-US-PLT01-001-04 (AC-PLT-04-15) | Given the Last activity field, when it is returned, then it holds the time of the tenant's most recent check or sign-in. The meaning is not defined in the FRD. | TC-PLT01-001-J04 (unit), TC-PLT01-001-P04 (API) | Proposed |
| AC-US-PLT01-001-05 (AC-PLT-05-09) | Given a new tenant, when the list is called, then it appears with status Active. | TC-PLT01-001-J05 (unit), TC-PLT01-001-P05 (API) | Proposed |
| AC-US-PLT01-001-06 (AC-SEC-PLT-04-09) | Given a search text or a status name that is not on the list, when it is sent, then the status is refused and the search text is treated as plain text (hostile strings do not change the query). | TC-PLT01-001-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-001-V01 | status: active, suspended or offboarded -> 400 VALIDATION_FAILED | Proposed |
| TC-PLT01-001-V02 | q: at most 100 characters -> 400 VALIDATION_FAILED | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-001-P06 | alternative flow | API | Search text with quote, comment or markup characters: treated as plain text; nothing changes in the query. |
| TC-PLT01-001-P07 | alternative flow | API | A status that is not on the list: refused. |
| TC-PLT01-001-P08 | alternative flow | API | A new tenant appears with status Active (AC-PLT-05-09). |
| TC-PLT01-001-P09 | alternative flow | API | A tenant role calls the route: refused. |
| TC-PLT01-001-P10 | named error | API | Forbidden: Tenant role on a platform route -> 403 |
| TC-PLT01-001-C01 | contract | contract | C-PLT01-01: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT01-002 - Platform administrator creates a tenant with limits and a first administrator

Type BE | workflow W1 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-002-01 (AC-PLT-05-03) | Given a required field is empty or wrong, when the create call is sent, then the answer is a validation error that names every wrong field, and the tenant is not created. | TC-PLT01-002-J01 (unit), TC-PLT01-002-P01 (API) | Proposed |
| AC-US-PLT01-002-02 (AC-PLT-05-04) | Given a short code already used by another tenant, when the create call is sent, then the answer names that tenant and asks for another code; nothing is created (workflow W1). | TC-PLT01-002-J02 (unit), TC-PLT01-002-P02 (API) | Proposed |
| AC-US-PLT01-002-03 (AC-PLT-05-05) | Given valid values, when the create call is sent, then the tenant is created with the limits entered, the server issues a unique tenant identifier, creates the first administrator and sends the one-time invitation (valid 7 days) to the e-mail entered. | TC-PLT01-002-J03 (unit), TC-PLT01-002-P03 (API) | Proposed |
| AC-US-PLT01-002-04 (AC-PLT-05-10) | Given the starting limits, when they are saved, then they can be changed later on Tenant Limits and Features, and the tenant administrator is warned at 80% of the monthly allowance. | TC-PLT01-002-J04 (unit), TC-PLT01-002-P04 (API) | Proposed |
| AC-US-PLT01-002-05 (AC-PLT-05-11) | Given a View-only Support user, when they send a create call directly, then it is refused (decision P-D7). | TC-PLT01-002-J05 (unit), TC-PLT01-002-P05 (API) | Proposed |
| AC-US-PLT01-002-06 (AC-SEC-PLT-05-01) | Given a user who is not a Platform Super Administrator, when they call create tenant directly on the API, then the server refuses with the standard error and writes an audit entry. | TC-PLT01-002-S01 (security) | Proposed |
| AC-US-PLT01-002-07 (AC-SEC-PLT-05-02) | Given a company name, contact, e-mail, short code, limits, deployment type or region with a wrong type, length, format or range (short code not letters and digits or longer than 8; limits not whole positive numbers; a region not on the list; a region sent for an on-premise tenant), when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-PLT01-002-S02 (security) | Proposed |
| AC-US-PLT01-002-08 (AC-SEC-PLT-05-03) | Given hostile strings (quote, comment, markup) in any field, when they are saved, then they are kept as plain text, no query is altered, and they show as text in the list, on the result page and in the invitation. | TC-PLT01-002-S03 (security) | Proposed |
| AC-US-PLT01-002-09 (AC-SEC-PLT-05-04) | Given Create tenant sent twice (double click, retry, replay), when the second arrives, then it has no second effect: one tenant, one first administrator, one invitation; and when two requests with the same short code arrive together, only one succeeds. | TC-PLT01-002-S04 (security) | Proposed |
| AC-US-PLT01-002-10 (AC-SEC-PLT-05-05) | Given a creation in which a step fails (for example the first administrator cannot be created), when the failure happens, then the tenant and its limits are not left behind half-created and the administrator gets the standard error. | TC-PLT01-002-S05 (security) | Proposed |
| AC-US-PLT01-002-11 (AC-SEC-PLT-05-07) | Given the first administrator's name and e-mail, when they are stored, shown or logged, then they are shown only to platform roles and are masked or left out of logs; the invitation e-mail holds no password or secret. | TC-PLT01-002-S06 (security) | Proposed |
| AC-US-PLT01-002-12 (AC-SEC-PLT-05-10) | Given a tenant is created, when the action is complete, then an entry with who, when, the tenant identifier, the delivery type, the starting limits and the invitation result is written. | TC-PLT01-002-S07 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-002-V01 | short_code: letters and digits, 1 to 8 -> VALIDATION_FAILED naming the field | Proposed |
| TC-PLT01-002-V02 | region: required for cloud_hosted, absent for on_premise -> VALIDATION_FAILED | Proposed |
| TC-PLT01-002-V03 | requests_per_minute, monthly_allowance: whole positive numbers -> VALIDATION_FAILED | Proposed |
| TC-PLT01-002-V04 | first_admin_email: e-mail format, line breaks removed -> VALIDATION_FAILED | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-002-P06 | alternative flow | API | Short code used (also in another letter case, or by an Offboarded tenant): refused and names the other tenant; nothing created. |
| TC-PLT01-002-P07 | alternative flow | API | Create pressed twice, or two administrators send the same short code at once: one tenant, one first administrator, one invitation; only one request succeeds. |
| TC-PLT01-002-P08 | alternative flow | API | A step fails (for example the first administrator cannot be created): the tenant and its limits are not left behind. |
| TC-PLT01-002-P09 | alternative flow | API | On-premise tenant: no region is accepted; what the entry means for delivery is open (Appendix B point 4, TBD-PLT01-04). |
| TC-PLT01-002-P10 | alternative flow | API | The first administrator's e-mail already exists on another tenant: the rule is open (Appendix B point 16, TBD-PLT01-16). |
| TC-PLT01-002-P11 | named error | API | ShortCodeInUseException: Code taken -> 409 naming the other tenant |
| TC-PLT01-002-P12 | named error | API | ValidationError: Wrong field -> 400 naming fields |
| TC-PLT01-002-P13 | named error | API | Forbidden: Not a Super Administrator -> 403 and an audit entry |
| TC-PLT01-002-C01 | contract | contract | C-PLT01-02: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT01-003 - First administrator's invitation is sent and can be sent again

Type BE | workflow W1 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-003-01 (AC-PLT-05-12) | Given the invitation cannot be sent, when the tenant is created, then the result says that the invitation was not sent and Send again is available through C-PLT01-06. This state is not drawn. | TC-PLT01-003-J01 (unit), TC-PLT01-003-P01 (API) | Proposed |
| AC-US-PLT01-003-02 (AC-SEC-PLT-05-06) | Given an invitation link, when it is created, then it is one-time, cannot be guessed, expires after 7 days, can be used only for the invited account, and the Super Administrator never sees a password or link. | TC-PLT01-003-S01 (security) | Proposed |
| AC-US-PLT01-003-03 (AC-SEC-PLT-05-08) | Given the invitation e-mail, when it is sent, then it goes only to the address typed in the form with line breaks removed, a slow or failing mail service ends in a clear result without internal detail, and retries wait longer each time and stop after a stated number. | TC-PLT01-003-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-003-P02 | alternative flow | API | Mail service slow or down: a clear result without internal detail. |
| TC-PLT01-003-P03 | alternative flow | API | The first administrator already accepted: Send again is refused. |
| TC-PLT01-003-P04 | alternative flow | API | A caller who is not a Platform Super Administrator: refused and logged. |
| TC-PLT01-003-P05 | alternative flow | API | The mail relay for on-premise delivery is not contracted (HLD 7.8). |
| TC-PLT01-003-P06 | named error | API | MailUnavailable: Mail failed or slow -> invitation_sent false, standard answer |
| TC-PLT01-003-P07 | named error | API | AlreadyAccepted: Password already set -> 409 |
| TC-PLT01-003-C01 | contract | contract | C-PLT01-06: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT01-004 - Platform administrator suspends and reactivates a tenant with a reason

Type BE | workflow W2 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-004-01 (AC-PLT-04-03) | Given an Active tenant, when the Super Administrator confirms Suspend with a reason, then the status becomes Suspended and no data is deleted; the tenant's keys are refused at once with TENANT_SUSPENDED (checked end to end in US-PLT01-012). | TC-PLT01-004-J01 (unit), TC-PLT01-004-P01 (API) | Proposed |
| AC-US-PLT01-004-02 (AC-PLT-04-05) | Given a Suspended tenant, when the Super Administrator confirms Reactivate with a reason, then the status becomes Active and all employees and data are as they were. | TC-PLT01-004-J02 (unit), TC-PLT01-004-P02 (API) | Proposed |
| AC-US-PLT01-004-03 (AC-PLT-04-06) | Given a Suspend or Reactivate call with an empty reason, when it is sent, then it is refused with a validation error naming the reason and nothing changes. | TC-PLT01-004-J03 (unit), TC-PLT01-004-P03 (API) | Proposed |
| AC-US-PLT01-004-04 (AC-PLT-04-13) | Given a View-only Support user, when they call Suspend or Reactivate directly, then it is refused (decision P-D7). | TC-PLT01-004-J04 (unit), TC-PLT01-004-P04 (API) | Proposed |
| AC-US-PLT01-004-05 (AC-SEC-PLT-04-01) | Given a user who is not a Platform Super Administrator (View-only Support, tenant administrator, tenant viewer, or no session), when they call suspend or reactivate directly on the API, then the server refuses with the standard error and writes an audit entry; hiding the buttons is not the control. | TC-PLT01-004-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-004-V01 | reason: 5 to 500 characters, plain text -> 400 VALIDATION_FAILED naming the field | Proposed |
| TC-PLT01-004-V02 | tenant_id: identifier format -> 404 NOT_FOUND | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-004-P05 | alternative flow | API | Suspend of a tenant that is already Suspended, or reactivate of an Active one: refused, no second record. |
| TC-PLT01-004-P06 | alternative flow | API | Double click or retry: one change, one record. |
| TC-PLT01-004-P07 | alternative flow | API | A caller who is a View-only Support user or a tenant role: refused on the server and logged. |
| TC-PLT01-004-P08 | alternative flow | API | Reason empty: refused and the status is unchanged. |
| TC-PLT01-004-P09 | named error | API | Forbidden: Not a Super Administrator -> 403 and an audit entry |
| TC-PLT01-004-P10 | named error | API | InvalidStatusChangeException: Step not allowed -> 409 |
| TC-PLT01-004-C01 | contract | contract | C-PLT01-03: request and response shape (fields, types, status codes); extra fields refused |
| TC-PLT01-004-C02 | contract | contract | C-PLT01-04: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT01-005 - Platform administrator offboards a tenant after a confirmation

Type BE | workflow W2 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-005-01 (AC-PLT-04-08) | Given a reason and a confirm code equal to the tenant code, when the offboard call is sent, then the face templates and API keys of the tenant are deleted, the status becomes Offboarded, and the tenant's API calls are refused. | TC-PLT01-005-J01 (unit), TC-PLT01-005-P01 (API) | Proposed |
| AC-US-PLT01-005-02 (AC-PLT-04-09) | Given an offboard call whose confirm code does not match, when it is sent, then nothing is deleted and the status does not change (workflow W2). | TC-PLT01-005-J02 (unit), TC-PLT01-005-P02 (API) | Proposed |
| AC-US-PLT01-005-03 (AC-PLT-04-10) | Given an Offboarded tenant, when any status call is sent for it, then it is refused: no Suspend, Reactivate or Offboard is possible. | TC-PLT01-005-J03 (unit), TC-PLT01-005-P03 (API) | Proposed |
| AC-US-PLT01-005-04 (AC-PLT-04-11) | Given offboarding, when it completes, then the usage record of the tenant is kept for 12 months after offboarding (decision P-D5; ABC to confirm, Q-016). | TC-PLT01-005-J04 (unit), TC-PLT01-005-P04 (API) | Proposed |
| AC-US-PLT01-005-05 (AC-SEC-PLT-04-04) | Given an offboard request without a reason or without the matching tenant code, when it reaches the server, then it is refused and nothing is deleted, whatever the screen did. | TC-PLT01-005-S01 (security) | Proposed |
| AC-US-PLT01-005-06 (AC-SEC-PLT-04-05) | Given an offboarding in which one step fails (for example the key deletion), when the failure happens, then every earlier deletion of that action is undone, the status is not changed and the administrator gets the standard error. | TC-PLT01-005-S02 (security) | Proposed |
| AC-US-PLT01-005-07 (AC-SEC-PLT-04-07) | Given an offboarded tenant, when any role calls any route for its templates or keys, then nothing is returned; the face templates and keys no longer exist. | TC-PLT01-005-S03 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-005-V01 | reason: 5 to 500 characters -> 400 VALIDATION_FAILED | Proposed |
| TC-PLT01-005-V02 | confirm_code: equal to the tenant code -> 400 VALIDATION_FAILED, nothing deleted | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-005-P05 | alternative flow | API | Reason missing or code not equal: refused and nothing is deleted, whatever the screen did. |
| TC-PLT01-005-P06 | alternative flow | API | Offboard sent twice: one deletion run, one record. |
| TC-PLT01-005-P07 | alternative flow | API | A deletion fails halfway (for example the keys): all deletions are undone. |
| TC-PLT01-005-P08 | alternative flow | API | Offboard of a Suspended tenant is allowed; of an Offboarded tenant is refused. |
| TC-PLT01-005-P09 | alternative flow | API | What happens to employee records, logs, sites, tenant users and sessions is open (Appendix B point 2, TBD-PLT01-02). |
| TC-PLT01-005-P10 | named error | API | Forbidden: Not a Super Administrator -> 403 |
| TC-PLT01-005-P11 | named error | API | InvalidStatusChangeException: Already Offboarded -> 409 |
| TC-PLT01-005-P12 | named error | API | DeletionFailed: A deletion step failed -> standard error, all undone |
| TC-PLT01-005-C01 | contract | contract | C-PLT01-05: request and response shape (fields, types, status codes); extra fields refused |

## US-PLT01-006 - Every status change follows the allowed steps and is recorded once

Type BE | workflow W2 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-006-01 (AC-PLT-04-12) | Given any status change, when it is saved, then the change is recorded with who made it, when, the reason and the old and new status. | TC-PLT01-006-J01 (unit), TC-PLT01-006-P01 (API) | Proposed |
| AC-US-PLT01-006-02 (AC-SEC-PLT-04-02) | Given a tenant in any status, when a change that is not an allowed step is requested (Active to Suspended, Suspended to Active, Active or Suspended to Offboarded are allowed), then it is refused and the status is unchanged; an Offboarded tenant cannot be changed. | TC-PLT01-006-S01 (security) | Proposed |
| AC-US-PLT01-006-03 (AC-SEC-PLT-04-03) | Given a suspend or offboard sent twice (double click, retry), when the second arrives, then it has no second effect: one status change, one record, one deletion run. | TC-PLT01-006-S02 (security) | Proposed |
| AC-US-PLT01-006-04 (AC-SEC-PLT-04-06) | Given a tenant that was suspended or offboarded, when a call arrives with any of its keys, including a key held in the cache, then it is refused with the suspended reply from the next request on, for every key of the tenant. | TC-PLT01-006-S03 (security) | Proposed |
| AC-US-PLT01-006-05 (AC-SEC-PLT-04-08) | Given a reason with markup, quote characters or a very long text, when it is sent, then over-long or empty values are refused with the standard error, and what is accepted is shown only as text wherever it appears. | TC-PLT01-006-S04 (security) | Proposed |
| AC-US-PLT01-006-06 (AC-SEC-PLT-04-10) | Given a status change, when it happens or is refused, then an entry with who, what, when, the tenant, the old and new status, the reason and the result is written; the entry cannot be changed unseen. | TC-PLT01-006-S05 (security) | Proposed |
| AC-US-PLT01-006-07 (AC-SEC-PLT-04-11) | Given a tenant identifier that does not exist, when an action is sent for it, then the reply is the standard not-found error and no status changes. | TC-PLT01-006-S06 (security) | Proposed |
| AC-US-PLT01-006-08 (AC-SEC-PLT-04-12) | Given any failure of an action, when the server answers, then the body is the standard failure body without stack, query or path. | TC-PLT01-006-S07 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-006-P02 | alternative flow | API | A tenant identifier that does not exist: the standard not-found error; no status changes. |
| TC-PLT01-006-P03 | alternative flow | API | A reason with markup, quotes or a very long text: over-long or empty refused; what is accepted is shown only as text. |
| TC-PLT01-006-P04 | alternative flow | API | Two calls at the same moment: one wins; the other sees the new status and is refused. |
| TC-PLT01-006-P05 | alternative flow | API | A call made at the moment of suspension is refused or completed, never counted twice. |

## US-PLT01-007 - Platform user reads, searches and filters the tenant list

Type FE | workflow W2 | screens PLT-04 · HF-PLT-04-tenant-list-and-status.html#main, PLT-04 · HF-PLT-04-tenant-list-and-status.html#empty-list

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-007-01 (AC-PLT-04-01) | Given tenants exist, when the Super Administrator opens the list, then every tenant is shown with name, code, delivery type, status (Active, Suspended or Offboarded) and last activity. | TC-PLT01-007-E01 (end-to-end), TC-PLT01-007-J01 (unit) | Proposed |
| AC-US-PLT01-007-02 (AC-PLT-04-02) | Given the list, when the administrator types part of a name or code, or picks a status, then only matching tenants are shown; when nothing matches, the page says 'No tenants found' and offers Clear filter. | TC-PLT01-007-E02 (end-to-end), TC-PLT01-007-J02 (unit) | Proposed |
| AC-US-PLT01-007-03 (AC-PLT-04-10) | Given an Offboarded tenant, when the list is read, then it shows 'Data deleted' and offers no Suspend, Reactivate or Offboard for that tenant. | TC-PLT01-007-E03 (end-to-end), TC-PLT01-007-J03 (unit) | Proposed |
| AC-US-PLT01-007-04 (AC-PLT-04-13) | Given a View-only Support user, when they open the list, then they can read it and open Limits; Create tenant, Suspend, Reactivate and Offboard are not shown (decision P-D7). | TC-PLT01-007-E04 (end-to-end), TC-PLT01-007-J04 (unit) | Proposed |
| AC-US-PLT01-007-05 (AC-PLT-04-14) | Given a row, when the administrator chooses Limits, then Tenant Limits and Features opens for that tenant (decision P-D2). | TC-PLT01-007-E05 (end-to-end), TC-PLT01-007-J05 (unit) | Proposed |
| AC-US-PLT01-007-06 (AC-PLT-04-15) | Given the Last activity column, when it is shown, then it holds the time of the tenant's most recent check or sign-in. The meaning is not defined in the FRD. | TC-PLT01-007-E06 (end-to-end), TC-PLT01-007-J06 (unit) | Proposed |
| AC-US-PLT01-007-07 (AC-SEC-PLT-04-08) | Given a tenant name or reason that holds markup or quote characters, when it is shown anywhere on the page, then it is shown as text and nothing runs. | TC-PLT01-007-S01 (security) | Proposed |
| AC-US-PLT01-007-08 (AC-SEC-PLT-04-09) | Given a search text with quote, comment or markup characters, when it is typed, then it is sent as plain text and the list shows only matching tenants or 'No tenants found'. | TC-PLT01-007-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-007-E07 | alternative flow | end-to-end | List call fails: the standard error banner; the filter keeps its values. |
| TC-PLT01-007-E08 | alternative flow | end-to-end | No tenant exists at all: 'No tenants yet' with Create tenant is suggested (Appendix B point 13, TBD-PLT01-13). |
| TC-PLT01-007-E09 | alternative flow | end-to-end | A tenant name with markup is shown as text. |
| TC-PLT01-007-E10 | alternative flow | end-to-end | Network error: banner. |
| TC-PLT01-007-E11 | named error | end-to-end | FORBIDDEN: Tenant role -> Standard message, no list |
| TC-PLT01-007-E12 | named error | end-to-end | VALIDATION_FAILED: Bad status or text -> Standard message |

## US-PLT01-008 - Platform administrator suspends or reactivates a tenant in a reason dialog

Type FE | workflow W2 | screens PLT-04 · HF-PLT-04-tenant-list-and-status.html#suspend-dialog, PLT-04 · HF-PLT-04-tenant-list-and-status.html#main

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-008-01 (AC-PLT-04-03) | Given an Active tenant, when the Super Administrator chooses Suspend, gives a reason and confirms, then the status becomes Suspended and the row shows it; the dialog said that its API calls stop at once and nothing is deleted. | TC-PLT01-008-E01 (end-to-end), TC-PLT01-008-J01 (unit) | Proposed |
| AC-US-PLT01-008-02 (AC-PLT-04-05) | Given a Suspended tenant, when the Super Administrator chooses Reactivate, gives a reason and confirms, then the status becomes Active. | TC-PLT01-008-E02 (end-to-end), TC-PLT01-008-J02 (unit) | Proposed |
| AC-US-PLT01-008-03 (AC-PLT-04-06) | Given any Suspend, Reactivate or Offboard dialog, when the reason is empty and the action is confirmed, then the dialog stays open, marks the reason as required and nothing changes. | TC-PLT01-008-E03 (end-to-end), TC-PLT01-008-J03 (unit) | Proposed |
| AC-US-PLT01-008-04 (AC-SEC-PLT-04-03) | Given a suspend sent twice (double click, retry), when the second click arrives, then the dialog sends only one request, so there is one status change and one record. | TC-PLT01-008-S01 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-008-V01 | Reason: not empty; 5 to 500 characters (suggested) -> Marked as required | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-008-E04 | alternative flow | end-to-end | Server refuses (403, 409): the dialog shows the standard message and the row is reloaded. |
| TC-PLT01-008-E05 | alternative flow | end-to-end | Another administrator already changed the tenant: the 409 message and a reload. |
| TC-PLT01-008-E06 | alternative flow | end-to-end | Reason with markup is sent and shown as text. |
| TC-PLT01-008-E07 | alternative flow | end-to-end | A session that ended while the dialog was open: the person is sent to sign-in. |
| TC-PLT01-008-E08 | named error | end-to-end | FORBIDDEN: Role not allowed -> Standard message |
| TC-PLT01-008-E09 | named error | end-to-end | INVALID_STATUS_CHANGE: Already changed -> Message and reload |
| TC-PLT01-008-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Suspend tenant" (HF-PLT-04-tenant-list-and-status.html) |
| TC-PLT01-008-K02 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Reactivate tenant" (HF-PLT-04-tenant-list-and-status.html) |

## US-PLT01-009 - Platform administrator offboards a tenant by typing the tenant code

Type FE | workflow W2 | screens PLT-04 · HF-PLT-04-tenant-list-and-status.html#offboard-confirmation

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-009-01 (AC-PLT-04-07) | Given the Offboard dialog, when it opens, then it says the action cannot be undone, that face templates and API keys are deleted and that the usage record is kept for the agreed period, and it asks for the reason and for the tenant code to be typed. | TC-PLT01-009-E01 (end-to-end), TC-PLT01-009-J01 (unit) | Proposed |
| AC-US-PLT01-009-02 (AC-PLT-04-08) | Given the Offboard dialog, when the reason is given and the typed code equals the tenant code and the administrator confirms, then the row shows 'Data deleted' and offers no action. | TC-PLT01-009-E02 (end-to-end), TC-PLT01-009-J02 (unit) | Proposed |
| AC-US-PLT01-009-03 (AC-PLT-04-09) | Given the Offboard dialog, when it is cancelled or the typed code does not match, then nothing is deleted and the status does not change (workflow W2). | TC-PLT01-009-E03 (end-to-end), TC-PLT01-009-J03 (unit) | Proposed |
| AC-US-PLT01-009-04 (AC-SEC-PLT-04-04) | Given the Offboard dialog, when the reason is empty or the typed code does not equal the tenant code, then the confirm button stays off and, if a call is sent anyway, the server's refusal is shown and nothing is deleted. | TC-PLT01-009-S01 (security) | Proposed |
| AC-US-PLT01-009-05 (AC-SEC-PLT-04-05) | Given an offboarding in which one step fails, when the failure happens, then the dialog shows the standard error, the status is not changed and the row shows no 'Data deleted'. | TC-PLT01-009-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-009-V01 | Reason: not empty -> Marked as required | Proposed |
| TC-PLT01-009-V02 | Type the tenant code to confirm: equal to the tenant code -> Confirm stays off | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-009-E04 | alternative flow | end-to-end | Server refuses or a deletion step failed: the standard error is shown and the row stays as it was. |
| TC-PLT01-009-E05 | alternative flow | end-to-end | Offboard is clicked twice: one request. |
| TC-PLT01-009-E06 | alternative flow | end-to-end | Session ended: the person is sent to sign-in. |
| TC-PLT01-009-E07 | named error | end-to-end | VALIDATION_FAILED: Reason or code wrong -> Server message shown, nothing deleted |
| TC-PLT01-009-E08 | named error | end-to-end | standard failure body: Deletion step failed -> Standard error, all undone |
| TC-PLT01-009-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Offboard tenant" (HF-PLT-04-tenant-list-and-status.html) |

## US-PLT01-010 - Platform administrator fills in the Create Tenant form

Type FE | workflow W1 | screens PLT-05 · HF-PLT-05-create-tenant.html#main, PLT-05 · HF-PLT-05-create-tenant.html#validation-errors, PLT-05 · HF-PLT-05-create-tenant.html#duplicate-short-code

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-010-01 (AC-PLT-05-01) | Given the Create Tenant form, when it opens, then it asks for company name, short code (letters and digits, up to 8), primary contact, deployment type (Cloud-hosted or On-premise), region, requests per minute per key, monthly check allowance, and the first administrator's name and e-mail. | TC-PLT01-010-E01 (end-to-end), TC-PLT01-010-J01 (unit) | Proposed |
| AC-US-PLT01-010-02 (AC-PLT-05-02) | Given the deployment type, when Cloud-hosted is chosen, then the region is required and offers India (Mumbai); when On-premise is chosen, the region is disabled and not required (decision P-D3). | TC-PLT01-010-E02 (end-to-end), TC-PLT01-010-J02 (unit) | Proposed |
| AC-US-PLT01-010-03 (AC-PLT-05-03) | Given a required field is empty or wrong, when Create tenant is pressed, then the page says 'Please correct the highlighted fields', marks each field with its message, and the tenant is not created. | TC-PLT01-010-E03 (end-to-end), TC-PLT01-010-J03 (unit) | Proposed |
| AC-US-PLT01-010-04 (AC-PLT-05-04) | Given a short code already used by another tenant, when Create tenant is pressed, then the page says the code is already used by that tenant and asks for another; nothing is created (workflow W1). | TC-PLT01-010-E04 (end-to-end), TC-PLT01-010-J04 (unit) | Proposed |
| AC-US-PLT01-010-05 (AC-PLT-05-10) | Given the starting limits, when they are saved, then they can be changed later on Tenant Limits and Features, and the form says that the tenant administrator is warned at 80% of the monthly allowance. | TC-PLT01-010-E05 (end-to-end), TC-PLT01-010-J05 (unit) | Proposed |
| AC-US-PLT01-010-06 (AC-PLT-05-11) | Given a View-only Support user, when they look for Create Tenant, then the menu item and the button are not shown (decision P-D7). | TC-PLT01-010-E06 (end-to-end), TC-PLT01-010-J06 (unit) | Proposed |
| AC-US-PLT01-010-07 (AC-SEC-PLT-05-02) | Given a field with a wrong type, length, format or range, when it is sent, then the page shows the server's message named for that field and nothing is saved. | TC-PLT01-010-S01 (security) | Proposed |
| AC-US-PLT01-010-08 (AC-SEC-PLT-05-03) | Given hostile strings (quote, comment, markup) in any field, when they are typed and saved, then they are sent as plain text and show as text in the list, on the result page and in the invitation. | TC-PLT01-010-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT01-010-V01 | Company name: not empty -> Enter the company name. | Proposed |
| TC-PLT01-010-V02 | Short code: not empty, letters and digits, up to 8 -> Enter a short code. | Proposed |
| TC-PLT01-010-V03 | First administrator, name: not empty -> Enter the administrator name. | Proposed |
| TC-PLT01-010-V04 | First administrator, e-mail: valid e-mail -> Enter a valid e-mail address. | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-010-E07 | alternative flow | end-to-end | Server refusal for a field the page did not catch: the server's field message is shown. |
| TC-PLT01-010-E08 | alternative flow | end-to-end | Create pressed twice: the button is disabled while the call runs; one request. |
| TC-PLT01-010-E09 | alternative flow | end-to-end | A View-only Support user: the menu item and button are not shown, and a direct address shows no form (the server refuses the call). |
| TC-PLT01-010-E10 | alternative flow | end-to-end | Markup typed in a field stays plain text everywhere. |
| TC-PLT01-010-E11 | alternative flow | end-to-end | Session ended: sign-in. |
| TC-PLT01-010-E12 | named error | end-to-end | SHORT_CODE_IN_USE: Code taken -> 'The short code ... is already used by <tenant>. Choose another.' |
| TC-PLT01-010-E13 | named error | end-to-end | VALIDATION_FAILED: Wrong field -> Highlighted fields with the server's messages |
| TC-PLT01-010-E14 | named error | end-to-end | FORBIDDEN: Not a Super Administrator -> Standard message |

## US-PLT01-011 - Platform administrator sees the Tenant created result and can send the invitation again

Type FE | workflow W1 | screens PLT-05 · HF-PLT-05-create-tenant.html#tenant-created

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-011-01 (AC-PLT-05-06) | Given a tenant was created, when the result page opens, then it shows the identifier, the delivery and region, the e-mail the invitation went to and its validity, the three next steps, and offers Review limits and Back to Tenant List. | TC-PLT01-011-E01 (end-to-end), TC-PLT01-011-J01 (unit) | Proposed |
| AC-US-PLT01-011-02 (AC-PLT-05-12) | Given the invitation cannot be sent, when the tenant is created, then the result page says that the invitation was not sent and offers Send again. This state is not drawn. | TC-PLT01-011-E02 (end-to-end), TC-PLT01-011-J02 (unit) | Proposed |
| AC-US-PLT01-011-03 (AC-SEC-PLT-05-07) | Given the first administrator's name and e-mail, when they are shown, then they appear only on this platform page as text, and the page holds no password, link or secret. | TC-PLT01-011-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-011-E03 | alternative flow | end-to-end | Send again fails: the clear result without internal detail. |
| TC-PLT01-011-E04 | alternative flow | end-to-end | The page is reloaded: the identifier is read again from the list, not from the address. |
| TC-PLT01-011-E05 | alternative flow | end-to-end | The e-mail of the first administrator is shown as text, only to platform roles. |
| TC-PLT01-011-E06 | named error | end-to-end | SERVICE_UNAVAILABLE: Mail down on Send again -> Clear result without internal detail |

## US-PLT01-012 - A suspended or offboarded tenant's device calls are refused at once

Type INT | workflow W2 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-012-01 (AC-PLT-04-03) | Given an Active tenant, when the Super Administrator suspends it, then an API call with a key of that tenant is refused at once with TENANT_SUSPENDED and no data is deleted. | TC-PLT01-012-E01 (end-to-end), TC-PLT01-012-P01 (API) | Proposed |
| AC-US-PLT01-012-02 (AC-PLT-04-05) | Given a Suspended tenant, when it is reactivated, then API calls are allowed again and all employees and data are as they were. | TC-PLT01-012-E02 (end-to-end), TC-PLT01-012-P02 (API) | Proposed |
| AC-US-PLT01-012-03 (AC-PLT-04-08) | Given a completed offboarding, when a call arrives with a key of the tenant, then it is refused and the tenant's face templates and API keys no longer exist. | TC-PLT01-012-E03 (end-to-end), TC-PLT01-012-P03 (API) | Proposed |
| AC-US-PLT01-012-04 (AC-SEC-PLT-04-06) | Given a tenant that was suspended or offboarded, when a call arrives with any of its keys, including a key held in the cache, then it is refused with the suspended reply from the next request on, for every key of the tenant. | TC-PLT01-012-S01 (security) | Proposed |
| AC-US-PLT01-012-05 (AC-SEC-PLT-04-07) | Given an offboarded tenant, when any role calls any route for its templates or keys, then nothing is returned; the face templates and keys no longer exist. | TC-PLT01-012-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-012-P04 | alternative flow | API | EPIC-API-05 has not fixed the reply: the assumed reply TENANT_SUSPENDED of Annex D.5 is used. |
| TC-PLT01-012-P05 | alternative flow | API | A call made at the moment of suspension is refused or completed, never counted twice. |
| TC-PLT01-012-P06 | alternative flow | API | The key cache is not cleared on a change: the test fails the build. |

### Journey W2 added by S22 (TC-PLT01-012-E04)

Case TC-PLT01-012-E04 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 7 steps | Proposed

**Journey W2 - Suspend or offboard a tenant.** Trigger: A contract is paused or ends. Precondition: Tenant exists. Outcome: Tenant suspended (data kept) or offboarded (data deleted).

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | ACC-P1 Asha Rao (Platform Super Administrator) | Chooses Suspend or Offboard and gives the reason (person acts) | Tenant List and Status | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 2 | the FDAPI platform | Offboard (final)? (decision) | - | both branches are walked (see the alternative paths) Yes: go to step 3; No: go to step 4 |
| 3 | the FDAPI platform | Deletes face records and keys after confirmation (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 4 | the FDAPI platform | Suspends the tenant; API calls refused, data kept (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 5 | the FDAPI platform | Records who, when and why (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 6 | the FDAPI platform | Tenant status updated (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: Offboarding is not confirmed - nothing is deleted.

Check in the other module after the last step (dependency rows): writes M3 · M4 deleted; writes M1 status; writes T3.

{blue}Negative steps (suggested, role by role): ACC-T1 (Tenant Administrator) calls the first platform step: refused.{/blue}

Data: DS-01, DS-02, DS-04 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


### Journey IBW4 added by S22 (TC-PLT01-012-E05)

Case TC-PLT01-012-E05 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 5 steps | Proposed

**Journey IBW4 - A contract is paused, then ends.** Trigger: The contract is paused, then ends. Precondition: Tenant exists. Outcome: The tenant is offboarded and its data deleted.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | ACC-P1 Asha Rao (Platform Super Administrator) | Suspends the tenant (person acts) | Runs journey W2 (its steps are walked in that journey) | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 2 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Reviews the logs and usage before the end (person acts) | Runs journey W10 (its steps are walked in that journey) | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 3 | ACC-P1 Asha Rao (Platform Super Administrator) | Offboards the tenant after confirmation (person acts) | Runs journey W2 (its steps are walked in that journey) | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 4 | the FDAPI platform | Face records and keys deleted (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: The contract resumes - the tenant is reactivated instead of offboarded.

{blue}Negative steps (suggested, role by role): ACC-T1 (Tenant Administrator) calls the first platform step: refused.{/blue}

Data: DS-01, DS-02, DS-04 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


## US-PLT01-013 - Suspended tenant's administrators read but cannot change; first administrator completes the invitation

Type INT | workflow W1 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-013-01 (AC-PLT-04-04) | Given a Suspended tenant, when the administrators of that tenant sign in, then they can sign in, see a Suspended banner and read everything, and nothing can be changed (decision P-D4). | TC-PLT01-013-E01 (end-to-end), TC-PLT01-013-P01 (API) | Proposed |
| AC-US-PLT01-013-02 (AC-PLT-05-07) | Given the invitation, when the first administrator opens it, then they set a password and register the second factor (EPIC-LGN-01) and then reach the tenant console of their own tenant. | TC-PLT01-013-E02 (end-to-end), TC-PLT01-013-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-013-P03 | alternative flow | API | The write-refusal rule is not yet in EPIC-SEC-01 (Appendix B point 9, TBD-PLT01-09): the check runs on the tenant routes that exist. |
| TC-PLT01-013-P04 | alternative flow | API | The invitation was not sent: the first administrator cannot start until Send again (US-PLT01-003). |

### Journey W1 added by S22 (TC-PLT01-013-E03)

Case TC-PLT01-013-E03 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 6 steps | Proposed

**Journey W1 - Onboard a new tenant.** Trigger: A customer agreement is signed. Precondition: Platform administrator is signed in with the second factor. Outcome: Tenant created and first administrator invited.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | ACC-P1 Asha Rao (Platform Super Administrator) | Enters company, contact, deployment type and region (person acts) | Create Tenant | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 2 | the FDAPI platform | Creates the tenant and issues its identifier (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 3 | ACC-P1 Asha Rao (Platform Super Administrator) | Sets starting request limit and monthly allowance (person acts) | Create Tenant | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 4 | the FDAPI platform | Sends the first administrator a one-time invitation (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 5 | the FDAPI platform | First administrator can sign in and set up the tenant (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: The company short code is already used - the system asks for another.

Check in the other module after the last step (dependency rows): writes M1 tenant; writes M2 limits.

{blue}Negative steps (suggested, role by role): ACC-T1 (Tenant Administrator) calls the first platform step: refused.{/blue}

Data: DS-01, DS-02 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


### Journey IBW1 added by S22 (TC-PLT01-013-E04)

Case TC-PLT01-013-E04 | kind journey | layer end-to-end (Playwright for screens, pytest with httpx for API-only journeys, DR-19) | 7 steps | Proposed

**Journey IBW1 - A new customer goes live and records its first attendance.** Trigger: A new customer agreement is signed. Precondition: The terminal is connected (OI-002). Outcome: The first entry is recorded in ABC's attendance system.

| No. | Role and demo account | Step | Screen or action | Check |
|---|---|---|---|---|
| 1 | ACC-P1 Asha Rao (Platform Super Administrator) | Onboards the tenant (person acts) | Runs journey W1 (its steps are walked in that journey) | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 2 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Sets up sites and the API key (person acts) | Runs journey W3 (its steps are walked in that journey) | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 3 | ACC-T1 Meena Iyer (Tenant Administrator, ABC01) | Uploads the employee photos (person acts) | Runs journey W4 (its steps are walked in that journey) | screen opens in the state the step needs; the entry is accepted or refused as the story says |
| 4 | Biometric terminal (A5) | Terminal sends the first check (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 5 | the FDAPI platform | Identifies the person and replies (system acts) | - | result visible on the next screen, in the check log or in the audit log |
| 6 | Biometric terminal (A5) | Result passed to the attendance system (end) | - | outcome of the journey holds |

Alternative paths walked as extra steps of the same journey: A refused photo is retaken (W4).

{blue}Negative steps (suggested, role by role): ACC-T1 (Tenant Administrator) calls the first platform step: refused.{/blue}

Data: DS-01, DS-02, DS-04, DS-05, DS-06 of `create-test-data` (seeded fresh before the journey; no clean-up needed). Roles are the test accounts of DS-01 and DS-03. Screenshots and video are kept for browser journeys; an API journey keeps the request and reply log. A journey that cannot run in an environment is a named skip with QA lead as owner, never a silent pass.


## US-PLT01-014 - Tenant separation test pack for a newly created tenant

Type INT | workflow W1 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT01-014-01 (AC-PLT-05-08) | Given two tenants A and B, when the first administrator of B uses the console or when a request with a key of B names tenant A in its body, then only B's data is seen or used; A's employees, templates, logs and keys are not reachable. | TC-PLT01-014-E01 (end-to-end), TC-PLT01-014-P01 (API) | Proposed |
| AC-US-PLT01-014-02 (AC-SEC-PLT-05-09) | Given a user of tenant B, when they call any route with the identifier of tenant A, change an identifier in a request, or name tenant A in a body, then nothing of A is returned or changed and the attempt is logged; the tenant is taken from the credential only. | TC-PLT01-014-S01 (security) | Proposed |
| AC-US-PLT01-014-03 (AC-SEC-PLT-05-11) | Given the tenant identifier shown on the result page, when someone knows it, then it gives no access: access still needs a key or a signed-in user of that tenant. | TC-PLT01-014-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT01-014-P02 | alternative flow | API | A route that takes a tenant from the body is found: the build fails. |

### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-PLT01-014-S03 | A06: N/A |  | `@owasp A06   (N/A)` |
| TC-PLT01-014-S04 | A08: N/A |  | `@owasp A08   (N/A)` |

#### Abuse cases for the routes of this epic

Routes: C-PLT01-01 GET /admin/v1/tenants; C-PLT01-02 POST /admin/v1/tenants; C-PLT01-03 POST /admin/v1/tenants/{tenant_id}/suspend; C-PLT01-04 POST /admin/v1/tenants/{tenant_id}/reactivate; C-PLT01-05 POST /admin/v1/tenants/{tenant_id}/offboard; C-PLT01-06 POST /admin/v1/tenants/{tenant_id}/invitation/resend

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-PLT01-014-S05 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-PLT01-014-S06 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-PLT01-014-S07 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-PLT01-014-S08 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-PLT01-014-S09 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-PLT01-014-S10 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-PLT01-014-S11 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Only a Platform Super Administrator may create, suspend, reactivate or offboard; any other caller is refused on the server and the refusal is written to the audit log | AC-SEC-PLT-05-01 | TC-PLT01-002-S01 | `@owasp A01 AC-SEC-PLT-05-01  (Only a Platform Super Administrator may create, su)` |
| A01 | The same guard on suspend and reactivate; hiding the buttons is not the control | AC-SEC-PLT-04-01 | TC-PLT01-004-S01 | `@owasp A01 AC-SEC-PLT-04-01  (The same guard on suspend and reactivate; hiding t)` |
| A01 | A suspended or offboarded tenant's keys are refused from the next request, including a cached key, because the cache is cleared on every status change | AC-SEC-PLT-04-06 | TC-PLT01-006-S03, TC-PLT01-012-S01 | `@owasp A01 AC-SEC-PLT-04-06  (A suspended or offboarded tenant's keys are refuse)` |
| A01 | An unknown tenant identifier gives the standard not-found and changes nothing | AC-SEC-PLT-04-11 | TC-PLT01-006-S06 | `@owasp A01 AC-SEC-PLT-04-11  (An unknown tenant identifier gives the standard no)` |
| A01 | A user of tenant B cannot read or change anything of tenant A by path, body or changed identifier; the attempt is logged; the tenant comes from the credential only | AC-SEC-PLT-05-09 | TC-PLT01-014-S01 | `@owasp A01 AC-SEC-PLT-05-09  (A user of tenant B cannot read or change anything )` |
| A01 | Knowing a tenant identifier gives no access; a key or a signed-in user of that tenant is still needed | AC-SEC-PLT-05-11 | TC-PLT01-014-S02 | `@owasp A01 AC-SEC-PLT-05-11  (Knowing a tenant identifier gives no access; a key)` |
| A02 | The first administrator's name and e-mail are shown only on the platform pages, masked or left out of logs, and the invitation holds no password | AC-SEC-PLT-05-07 | TC-PLT01-002-S06, TC-PLT01-011-S01 | `@owasp A02 AC-SEC-PLT-05-07  (The first administrator's name and e-mail are show)` |
| A02 | The page shows the administrator's e-mail as text only on the result page and holds no password, link or secret | AC-SEC-PLT-05-07 | TC-PLT01-002-S06, TC-PLT01-011-S01 | `@owasp A02 AC-SEC-PLT-05-07  (The page shows the administrator's e-mail as text )` |
| A02 | The Super Administrator never sees the invitation link; the account side keeps only its hash | AC-SEC-PLT-05-06 | TC-PLT01-003-S01 | `@owasp A02 AC-SEC-PLT-05-06  (The Super Administrator never sees the invitation )` |
| A02 | After offboarding the face templates and API keys no longer exist; no role can read them | AC-SEC-PLT-04-07 | TC-PLT01-005-S03, TC-PLT01-012-S02 | `@owasp A02 AC-SEC-PLT-04-07  (After offboarding the face templates and API keys )` |
| A03 | Search text and status are checked; search text is plain text and bound as a parameter | AC-SEC-PLT-04-09 | TC-PLT01-001-S01, TC-PLT01-007-S02 | `@owasp A03 AC-SEC-PLT-04-09  (Search text and status are checked; search text is)` |
| A03 | The search box sends plain text and the table shows tenant names as text | AC-SEC-PLT-04-08 | TC-PLT01-006-S04, TC-PLT01-007-S01 | `@owasp A03 AC-SEC-PLT-04-08  (The search box sends plain text and the table show)` |
| A03 | Every field of create tenant is checked for type, length, format and range; all wrong fields are named; nothing is saved | AC-SEC-PLT-05-02 | TC-PLT01-002-S02, TC-PLT01-010-S01 | `@owasp A03 AC-SEC-PLT-05-02  (Every field of create tenant is checked for type, )` |
| A03 | Hostile strings are kept as plain text and no query is altered | AC-SEC-PLT-05-03 | TC-PLT01-002-S03, TC-PLT01-010-S02 | `@owasp A03 AC-SEC-PLT-05-03  (Hostile strings are kept as plain text and no quer)` |
| A03 | The form checks the same rules before sending and shows the server's field messages | AC-SEC-PLT-05-02 | TC-PLT01-002-S02, TC-PLT01-010-S01 | `@owasp A03 AC-SEC-PLT-05-02  (The form checks the same rules before sending and )` |
| A03 | Hostile text typed in the form is sent as plain text and shown as text in the list, the result page and the invitation | AC-SEC-PLT-05-03 | TC-PLT01-002-S03, TC-PLT01-010-S02 | `@owasp A03 AC-SEC-PLT-05-03  (Hostile text typed in the form is sent as plain te)` |
| A03 | A reason with markup, quotes or a very long text is refused when empty or over-long and is shown only as text | AC-SEC-PLT-04-08 | TC-PLT01-006-S04, TC-PLT01-007-S01 | `@owasp A03 AC-SEC-PLT-04-08  (A reason with markup, quotes or a very long text i)` |
| A03 | Line breaks are removed from the administrator e-mail before it is used in a header, subject or log line | AC-SEC-PLT-05-08 | TC-PLT01-003-S02 | `@owasp A03 AC-SEC-PLT-05-08  (Line breaks are removed from the administrator e-m)` |
| A04 | A repeated create, suspend or offboard has no second effect: one tenant, one status change, one record, one deletion run | AC-SEC-PLT-05-04 | TC-PLT01-002-S04 | `@owasp A04 AC-SEC-PLT-05-04  (A repeated create, suspend or offboard has no seco)` |
| A04 | Two creates with the same short code arrive together and only one succeeds, because of a unique case-insensitive index | AC-SEC-PLT-05-04 | TC-PLT01-002-S04 | `@owasp A04 AC-SEC-PLT-05-04  (Two creates with the same short code arrive togeth)` |
| A04 | Tenant, limits and first administrator are saved in one unit of work; a failed step leaves nothing behind | AC-SEC-PLT-05-05 | TC-PLT01-002-S05 | `@owasp A04 AC-SEC-PLT-05-05  (Tenant, limits and first administrator are saved i)` |
| A04 | Only the three allowed status steps are possible; an Offboarded tenant cannot be changed | AC-SEC-PLT-04-02 | TC-PLT01-006-S01 | `@owasp A04 AC-SEC-PLT-04-02  (Only the three allowed status steps are possible; )` |
| A04 | A suspend or offboard sent twice is one change and one record; the dialog also sends one request | AC-SEC-PLT-04-03 | TC-PLT01-006-S02, TC-PLT01-008-S01 | `@owasp A04 AC-SEC-PLT-04-03  (A suspend or offboard sent twice is one change and)` |
| A04 | The suspend dialog disables Confirm while the call runs | AC-SEC-PLT-04-03 | TC-PLT01-006-S02, TC-PLT01-008-S01 | `@owasp A04 AC-SEC-PLT-04-03  (The suspend dialog disables Confirm while the call)` |
| A04 | Offboarding needs a reason and the typed tenant code, checked on the server | AC-SEC-PLT-04-04 | TC-PLT01-005-S01, TC-PLT01-009-S01 | `@owasp A04 AC-SEC-PLT-04-04  (Offboarding needs a reason and the typed tenant co)` |
| A04 | The dialog keeps the confirm button off until reason and code are right | AC-SEC-PLT-04-04 | TC-PLT01-005-S01, TC-PLT01-009-S01 | `@owasp A04 AC-SEC-PLT-04-04  (The dialog keeps the confirm button off until reas)` |
| A04 | A failed deletion undoes every earlier deletion of the action and leaves the status unchanged | AC-SEC-PLT-04-05 | TC-PLT01-005-S02, TC-PLT01-009-S02 | `@owasp A04 AC-SEC-PLT-04-05  (A failed deletion undoes every earlier deletion of)` |
| A04 | The dialog shows the standard error and no Data deleted mark when a step fails | AC-SEC-PLT-04-05 | TC-PLT01-005-S02, TC-PLT01-009-S02 | `@owasp A04 AC-SEC-PLT-04-05  (The dialog shows the standard error and no Data de)` |
| A05 | Every failure is the standard failure body without stack, query or path | AC-SEC-PLT-04-12 | TC-PLT01-006-S07 | `@owasp A05 AC-SEC-PLT-04-12  (Every failure is the standard failure body without)` |
| A05 | A slow or failing mail service ends in a clear result without internal detail | AC-SEC-PLT-05-08 | TC-PLT01-003-S02 | `@owasp A05 AC-SEC-PLT-05-08  (A slow or failing mail service ends in a clear res)` |
| A06 | N/A |  | TC-PLT01-014-S03 | `@owasp A06   (N/A)` |
| A07 | The invitation link is one-time, cannot be guessed, expires after 7 days, works for the invited account only, and a newer link cancels the older one | AC-SEC-PLT-05-06 | TC-PLT01-003-S01 | `@owasp A07 AC-SEC-PLT-05-06  (The invitation link is one-time, cannot be guessed)` |
| A08 | N/A |  | TC-PLT01-014-S04 | `@owasp A08   (N/A)` |
| A09 | Creation is recorded with who, when, tenant, delivery type, starting limits and invitation result | AC-SEC-PLT-05-10 | TC-PLT01-002-S07 | `@owasp A09 AC-SEC-PLT-05-10  (Creation is recorded with who, when, tenant, deliv)` |
| A09 | Every status change or refusal is recorded with who, what, when, tenant, old and new status, reason and result; the entry cannot be changed unseen | AC-SEC-PLT-04-10 | TC-PLT01-006-S05 | `@owasp A09 AC-SEC-PLT-04-10  (Every status change or refusal is recorded with wh)` |
| A10 | The invitation e-mail goes only to the address held on the account, with a time limit and a limited number of retries | AC-SEC-PLT-05-08 | TC-PLT01-003-S02 | `@owasp A10 AC-SEC-PLT-05-08  (The invitation e-mail goes only to the address hel)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| US-PLT01-008 | Suspend tenant (HF-PLT-04-tenant-list-and-status.html) | TC-PLT01-008-K01 |
| US-PLT01-008 | Reactivate tenant (HF-PLT-04-tenant-list-and-status.html) | TC-PLT01-008-K02 |
| US-PLT01-009 | Offboard tenant (HF-PLT-04-tenant-list-and-status.html) | TC-PLT01-009-K01 |

