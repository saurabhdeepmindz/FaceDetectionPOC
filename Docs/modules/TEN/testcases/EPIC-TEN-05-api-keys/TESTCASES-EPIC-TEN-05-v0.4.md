# Test cases - EPIC-TEN-05 EPIC-TEN-05 user stories (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 14 |
| Acceptance criteria | 71 |
| Criteria with at least one proposed case | 71 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 199 |
| of which not tied to one criterion | 14 |
| of which proposed validation cases | 4 |
| Functional cases added by S21: error and edge | 63 |
| Functional cases added by S21: contract | 1 |
| Functional cases added by S21: keyboard | 3 |
| Journeys added by S22 (one per workflow) | 0 |
| Security cases added by S23: control 4, abuse 7, sweep 0, status matrix 0 | 11 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-TEN05-001 - List the tenant's API keys (server)

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-001-AC01 (AC-TEN-12-01) | Given a Tenant Admin or Viewer calls the list, when it is answered, then it holds the tenant's keys with key prefix, name, requests-per-minute limit, state and last used; the full secret and the hash are never in the reply. | TC-TEN05-001-J01 (unit), TC-TEN05-001-P01 (API) | Proposed |
| TEN05-001-AC02 (AC-TEN-12-06) | Given a key was created, when the list is read later, then only the key prefix is returned for it. | TC-TEN05-001-J02 (unit), TC-TEN05-001-P02 (API) | Proposed |
| TEN05-001-AC03 (AC-SEC-TEN-12-02) | Given a signed-in user of tenant A, when they send the identifier or prefix of a key of tenant B in a list or revoke call, then nothing of tenant B is returned or changed. | TC-TEN05-001-S01 (security) | Proposed |
| TEN05-001-AC04 (AC-SEC-TEN-12-04) | Given a call with no valid sign-in or key, when it lists, creates or revokes keys, then it is refused with the standard error; the answer is the same for an unknown, a revoked and a wrong key. | TC-TEN05-001-S02 (security) | Proposed |
| TEN05-001-AC05 (AC-SEC-TEN-12-15) | Given a platform user (Platform Super Admin 10001 or Platform Support 10002), when they call a tenant's key list, create or revoke through the tenant routes, then it is refused (not stated, Appendix B). | TC-TEN05-001-S03 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-001-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-001-P03 | alternative flow | API | No session or expired session: UNAUTHORIZED, nothing returned. |
| TC-TEN05-001-P04 | alternative flow | API | A platform user (10001, 10002): FORBIDDEN until a decision gives a right (Appendix B point B-06). |
| TC-TEN05-001-P05 | alternative flow | API | A key id or prefix of another tenant is sent as a filter: not accepted; nothing of tenant B is returned. |
| TC-TEN05-001-P06 | named error | API | UNAUTHORIZED: No valid session -> Standard error body, nothing returned |
| TC-TEN05-001-P07 | named error | API | FORBIDDEN: Platform user -> Standard error body; refusal logged |

## US-TEN05-002 - Create an API key and return the secret once (server)

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-002-AC01 (AC-TEN-12-03) | Given a limit above the one set for the tenant, or a name that is empty, when a create is sent, then the server refuses it, names the field and creates no key. | TC-TEN05-002-J01 (unit), TC-TEN05-002-P01 (API) | Proposed |
| TEN05-002-AC02 (AC-TEN-12-04) | Given a valid name and limit, when the create is sent, then a key is created and the reply carries the full secret once, with the key prefix. | TC-TEN05-002-J02 (unit), TC-TEN05-002-P02 (API) | Proposed |
| TEN05-002-AC03 (AC-TEN-12-07) | Given the secret was lost, when anyone asks for it again, then no call returns it; the only way forward is to revoke the key and create a new one. | TC-TEN05-002-J03 (unit), TC-TEN05-002-P03 (API) | Proposed |
| TEN05-002-AC04 (AC-TEN-12-16) | Given a name already used by another key of the tenant or with unusual characters, when it is sent, then it is refused with VALIDATION_ERROR (suggested rule: 3 to 60 characters, unique in the tenant, B-04) until the owner decides. | TC-TEN05-002-J04 (unit), TC-TEN05-002-P04 (API) | Proposed |
| TEN05-002-AC05 (AC-SEC-TEN-12-01) | Given a Viewer (20002), when they call create directly on the API (the button is hidden), then the server refuses with the standard error, no key is made, and a security-log entry is written. | TC-TEN05-002-S01 (security) | Proposed |
| TEN05-002-AC06 (AC-SEC-TEN-12-05) | Given a key was created, when the stored value is read from the database, then it is only the hash of the full key (not the secret), and the full secret is in no table, cache entry, log, audit entry or error body. | TC-TEN05-002-S02 (security) | Proposed |
| TEN05-002-AC07 (AC-SEC-TEN-12-06) | Given the reply that carries the new secret, when it is returned, then it tells browsers and proxies not to store it, it is sent only over secure transport, and the secret is not in any address, history or page state once the dialog is closed. | TC-TEN05-002-S03 (security) | Proposed |
| TEN05-002-AC08 (AC-SEC-TEN-12-07) | Given two keys created one after the other, when their secrets are compared, then they differ, come from the platform's secure random source, are at least the stated length, and cannot be guessed from the name, the time or the prefix. | TC-TEN05-002-S04 (security) | Proposed |
| TEN05-002-AC09 (AC-SEC-TEN-12-09) | Given Create key is sent twice (double click or retry with the same idempotency key), when the second arrives, then only one key and one secret exist. | TC-TEN05-002-S05 (security) | Proposed |
| TEN05-002-AC10 (AC-SEC-TEN-12-10) | Given a name that is too long or holds markup or hostile text, or a limit that is not a whole number or is out of range (below 1 or above the tenant's limit), when it is sent, then the server refuses it naming the field and creates no key; names are shown later as plain text. | TC-TEN05-002-S06 (security) | Proposed |
| TEN05-002-AC11 (AC-SEC-TEN-12-12) | Given a key is created, when it happens, then an audit entry with who, what (name and prefix, never the secret), when and result is written; a refused create is written too. | TC-TEN05-002-S07 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-002-C01 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN05-002-V01 | name: Required, 3 to 60 characters, plain text, unique in the tenant -> VALIDATION_ERROR, field `name` | Proposed |
| TC-TEN05-002-V02 | rate_limit_rpm: Required whole number, 1 up to the tenant's highest limit -> VALIDATION_ERROR, field `rate_limit_rpm` | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-002-P05 | alternative flow | API | Limit above the tenant's highest limit or name empty: VALIDATION_ERROR naming the field; nothing stored. |
| TC-TEN05-002-P06 | alternative flow | API | The same idempotency key arrives again: the first key is returned without a second one being made; the secret is not stored, so the repeat does not return it (suggested). |
| TC-TEN05-002-P07 | alternative flow | API | The audit write fails: the whole create is rolled back; no key remains (rollback test). |
| TC-TEN05-002-P08 | alternative flow | API | The session has ended before the call: UNAUTHORIZED. |
| TC-TEN05-002-P09 | named error | API | VALIDATION_ERROR: Name or limit not valid -> HTTP 400, names the field, no key made |
| TC-TEN05-002-P10 | named error | API | FORBIDDEN: Viewer -> HTTP 403, security-log entry |
| TC-TEN05-002-P11 | named error | API | UNAUTHORIZED: No session -> HTTP 401 |

## US-TEN05-003 - Revoke an API key at once (server)

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-003-AC01 (AC-TEN-12-09) | Given the admin confirms a revoke, when the next call with that key arrives, then it is refused at once; the key stays in the list as Revoked. | TC-TEN05-003-J01 (unit), TC-TEN05-003-P01 (API) | Proposed |
| TEN05-003-AC02 (AC-SEC-TEN-12-01) | Given a Viewer (20002), when they call revoke directly on the API, then the server refuses with the standard error, no key is revoked, and a security-log entry is written. | TC-TEN05-003-S01 (security) | Proposed |
| TEN05-003-AC03 (AC-SEC-TEN-12-02) | Given a signed-in user of tenant A, when they send the identifier of a key of tenant B in a revoke call, then nothing of tenant B is changed and the answer is the same as for an unknown key. | TC-TEN05-003-S02 (security) | Proposed |
| TEN05-003-AC04 (AC-SEC-TEN-12-08) | Given a revoked key held in the key cache, when the next call arrives, then it is refused at once (the cache entry is removed on revoke), and the change from Active to Revoked cannot be undone. | TC-TEN05-003-S03 (security) | Proposed |
| TEN05-003-AC05 (AC-SEC-TEN-12-09) | Given Revoke is sent twice for the same key, when the second arrives, then it has no further effect. | TC-TEN05-003-S04 (security) | Proposed |
| TEN05-003-AC06 (AC-SEC-TEN-12-12) | Given a key is revoked, when it happens, then an audit entry with who, what (name and prefix), when and result is written; a refused revoke is written too. | TC-TEN05-003-S05 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-003-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-003-P02 | alternative flow | API | The key is already revoked (two admins at once): the second answer is the same and nothing changes. |
| TC-TEN05-003-P03 | alternative flow | API | The key id is of another tenant or unknown: NOT_FOUND, the same answer. |
| TC-TEN05-003-P04 | alternative flow | API | The audit write fails: the revoke is rolled back (rollback test). |
| TC-TEN05-003-P05 | alternative flow | API | The call arrives after the session ended: UNAUTHORIZED. |
| TC-TEN05-003-P06 | named error | API | NOT_FOUND: Unknown id or another tenant's key -> HTTP 404, same body |
| TC-TEN05-003-P07 | named error | API | FORBIDDEN: Viewer -> HTTP 403, security-log entry |

## US-TEN05-004 - Check a presented key: hash, scope, cache, last used, refusals

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-004-AC01 (AC-TEN-12-09) | Given a revoked key, when the next device call arrives with it, then it is refused at once, even if it was in the cache a moment before. | TC-TEN05-004-J01 (unit), TC-TEN05-004-P01 (API) | Proposed |
| TEN05-004-AC02 (AC-TEN-12-10) | Given a terminal uses a key, when it makes an accepted call, then the key's last-used time is updated (at most once a minute, suggested) and the list shows it. | TC-TEN05-004-J02 (unit), TC-TEN05-004-P02 (API) | Proposed |
| TEN05-004-AC03 (AC-TEN-12-12) | Given a key that is not an administrator-scope key, when it calls a key-management call, or an administrator-scope key calls a recognition call, then it is refused. | TC-TEN05-004-J03 (unit), TC-TEN05-004-P03 (API) | Proposed |
| TEN05-004-AC04 (AC-SEC-TEN-12-04) | Given a call with no valid key, when it arrives on any key-based route, then it is refused with the standard error; the answer is the same for an unknown, a revoked and a wrong key. | TC-TEN05-004-S01 (security) | Proposed |
| TEN05-004-AC05 (AC-SEC-TEN-12-08) | Given a revoked key held in the key cache, when the next call arrives, then it is refused at once because the cache entry was removed on revoke. | TC-TEN05-004-S02 (security) | Proposed |
| TEN05-004-AC06 (AC-SEC-TEN-12-11) | Given a key with a limit of 120 per minute, when the 121st call arrives in the same minute, then it is refused with RATE_LIMITED and the key is not revoked. | TC-TEN05-004-S03 (security) | Proposed |
| TEN05-004-AC07 (AC-SEC-TEN-12-13) | Given repeated calls with a revoked or unknown key above the stated threshold, when the threshold is passed, then an alert goes to the named owner. | TC-TEN05-004-S04 (security) | Proposed |
| TEN05-004-AC08 (AC-SEC-TEN-12-14) | Given a device call, when the key is sent, then it is accepted only in the request header, never in the address or query text, and is not written to any access log. | TC-TEN05-004-S05 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-004-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-004-P04 | alternative flow | API | Tenant suspended (P-D4): keys stay but device calls are refused. |
| TC-TEN05-004-P05 | alternative flow | API | Last-used update fails: the call is still accepted; the next call updates it. |
| TC-TEN05-004-P06 | alternative flow | API | Many refused calls with a revoked or unknown key above the threshold: an alert goes to the named owner. |
| TC-TEN05-004-P07 | alternative flow | API | The key arrives in the address or query text: refused; the key is never logged. |
| TC-TEN05-004-P08 | named error | API | UNAUTHORIZED: Key missing, wrong, unknown or revoked -> HTTP 401, one answer for all |
| TC-TEN05-004-P09 | named error | API | FORBIDDEN: Wrong scope for the route -> HTTP 403 |
| TC-TEN05-004-P10 | named error | API | RATE_LIMITED: Over the key's limit -> HTTP 429, `Retry-After`, key stays active |

## US-TEN05-005 - List and create keys with an administrator-scope key

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-005-AC01 (AC-TEN-12-13) | Given a key is created through the key-management calls, when the admin opens the console, then the key is listed there, and the same rules apply as when it is created in the console. | TC-TEN05-005-J01 (unit), TC-TEN05-005-P01 (API) | Proposed |
| TEN05-005-AC02 (AC-TEN-12-12) | Given a device-scope key calls the list or create of keys, when it arrives, then it is refused. | TC-TEN05-005-J02 (unit), TC-TEN05-005-P02 (API) | Proposed |
| TEN05-005-AC03 (AC-SEC-TEN-12-03) | Given a key of device scope, when it calls create or list of keys, then it is refused with the standard error. | TC-TEN05-005-S01 (security) | Proposed |
| TEN05-005-AC04 (AC-SEC-TEN-12-12) | Given a key is created through the key-management call, or a refused attempt is made (wrong scope), when it happens, then an audit entry with who (the key's prefix), what, when and result is written; the secret never. | TC-TEN05-005-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-005-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-005-P03 | alternative flow | API | Device-scope key: FORBIDDEN, audit entry for the refused attempt. |
| TC-TEN05-005-P04 | alternative flow | API | Same idempotency key twice: one key. |
| TC-TEN05-005-P05 | alternative flow | API | Over the key's limit: RATE_LIMITED. |
| TC-TEN05-005-P06 | named error | API | FORBIDDEN: Key not of administrator scope -> HTTP 403, audit entry |
| TC-TEN05-005-P07 | named error | API | VALIDATION_ERROR: Name or limit not valid -> As C-TEN05-02 |
| TC-TEN05-005-C02 | contract | contract | C-TEN05-05: request and response shape (fields, types, status codes); extra fields refused |

## US-TEN05-006 - Revoke a key with an administrator-scope key; a key cannot revoke itself

Type BE | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-006-AC01 (AC-TEN-12-11) | Given a call made with key K asks to revoke key K, when it arrives, then it is refused and K stays active. | TC-TEN05-006-J01 (unit), TC-TEN05-006-P01 (API) | Proposed |
| TEN05-006-AC02 (AC-TEN-12-12) | Given a device-scope key calls revoke, when it arrives, then it is refused. | TC-TEN05-006-J02 (unit), TC-TEN05-006-P02 (API) | Proposed |
| TEN05-006-AC03 (AC-TEN-12-13) | Given a key is revoked through `DELETE /v1/api-keys/{key_id}`, when the admin opens the console, then the key shows Revoked there, and the same rules apply as in the console. | TC-TEN05-006-J03 (unit), TC-TEN05-006-P03 (API) | Proposed |
| TEN05-006-AC04 (AC-SEC-TEN-12-03) | Given an administrator-scope key, when it asks to revoke itself, then it is refused and stays active; a device-scope key calling revoke is refused. | TC-TEN05-006-S01 (security) | Proposed |
| TEN05-006-AC05 (AC-SEC-TEN-12-02) | Given a key of tenant A, when it sends the key_id of a key of tenant B, then nothing of tenant B is changed and the answer is the same as for an unknown key. | TC-TEN05-006-S02 (security) | Proposed |
| TEN05-006-AC06 (AC-SEC-TEN-12-12) | Given a revoke or a refused attempt (self-revoke, wrong scope) through this call, when it happens, then an audit entry with who, what (name and prefix), when and result is written. | TC-TEN05-006-S03 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-006-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-006-P04 | alternative flow | API | The target is the caller: refused; the key stays active; the attempt is audited. |
| TC-TEN05-006-P05 | alternative flow | API | The target is in another tenant or unknown: NOT_FOUND. |
| TC-TEN05-006-P06 | alternative flow | API | Revoke sent twice: the second has no further effect. |
| TC-TEN05-006-P07 | named error | API | FORBIDDEN: Wrong scope, or the key revokes itself -> HTTP 403; audit entry |
| TC-TEN05-006-P08 | named error | API | NOT_FOUND: Unknown id or another tenant's key -> HTTP 404 |

## US-TEN05-007 - API Keys page: key table and empty list

Type FE | workflow W3 | screens TEN-12 API Keys (WF-12), HF-TEN-12-api-keys.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-007-AC01 (AC-TEN-12-01) | Given a Tenant Admin opens API Keys, when the page loads, then the table (columns Key prefix, Name, Limit, State, Last used, Actions) lists the tenant's keys, for example fdk_8f2a, Pune gate 1 terminal, 120 / min, Active, Today, 09:41; the full secret is never shown. | TC-TEN05-007-E01 (end-to-end), TC-TEN05-007-J01 (unit) | Proposed |
| TEN05-007-AC02 (AC-TEN-12-06) | Given a key was created, when the table is read later, then it shows only the key prefix. | TC-TEN05-007-E02 (end-to-end), TC-TEN05-007-J02 (unit) | Proposed |
| TEN05-007-AC03 (AC-TEN-12-10) | Given a terminal made an accepted call, when the page is read, then Last used shows that time, for example Today, 09:41, or a date such as 28-Nov-2026 for an older one. | TC-TEN05-007-E03 (end-to-end), TC-TEN05-007-J03 (unit) | Proposed |
| TEN05-007-AC04 (AC-TEN-12-14) | Given the tenant has no key yet, when the page opens, then it shows 'No API keys yet', 'Create the first key to connect a terminal. The full secret is shown once.' and a Create key button. | TC-TEN05-007-E04 (end-to-end), TC-TEN05-007-J04 (unit) | Proposed |
| TEN05-007-AC05 (AC-SEC-TEN-12-10) | Given a key name that holds markup or script, when it is shown in the table, then it appears as plain text and does not run. | TC-TEN05-007-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-007-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-007-E05 | alternative flow | end-to-end | The call fails: the page shows the error of the contract and a Retry; no stale rows. |
| TC-TEN05-007-E06 | alternative flow | end-to-end | The session has ended: the console goes to sign-in. |
| TC-TEN05-007-E07 | alternative flow | end-to-end | A long name is cut with an ellipsis and the full name in a tooltip (suggested). |
| TC-TEN05-007-E08 | alternative flow | end-to-end | HF coverage: heading 'API Keys' and subtitle 'Let ABC's devices talk to the service. Create a key for each terminal or application.' covered here; the Create key button in the header and on the empty state, covered by US-TEN05-008; the Revoke button in a row, covered by US-TEN05-010; the Read only banner, covered by US-TEN05-011; the secret dialog, covered by US-TEN05-009. |
| TC-TEN05-007-E09 | named error | end-to-end | SERVICE_UNAVAILABLE: List call fails -> Message and Retry |

## US-TEN05-008 - Create key dialog: name and requests per minute

Type FE | workflow W3 | screens TEN-12 API Keys (WF-12), HF-TEN-12-api-keys.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-008-AC01 (AC-TEN-12-02) | Given the admin chooses Create key, when the dialog 'Create an API key' opens, then it asks for Name * ('For example the terminal or application that will use it.') and Requests per minute * ('Up to the limit the platform administrator set for your tenant.'), both required, with Cancel and Create key. | TC-TEN05-008-E01 (end-to-end), TC-TEN05-008-J01 (unit) | Proposed |
| TEN05-008-AC02 (AC-TEN-12-03) | Given a limit above the one set for the tenant, or a name that is empty, when the admin confirms, then the dialog refuses, shows the message beside the field and no key is created. | TC-TEN05-008-E02 (end-to-end), TC-TEN05-008-J02 (unit) | Proposed |
| TEN05-008-AC03 (AC-TEN-12-16) | Given the server refuses a name (already used or unusual characters), when the dialog gets VALIDATION_ERROR for `name`, then the message is shown beside Name and the dialog stays open. | TC-TEN05-008-E03 (end-to-end), TC-TEN05-008-J03 (unit) | Proposed |
| TEN05-008-AC04 (AC-SEC-TEN-12-01) | Given a Viewer, when a create is made anyway, then the refusal is shown, no key appears in the table and no secret dialog opens (the button is hidden for a Viewer). | TC-TEN05-008-S01 (security) | Proposed |
| TEN05-008-AC05 (AC-SEC-TEN-12-09) | Given Create key is pressed twice, when the second press happens, then the button is already disabled and only one create is sent with one idempotency key. | TC-TEN05-008-S02 (security) | Proposed |
| TEN05-008-AC06 (AC-SEC-TEN-12-10) | Given a name with markup or a limit that is not a whole number, when it is typed, then the dialog names the field and sends nothing; the server check still applies. | TC-TEN05-008-S03 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-008-C01 | contract | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-TEN05-008-V01 | Name: Required; 3 to 60 characters (suggested) -> Server message shown beside the field | Proposed |
| TC-TEN05-008-V02 | Requests per minute: Required whole number, 1 to the tenant's highest limit -> Message beside the field naming the highest limit | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-008-E04 | alternative flow | end-to-end | Cancel: the dialog closes, nothing is sent. |
| TC-TEN05-008-E05 | alternative flow | end-to-end | VALIDATION_ERROR: the message names the field; the dialog stays open. |
| TC-TEN05-008-E06 | alternative flow | end-to-end | FORBIDDEN or UNAUTHORIZED: the refusal text is shown; for a lost session the console goes to sign-in. |
| TC-TEN05-008-E07 | alternative flow | end-to-end | HF coverage: Create key button in the page header, covered here; the toast text of the HF page is covered by US-TEN05-009; the scope choice (device or administrator) is not on the HF page and is out of scope until B-03 is decided. |
| TC-TEN05-008-E08 | named error | end-to-end | VALIDATION_ERROR: Server refuses name or limit -> Message beside the field |
| TC-TEN05-008-E09 | named error | end-to-end | FORBIDDEN: Viewer or other role -> Refusal text; no change |
| TC-TEN05-008-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Create an API key" (HF-TEN-12-api-keys.html) |

## US-TEN05-009 - Secret shown once: copy and close

Type FE | workflow W3 | screens TEN-12 API Keys (WF-12), HF-TEN-12-api-keys.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-009-AC01 (AC-TEN-12-04) | Given a valid name and limit, when the admin confirms, then the dialog 'Copy the secret now' (tag 'Shown once') shows the full secret once with a Copy button and the words 'Only a scrambled form is stored.' | TC-TEN05-009-E01 (end-to-end), TC-TEN05-009-J01 (unit) | Proposed |
| TEN05-009-AC02 (AC-TEN-12-05) | Given the secret dialog, when the admin chooses Copy, then the secret is copied and the page says 'Copied to the clipboard.'; when they choose 'I have saved it', the dialog closes and the secret is never shown again anywhere. | TC-TEN05-009-E02 (end-to-end), TC-TEN05-009-J02 (unit) | Proposed |
| TEN05-009-AC03 (AC-TEN-12-07) | Given the secret was lost, when the admin looks for it, then it cannot be shown; the dialog already said 'If you lose this secret, revoke the key and create a new one.' | TC-TEN05-009-E03 (end-to-end), TC-TEN05-009-J03 (unit) | Proposed |
| TEN05-009-AC04 (AC-SEC-TEN-12-06) | Given the reply that carries the new secret, when the dialog is closed, then the secret is in no address, history or page state; it was held only in the open dialog and is cleared on close. | TC-TEN05-009-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-009-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-009-E04 | alternative flow | end-to-end | The browser is closed or the page reloaded before copying: the secret is gone; the admin revokes the key and creates a new one. |
| TC-TEN05-009-E05 | alternative flow | end-to-end | Copy is refused by the browser: the secret can still be selected and copied with the keyboard (accessibility). |
| TC-TEN05-009-E06 | alternative flow | end-to-end | The close button in the dialog header behaves like 'I have saved it' (suggested). |
| TC-TEN05-009-E07 | alternative flow | end-to-end | HF coverage: all texts of the dialog covered here; the key format shown (fdk_live_...) differs from the HLD and Annex D (Appendix B point B-01) and is not copied into the story. |
| TC-TEN05-009-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Copy the secret now" (HF-TEN-12-api-keys.html) |

## US-TEN05-010 - Revoke confirmation and the Revoked row

Type FE | workflow W3 | screens TEN-12 API Keys (WF-12), HF-TEN-12-api-keys.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-010-AC01 (AC-TEN-12-08) | Given an active key, when the admin chooses Revoke, then the dialog 'Revoke the key fdk_8f2a?' says 'Revoking takes effect at once. Pune gate 1 terminal can no longer send checks until you give it a new key.'; Cancel leaves the key active. | TC-TEN05-010-E01 (end-to-end), TC-TEN05-010-J01 (unit) | Proposed |
| TEN05-010-AC02 (AC-TEN-12-09) | Given the admin chooses Revoke key, when the server confirms, then the toast 'Key revoked - It stopped working at once.' appears, the row shows Revoked with no action, and the key stays in the list. | TC-TEN05-010-E02 (end-to-end), TC-TEN05-010-J02 (unit) | Proposed |
| TEN05-010-AC03 (AC-SEC-TEN-12-09) | Given Revoke key is pressed twice, when the second press happens, then the button is already disabled and no second call is sent. | TC-TEN05-010-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-010-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-010-E03 | alternative flow | end-to-end | NOT_FOUND (revoked by another admin meanwhile): the row is refreshed and shows Revoked. |
| TC-TEN05-010-E04 | alternative flow | end-to-end | FORBIDDEN or UNAUTHORIZED: refusal text; the row stays Active; a lost session goes to sign-in. |
| TC-TEN05-010-E05 | alternative flow | end-to-end | HF coverage: texts of the dialog and the toast covered here; the Revoked example row (fdk_77e1, Sandbox test key, 28-Nov-2026) is covered by US-TEN05-007. |
| TC-TEN05-010-E06 | named error | end-to-end | NOT_FOUND: Key gone or already revoked -> Row refreshed |
| TC-TEN05-010-E07 | named error | end-to-end | FORBIDDEN: Viewer -> Refusal text |
| TC-TEN05-010-K01 | keyboard | end-to-end | First focus inside, Tab and Shift+Tab stay inside, Escape as the screen says, focus returns to the opener. Dialog: "Revoke the key fdk_8f2a?" (HF-TEN-12-api-keys.html) |

## US-TEN05-011 - Viewer: read-only API Keys page

Type FE | workflow W3 | screens TEN-12 API Keys (WF-12), HF-TEN-12-api-keys.html

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-011-AC01 (AC-TEN-12-15) | Given a user with the Viewer role, when they open API Keys, then they can read the table, see 'Read only - You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9).', and Create key and Revoke are not offered. | TC-TEN05-011-E01 (end-to-end), TC-TEN05-011-J01 (unit) | Proposed |
| TEN05-011-AC02 (AC-SEC-TEN-12-01) | Given a Viewer, when the page is shown, then Create key and Revoke are not offered, and if a change is still sent the page shows the server's refusal and changes nothing. | TC-TEN05-011-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-011-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-011-E02 | alternative flow | end-to-end | The server refuses a change attempt: the page shows the refusal and nothing changes. |
| TC-TEN05-011-E03 | alternative flow | end-to-end | HF coverage: the banner is covered here; its words 'and export it' do not fit this page (no export here): out of scope, wording suggested to be shortened (blue). |
| TC-TEN05-011-E04 | named error | end-to-end | FORBIDDEN: A change attempt by a Viewer -> Refusal text, no change |

## US-TEN05-012 - Console and key-management calls give the same result

Type INT | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-012-AC01 (AC-TEN-12-12) | Given a device-scope key and an administrator-scope key, when each calls a key-management and a recognition call, then only an administrator-scope key reaches key management and a device-scope key is refused there. | TC-TEN05-012-E01 (end-to-end), TC-TEN05-012-P01 (API) | Proposed |
| TEN05-012-AC02 (AC-TEN-12-13) | Given a key is created or revoked through the key-management calls, when the admin opens the console, then the key is listed or shown revoked there, and the same rules (limit, name, hash only, audit) applied as in the console. | TC-TEN05-012-E02 (end-to-end), TC-TEN05-012-P02 (API) | Proposed |
| TEN05-012-AC03 (AC-SEC-TEN-12-03) | Given a key of device scope, when it calls create, list or revoke on both route groups, then it is refused with the standard error, and an administrator-scope key asking to revoke itself is refused. | TC-TEN05-012-S01 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-012-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-012-P03 | alternative flow | API | The two routes differ in a rule: the test fails and the owner story of the route is a defect until proven otherwise. |
| TC-TEN05-012-P04 | alternative flow | API | Device-scope key on key management: refused on both. |

## US-TEN05-013 - Terminal hand-off: a key in use, then revoked, then over its limit

Type INT | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-013-AC01 (AC-TEN-12-09) | Given a terminal using key K, when the admin revokes K, then the terminal's next call is refused at once and the row shows Revoked. | TC-TEN05-013-E01 (end-to-end), TC-TEN05-013-P01 (API) | Proposed |
| TEN05-013-AC02 (AC-TEN-12-10) | Given a terminal makes an accepted call with key K, when the admin reloads API Keys, then Last used of K shows that time. | TC-TEN05-013-E02 (end-to-end), TC-TEN05-013-P02 (API) | Proposed |
| TEN05-013-AC03 (AC-SEC-TEN-12-08) | Given a revoked key held in the key cache, when the next call arrives, then it is refused at once. | TC-TEN05-013-S01 (security) | Proposed |
| TEN05-013-AC04 (AC-SEC-TEN-12-11) | Given a key with a limit of 120 per minute, when the 121st call arrives in the same minute, then it is refused with RATE_LIMITED and the key is not revoked. | TC-TEN05-013-S02 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-013-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-013-P03 | alternative flow | API | A call in progress while the key is revoked: it is refused or finishes; the next is refused (edge case). |
| TC-TEN05-013-P04 | alternative flow | API | Tenant suspended: device calls are refused although the key is Active (P-D4). |

## US-TEN05-014 - Security test pack for API keys

Type INT | workflow W3 | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN05-014-AC01 (AC-SEC-TEN-12-02) | Given users of tenants A and B, when each sends the other's key identifier or prefix in list and revoke calls, then nothing of the other tenant is returned or changed. | TC-TEN05-014-S01 (security) | Proposed |
| TEN05-014-AC02 (AC-SEC-TEN-12-05) | Given keys were created, when the database, cache, logs, audit entries and error bodies are scanned, then the full secret is found nowhere; only the hash and the prefix are stored. | TC-TEN05-014-S02 (security) | Proposed |
| TEN05-014-AC03 (AC-SEC-TEN-12-07) | Given many keys created one after the other, when their secrets are compared, then they all differ, have the stated length and show no pattern of name, time or prefix. | TC-TEN05-014-S03 (security) | Proposed |
| TEN05-014-AC04 (AC-SEC-TEN-12-13) | Given repeated calls with a revoked or unknown key above the stated threshold, when the threshold is passed, then an alert goes to the named owner. | TC-TEN05-014-S04 (security) | Proposed |

### Cases not tied to one criterion (contract, user-interface state, supporting)

| Test case | Type | State |
|---|---|---|
| TC-TEN05-014-C01 | contract | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-TEN05-014-P01 | alternative flow | API | A secret is found in a log: the release is blocked until fixed. |

### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-TEN05-014-S05 | A05: - |  | `@owasp A05   (-)` |
| TC-TEN05-014-S06 | A06: - |  | `@owasp A06   (-)` |
| TC-TEN05-014-S07 | A08: - |  | `@owasp A08   (-)` |
| TC-TEN05-014-S08 | A10: - |  | `@owasp A10   (-)` |

#### Abuse cases for the routes of this epic

Routes: C-TEN05-01 GET /admin/v1/api-keys; C-TEN05-02 POST /admin/v1/api-keys; C-TEN05-03 DELETE /admin/v1/api-keys/{id}; C-TEN05-04 GET /v1/api-keys; C-TEN05-05 POST /v1/api-keys; C-TEN05-06 DELETE /v1/api-keys/{key_id}

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-TEN05-014-S09 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-TEN05-014-S10 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-TEN05-014-S11 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-TEN05-014-S12 | Forged id in the path | Ids of another company, an id that does not exist, an id of another kind of record, a very long id -> one identical 404 body, no hint that the record exists (A01). |
| TC-TEN05-014-S13 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-TEN05-014-S14 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-TEN05-014-S15 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Tenant taken from the session only; a key id or prefix of tenant B sent in a list or revoke call returns and changes nothing | AC-SEC-TEN-12-02 | TC-TEN05-001-S01, TC-TEN05-003-S02, TC-TEN05-006-S02, TC-TEN05-014-S01 | `@owasp A01 AC-SEC-TEN-12-02  (Tenant taken from the session only; a key id or pr)` |
| A01 | Every query of a key carries the tenant filter; revoke of a key of another tenant is NOT_FOUND | AC-SEC-TEN-12-02 | TC-TEN05-001-S01, TC-TEN05-003-S02, TC-TEN05-006-S02, TC-TEN05-014-S01 | `@owasp A01 AC-SEC-TEN-12-02  (Every query of a key carries the tenant filter; re)` |
| A01 | Viewer cannot create or revoke even by calling the API; the refusal is recorded | AC-SEC-TEN-12-01 | TC-TEN05-002-S01, TC-TEN05-003-S01, TC-TEN05-008-S01, TC-TEN05-011-S01 | `@owasp A01 AC-SEC-TEN-12-01  (Viewer cannot create or revoke even by calling the)` |
| A01 | Buttons are hidden for a Viewer (comfort only; the server row above is the control) | AC-SEC-TEN-12-01 | TC-TEN05-002-S01, TC-TEN05-003-S01, TC-TEN05-008-S01, TC-TEN05-011-S01 | `@owasp A01 AC-SEC-TEN-12-01  (Buttons are hidden for a Viewer (comfort only; the)` |
| A01 | Device-scope key is refused on list, create and revoke of keys | AC-SEC-TEN-12-03 | TC-TEN05-005-S01, TC-TEN05-006-S01, TC-TEN05-012-S01 | `@owasp A01 AC-SEC-TEN-12-03  (Device-scope key is refused on list, create and re)` |
| A01 | An administrator-scope key cannot revoke itself | AC-SEC-TEN-12-03 | TC-TEN05-005-S01, TC-TEN05-006-S01, TC-TEN05-012-S01 | `@owasp A01 AC-SEC-TEN-12-03  (An administrator-scope key cannot revoke itself)` |
| A01 | No valid session or key: refused with the standard error; the same answer for an unknown, a revoked and a wrong key | AC-SEC-TEN-12-04 | TC-TEN05-001-S02, TC-TEN05-004-S01 | `@owasp A01 AC-SEC-TEN-12-04  (No valid session or key: refused with the standard)` |
| A01 | Platform Super Admin and Platform Support are refused on the tenant key routes | AC-SEC-TEN-12-15 | TC-TEN05-001-S03 | `@owasp A01 AC-SEC-TEN-12-15  (Platform Super Admin and Platform Support are refu)` |
| A02 | Only the SHA-256 hash of the full key is stored; the secret is in no table, cache entry, log, audit entry or error body | AC-SEC-TEN-12-05 | TC-TEN05-002-S02, TC-TEN05-014-S02 | `@owasp A02 AC-SEC-TEN-12-05  (Only the SHA-256 hash of the full key is stored; t)` |
| A02 | The audit entry holds name and prefix, never the secret | AC-SEC-TEN-12-05 | TC-TEN05-002-S02, TC-TEN05-014-S02 | `@owasp A02 AC-SEC-TEN-12-05  (The audit entry holds name and prefix, never the s)` |
| A02 | The reply that carries the secret is `no-store`; the secret is sent over secure transport only | AC-SEC-TEN-12-06 | TC-TEN05-002-S03, TC-TEN05-009-S01 | `@owasp A02 AC-SEC-TEN-12-06  (The reply that carries the secret is `no-store`; t)` |
| A02 | The secret leaves the page state when the dialog closes and is in no address or history | AC-SEC-TEN-12-06 | TC-TEN05-002-S03, TC-TEN05-009-S01 | `@owasp A02 AC-SEC-TEN-12-06  (The secret leaves the page state when the dialog c)` |
| A02 | Secret drawn from the secure random source, at least 32 characters, not guessable from name, time or prefix | AC-SEC-TEN-12-07 | TC-TEN05-002-S04, TC-TEN05-014-S03 | `@owasp A02 AC-SEC-TEN-12-07  (Secret drawn from the secure random source, at lea)` |
| A02 | A key is accepted only in the request header, never in the address or query text, and is not written to any access log | AC-SEC-TEN-12-14 | TC-TEN05-004-S05 | `@owasp A02 AC-SEC-TEN-12-14  (A key is accepted only in the request header, neve)` |
| A03 | Name too long, with markup or hostile text, or already used: refused naming the field, no key made | AC-SEC-TEN-12-10 | TC-TEN05-002-S06, TC-TEN05-007-S01, TC-TEN05-008-S03 | `@owasp A03 AC-SEC-TEN-12-10  (Name too long, with markup or hostile text, or alr)` |
| A03 | Limit not a whole number, below 1 or above the tenant's highest: refused naming the field | AC-SEC-TEN-12-10 | TC-TEN05-002-S06, TC-TEN05-007-S01, TC-TEN05-008-S03 | `@owasp A03 AC-SEC-TEN-12-10  (Limit not a whole number, below 1 or above the ten)` |
| A03 | Request fields checked by type, length and range at the door; unknown fields refused | AC-SEC-TEN-12-10 | TC-TEN05-002-S06, TC-TEN05-007-S01, TC-TEN05-008-S03 | `@owasp A03 AC-SEC-TEN-12-10  (Request fields checked by type, length and range a)` |
| A03 | Key names are shown as plain text, never as markup | AC-SEC-TEN-12-10 | TC-TEN05-002-S06, TC-TEN05-007-S01, TC-TEN05-008-S03 | `@owasp A03 AC-SEC-TEN-12-10  (Key names are shown as plain text, never as markup)` |
| A03 | Server messages for name and limit are shown back as text beside the field | AC-SEC-TEN-12-10 | TC-TEN05-002-S06, TC-TEN05-007-S01, TC-TEN05-008-S03 | `@owasp A03 AC-SEC-TEN-12-10  (Server messages for name and limit are shown back )` |
| A04 | Revoke removes the cache entry so a revoked key is refused at once; Active to Revoked cannot be undone | AC-SEC-TEN-12-08 | TC-TEN05-003-S03, TC-TEN05-004-S02, TC-TEN05-013-S01 | `@owasp A04 AC-SEC-TEN-12-08  (Revoke removes the cache entry so a revoked key is)` |
| A04 | Only the allowed state change exists: Active to Revoked | AC-SEC-TEN-12-08 | TC-TEN05-003-S03, TC-TEN05-004-S02, TC-TEN05-013-S01 | `@owasp A04 AC-SEC-TEN-12-08  (Only the allowed state change exists: Active to Re)` |
| A04 | Create sent twice with the same Idempotency-Key makes one key and one secret | AC-SEC-TEN-12-09 | TC-TEN05-002-S05, TC-TEN05-003-S04, TC-TEN05-008-S02, TC-TEN05-010-S01 | `@owasp A04 AC-SEC-TEN-12-09  (Create sent twice with the same Idempotency-Key ma)` |
| A04 | Revoke sent twice: the second has no further effect | AC-SEC-TEN-12-09 | TC-TEN05-002-S05, TC-TEN05-003-S04, TC-TEN05-008-S02, TC-TEN05-010-S01 | `@owasp A04 AC-SEC-TEN-12-09  (Revoke sent twice: the second has no further effec)` |
| A04 | Create key button disabled while sending; one request with one key per press | AC-SEC-TEN-12-09 | TC-TEN05-002-S05, TC-TEN05-003-S04, TC-TEN05-008-S02, TC-TEN05-010-S01 | `@owasp A04 AC-SEC-TEN-12-09  (Create key button disabled while sending; one requ)` |
| A04 | Revoke button disabled after the first press | AC-SEC-TEN-12-09 | TC-TEN05-002-S05, TC-TEN05-003-S04, TC-TEN05-008-S02, TC-TEN05-010-S01 | `@owasp A04 AC-SEC-TEN-12-09  (Revoke button disabled after the first press)` |
| A04 | The 121st call in a minute for a key of 120 gets RATE_LIMITED and the key is not revoked | AC-SEC-TEN-12-11 | TC-TEN05-004-S03, TC-TEN05-013-S02 | `@owasp A04 AC-SEC-TEN-12-11  (The 121st call in a minute for a key of 120 gets R)` |
| A04 | A limit above the tenant's highest is refused when the key is made; the highest value is read at that moment | AC-SEC-TEN-12-11 | TC-TEN05-004-S03, TC-TEN05-013-S02 | `@owasp A04 AC-SEC-TEN-12-11  (A limit above the tenant's highest is refused when)` |
| A05 | - |  | TC-TEN05-014-S05 | `@owasp A05   (-)` |
| A06 | - |  | TC-TEN05-014-S06 | `@owasp A06   (-)` |
| A07 | Failure to sign in by key gives one result; the hash compare takes the same time for every key | AC-SEC-TEN-12-04 | TC-TEN05-001-S02, TC-TEN05-004-S01 | `@owasp A07 AC-SEC-TEN-12-04  (Failure to sign in by key gives one result; the ha)` |
| A07 | Console session checked on every key route; no session is refused | AC-SEC-TEN-12-04 | TC-TEN05-001-S02, TC-TEN05-004-S01 | `@owasp A07 AC-SEC-TEN-12-04  (Console session checked on every key route; no ses)` |
| A08 | - |  | TC-TEN05-014-S07 | `@owasp A08   (-)` |
| A09 | Key created or revoked, or a refused attempt (self-revoke, wrong scope, Viewer): an entry with who, what (name and prefix), when and result | AC-SEC-TEN-12-12 | TC-TEN05-002-S07, TC-TEN05-003-S05, TC-TEN05-005-S02, TC-TEN05-006-S03 | `@owasp A09 AC-SEC-TEN-12-12  (Key created or revoked, or a refused attempt (self)` |
| A09 | Repeated calls with a revoked or unknown key above the threshold raise an alert to the named owner | AC-SEC-TEN-12-13 | TC-TEN05-004-S04, TC-TEN05-014-S04 | `@owasp A09 AC-SEC-TEN-12-13  (Repeated calls with a revoked or unknown key above)` |
| A10 | - |  | TC-TEN05-014-S08 | `@owasp A10   (-)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| US-TEN05-008 | Create an API key (HF-TEN-12-api-keys.html) | TC-TEN05-008-K01 |
| US-TEN05-009 | Copy the secret now (HF-TEN-12-api-keys.html) | TC-TEN05-009-K01 |
| US-TEN05-010 | Revoke the key fdk_8f2a? (HF-TEN-12-api-keys.html) | TC-TEN05-010-K01 |

