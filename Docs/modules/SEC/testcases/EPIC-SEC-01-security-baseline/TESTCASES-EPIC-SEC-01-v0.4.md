# Test cases - EPIC-SEC-01 EPIC-SEC-01 Security baseline (platform epic) - User stories (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 28 |
| Acceptance criteria | 55 |
| Criteria with at least one proposed case | 55 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 87 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 0 |
| Functional cases added by S21: error and edge | 30 |
| Functional cases added by S21: contract | 1 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 0 |
| Security cases added by S23: control 0, abuse 0, sweep 1, status matrix 0 | 1 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-SEC01-001 - Access control: guards on every route, public list and refuse when a check fails

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-001-01 (AC-SEC-PLT-01) | Given a caller without the permission, when they call any protected route, then the server refuses with the standard error and writes a security-log entry. No route is open unless it is on the written public list (health check, sign-in, set-password, forgot-password, second-factor). | TC-SEC01-001-S01 (security) | Proposed |
| AC-SEC01-001-02 (AC-SEC-PLT-23) | Given an error inside a security check (permission lookup, token check, key check), when the request is handled, then it is refused with the standard error, never allowed. | TC-SEC01-001-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-001-P01 | alternative flow | API | A new route without a guard fails the route inventory test. |
| TC-SEC01-001-P02 | alternative flow | API | Public routes are only the five on the list: health check, sign-in, set-password, forgot-password, second factor. |

## US-SEC01-002 - Access control: tenant scope and record isolation

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-002-01 (AC-SEC-PLT-02) | Given a signed-in user, when they change an ID in the request to another user's or another tenant's record, then the record is not returned or changed. | TC-SEC01-002-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-002-P01 | alternative flow | API | Platform Super Admin acts across tenants: the tenant comes from the route and the audit entry names the tenant, never from the body. |

## US-SEC01-003 - Access control: hidden buttons are refused on direct calls

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-003-01 (AC-SEC-PLT-03) | Given a button hidden for a role (Platform Support 10002 and Viewer 20002 have no admin actions), when the same action is called directly on the API as that role, then it is refused. | TC-SEC01-003-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-003-P01 | alternative flow | API | Each screen epic lists its own restricted actions; this epic tests them (Appendix B B-16). |

## US-SEC01-004 - Access control: a role change applies at once and is audited

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-004-01 (AC-SEC-PLT-04) | Given a role or permission change, when the user makes their next request, then the new rights apply, and the change is in the audit log with who, what and when. | TC-SEC01-004-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-004-P01 | alternative flow | API | A session issued before the change picks up the new role on its next request. |

## US-SEC01-005 - Input handling: every field is checked by a request schema

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-005-01 (AC-SEC-PLT-12) | Given a request with a wrong type, length, format or range in any field, when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-SEC01-005-S01 (security) | Proposed |
| AC-SEC01-005-02 (AC-SEC-PLT-16) | Given a sort or filter name that is not on the list, when it is sent, then it is refused. | TC-SEC01-005-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-005-P01 | alternative flow | API | Nothing is saved when any field fails. |

## US-SEC01-006 - Input handling: hostile text, line breaks and operating-system commands

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-006-01 (AC-SEC-PLT-13) | Given hostile strings (quote, comment, statement separator) in any field or search, when they are sent, then they are treated as plain text and no query is altered. | TC-SEC01-006-S01 (security) | Proposed |
| AC-SEC01-006-02 (AC-SEC-PLT-17) | Given a value with line-break characters in a field that is written to a response header, a log line or an e-mail header, when it is used, then the line breaks are removed or encoded and no extra header, log entry or e-mail recipient appears. | TC-SEC01-006-S02 (security) | Proposed |
| AC-SEC01-006-03 (AC-SEC-PLT-18) | Given the code, when it is scanned, then no operating-system command is started from input and no shell is used; where a command is unavoidable, the arguments are fixed or whitelisted. | TC-SEC01-006-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-006-P01 | alternative flow | API | Where a command is unavoidable the arguments are fixed or whitelisted. |

## US-SEC01-007 - Input handling: text from users is shown as text on every screen

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-007-01 (AC-SEC-PLT-14) | Given text that contains markup or script, when it is shown on any screen, then it is shown as text and does not run. | TC-SEC01-007-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-007-P01 | alternative flow | API | The content policy header (story 021) is a second layer. |

## US-SEC01-008 - Input handling: images are checked by content and not stored

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-008-01 (AC-SEC-PLT-15) | Given an image with a wrong type (by content, not name), too large, an unsafe name or damaged, when it is uploaded, then it is refused (413 for oversize) and an accepted image is processed in memory and not stored. | TC-SEC01-008-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-008-P01 | alternative flow | API | Upload test set covers each case. |

## US-SEC01-009 - Input handling: only allowed status changes

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-009-01 (AC-SEC-PLT-19) | Given an item in any status (tenant: active, suspended, offboarded; API key: active, revoked), when a change that is not an allowed transition is requested, then it is refused and the status is unchanged. | TC-SEC01-009-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-009-P01 | alternative flow | API | A transition test covers every pair. |

## US-SEC01-010 - Input handling: repeat has no second effect; failed multi-step actions are undone

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-010-01 (AC-SEC-PLT-20) | Given an action sent twice (double click, retry, replay) such as enrol, create tenant, create key or bulk upload, when the second arrives, then it has no second effect. | TC-SEC01-010-S01 (security) | Proposed |
| AC-SEC01-010-02 (AC-SEC-PLT-24) | Given an action with several writes (offboarding, bulk enrolment, deletion), when a step fails, then every earlier write of that action is undone and the caller gets the standard error. | TC-SEC01-010-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-010-P01 | alternative flow | API | Applies to enrol, create tenant, create key, bulk upload, offboarding and deletion. |

## US-SEC01-011 - Input handling: size, page and rate limits

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-011-01 (AC-SEC-PLT-21) | Given a request beyond the stated size, page size or rate, when it is sent, then it is refused or limited with the standard error. | TC-SEC01-011-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-011-P01 | alternative flow | API | Numbers depend on Q-001 and Q-017 (Appendix B B-13). |

## US-SEC01-012 - Input handling: background jobs accept plain data only

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-012-01 (AC-SEC-PLT-46) | Given a background job read from the queue, when it is read, then only plain data with a schema is accepted and no code or object type comes from the input. | TC-SEC01-012-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-012-P01 | alternative flow | API | A crafted payload test is run. |

## US-SEC01-013 - Session and credentials: secrets stored as salted hashes and tokens from a secure random source

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-013-01 (AC-SEC-PLT-07) | Given the database after a password or API key is saved, when the stored value is read, then it is a salted hash, never the original. | TC-SEC01-013-S01 (security) | Proposed |
| AC-SEC01-013-02 (AC-SEC-PLT-11) | Given a token, session value, reset link or one-time value, when it is created, then it comes from the platform's secure random source and is long enough to be guessed only by chance; a non-secure random call in security code is refused by the static rule. | TC-SEC01-013-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-013-P01 | alternative flow | API | Key shown once at creation. |

## US-SEC01-014 - Session and credentials: lock-out, password rules and password list

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-014-01 (AC-SEC-PLT-36) | Given 5 wrong sign-ins in a row, when another is tried, then the account is locked until an administrator unlocks it (T-D2). | TC-SEC01-014-S01 (security) | Proposed |
| AC-SEC01-014-02 (AC-SEC-PLT-37) | Given a new password that is shorter than 12 characters or repeats one of the last 5, when it is set, then it is refused; a reset or invitation link works once, expires after 7 days (T-D8), and a resend cancels the earlier link. | TC-SEC01-014-S02 (security) | Proposed |
| AC-SEC01-014-03 (AC-SEC-PLT-41) | Given a new password that is on the list of common or breached passwords, when it is set, then it is refused with the standard error and the rule is stated to the user (list source to be confirmed). | TC-SEC01-014-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-014-P01 | alternative flow | API | Who unlocks the only Platform Super Admin is open (Appendix B B-11). |
| TC-SEC01-014-P02 | alternative flow | API | The source of the common-password list is to be confirmed (Appendix B B-15). |

## US-SEC01-015 - Session and credentials: session life, refresh rotation and cookies

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-015-01 (AC-SEC-PLT-38) | Given an idle session (15 minutes, T-D2) or an access token older than 15 minutes with no valid 8-hour refresh, when a request arrives, then it is refused; sign-out ends the session on the server; each refresh value is replaced by a new one. | TC-SEC01-015-S01 (security) | Proposed |
| AC-SEC01-015-02 (AC-SEC-PLT-40) | Given a cookie that holds a session value, when it is set, then it is not readable by page scripts, is sent only over secure transport and is not sent on cross-site requests; and given a successful sign-in, then a new session value is issued and the old one no longer works. | TC-SEC01-015-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-015-P01 | alternative flow | API | (5) A call that arrives after sign-out is refused with the standard error. |

## US-SEC01-016 - Session and credentials: sign-in rate limit with one message, and second factor

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-016-01 (AC-SEC-PLT-39) | Given repeated sign-in or reset requests, when the limit is passed, then they are limited; the answer is the same whether or not the account exists. | TC-SEC01-016-S01 (security) | Proposed |
| AC-SEC01-016-02 (AC-SEC-PLT-42) | Given a Platform Super Admin or Tenant Admin, when they sign in, then a second proof from the authenticator app is required at every sign-in (L-D4); no text message and no recovery codes in Phase 1. | TC-SEC01-016-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-016-P01 | alternative flow | API | Whether Platform Support and Viewer also need a second factor is open (Appendix B B-10). |

## US-SEC01-017 - Audit and logging: sensitive fields masked in replies and logs

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-017-01 (AC-SEC-PLT-09) | Given a response or a log line that carries a sensitive field (face template, API key secret, password hash, second-factor secret, tokens), when it is produced, then the field is masked or left out. | TC-SEC01-017-S01 (security) | Proposed |
| AC-SEC01-017-02 (AC-SEC-PLT-48) | Given the logs of a test run, when they are scanned, then no secret, image, face template or unmasked sensitive value is present. | TC-SEC01-017-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-017-P01 | alternative flow | API | A new reply shape is checked by the field-list test. |

## US-SEC01-018 - Audit and logging: audit writer, events and tamper detection

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-018-01 (AC-SEC-PLT-45) | Given the audit log, when a past entry is changed or removed, then the change is detected; only the retention job deletes. | TC-SEC01-018-S01 (security) | Proposed |
| AC-SEC01-018-02 (AC-SEC-PLT-47) | Given a sign-in (success or failure), a refusal, an administrator action or a privilege change, when it happens, then an entry with who, what, when and result is written. | TC-SEC01-018-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-018-P01 | alternative flow | API | Audit retention (12 months in the HLD) differs from the log store retention of 3 months (Appendix B B-12). |

## US-SEC01-019 - Audit and logging: alerts, one log store and an incident plan

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-019-01 (AC-SEC-PLT-49) | Given repeated failed sign-ins or unusual key use passing the stated threshold, when it happens, then an alert is raised to the named owner. | TC-SEC01-019-S01 (security) | Proposed |
| AC-SEC01-019-02 (AC-SEC-PLT-50) | Given the logs of every service, when the settings are read, then they go to one store, cannot be changed by the services that write them, and are kept for 3 months (T-D4). | TC-SEC01-019-S02 (security) | Proposed |
| AC-SEC01-019-03 (AC-SEC-PLT-51) | Given a suspected security event, when the team needs to act, then a short written plan names the owner, steps, contacts and evidence to keep, and it was walked through once before go-live. | TC-SEC01-019-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-019-P01 | alternative flow | API | The log store is needed from EPIC-API-08 (INTERNAL-TBD-Future; assumed interface: one log store per environment, write-only for services). |

## US-SEC01-020 - Configuration and delivery: encrypted transport and storage

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-020-01 (AC-SEC-PLT-05) | Given any request over plain HTTP, when it reaches the entry point, then it is redirected or refused; secure transport settings are on for the database, cache and outside calls. | TC-SEC01-020-S01 (security) | Proposed |
| AC-SEC01-020-02 (AC-SEC-PLT-06) | Given stored business data and backups, when the storage settings are read, then encryption at rest is on and keys are held in a key service. | TC-SEC01-020-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-020-P01 | alternative flow | API | The TLS version is open: 1.3 against 1.2 or higher (Appendix B B-7). |

## US-SEC01-021 - Configuration and delivery: header set, cross-origin allow-list and no-store

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-021-01 (AC-SEC-PLT-10) | Given a response that carries sensitive data (sign-in, personal data, keys, exports), when it is returned, then it tells browsers and proxies not to store it. | TC-SEC01-021-S01 (security) | Proposed |
| AC-SEC01-021-02 (AC-SEC-PLT-25) | Given any response, when its headers are read, then the project's header set is present (content policy, no content-type guessing, frame protection, referrer policy, transport policy). | TC-SEC01-021-S02 (security) | Proposed |
| AC-SEC01-021-03 (AC-SEC-PLT-26) | Given a request from an origin that is not on the allow-list, when it is made, then it is refused. | TC-SEC01-021-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-021-P01 | alternative flow | API | The exact header set is to be confirmed in the LLD (Appendix B B-15). |

## US-SEC01-022 - Configuration and delivery: closed production profile, settings and container

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-022-01 (AC-SEC-PLT-27) | Given the production configuration, when it is inspected, then there are no default credentials and no debug or documentation endpoints. | TC-SEC01-022-S01 (security) | Proposed |
| AC-SEC01-022-02 (AC-SEC-PLT-29) | Given the repository, when it is searched, then no production value is stored; each environment reads its own settings. | TC-SEC01-022-S02 (security) | Proposed |
| AC-SEC01-022-03 (AC-SEC-PLT-30) | Given a running service or container, when its settings are read, then it does not run as the administrator user and holds only the cloud permissions it needs (no wildcard permissions). | TC-SEC01-022-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-022-P01 | alternative flow | API | No wildcard permissions. |

## US-SEC01-023 - Configuration and delivery: secrets scan, dependency audit, lock files and component list

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-023-01 (AC-SEC-PLT-08) | Given the repository, build images, test fixtures and logs, when they are scanned, then no secret, key, token or password is found. | TC-SEC01-023-S01 (security) | Proposed |
| AC-SEC01-023-02 (AC-SEC-PLT-31) | Given a build, when the dependency audit runs, then known critical and high findings that have a fix stop the build; findings without a fix are logged with a reason. | TC-SEC01-023-S02 (security) | Proposed |
| AC-SEC01-023-03 (AC-SEC-PLT-32) | Given the dependency files, when they are read, then versions are locked and updates are done on a schedule. | TC-SEC01-023-S03 (security) | Proposed |
| AC-SEC01-023-04 (AC-SEC-PLT-33) | Given a release, when asked, then the list of all components, direct and indirect, with versions is available for that exact release. | TC-SEC01-023-S04 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-023-P01 | alternative flow | API | A finding with no fix does not stop the build. |

## US-SEC01-024 - Configuration and delivery: trusted build chain and checked model files

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-024-01 (AC-SEC-PLT-34) | Given a build, when dependencies are installed, then they come only from the approved registry, are installed from the lock file, and a package whose hash or signature does not match stops the build; model files are checked by hash after fetch. | TC-SEC01-024-S01 (security) | Proposed |
| AC-SEC01-024-02 (AC-SEC-PLT-35) | Given the pipeline, when its settings are read, then the main line is protected, the person who writes a change is not the only one who can release it, build runners are isolated, and pipeline secrets are held in the secret service. | TC-SEC01-024-S02 (security) | Proposed |
| AC-SEC01-024-03 (AC-SEC-PLT-43) | Given a change to the main line, when it is merged, then it was reviewed and the release image was built by the pipeline. | TC-SEC01-024-S03 (security) | Proposed |
| AC-SEC01-024-04 (AC-SEC-PLT-44) | Given a model file, when it is fetched and at start-up, then its checksum is checked and a changed file is refused. | TC-SEC01-024-S04 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-024-P01 | alternative flow | API | Pipeline secrets are in the secret service. |

## US-SEC01-025 - Configuration and delivery: threat notes for the risky flows

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-025-01 (AC-SEC-PLT-22) | Given the sign-in, API key, tenant switch, deletion and terminal-link flows, when the design is reviewed, then a short threat note exists with the abuse cases and the controls that answer them. | TC-SEC01-025-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-025-P01 | alternative flow | API | Reviewed again when a flow changes. |

## US-SEC01-026 - Error handling: one standard failure body

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-026-01 (AC-SEC-PLT-28) | Given any failure, when the server answers, then the body is the standard failure body without stack, query, path or library names. | TC-SEC01-026-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-026-P01 | alternative flow | API | Unexpected errors become SERVICE_UNAVAILABLE or a generic error. |
| TC-SEC01-026-C01 | contract | contract | C-SEC01-01: request and response shape (fields, types, status codes); extra fields refused |

## US-SEC01-027 - Error handling: outside calls time out, retry with back-off and stop on a breaker

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-027-01 (AC-SEC-PLT-52) | Given a slow or failing outside system (e-mail service, key service, infrared hook), when the server calls it, then the call times out, the failure is handled and no internal detail is returned. | TC-SEC01-027-S01 (security) | Proposed |
| AC-SEC01-027-02 (AC-SEC-PLT-53) | Given an outside system that fails or is slow and is called repeatedly, when retries happen, then each waits longer and they stop after a stated number, a breaker stops further calls for a stated time, and the number of calls at once is capped. | TC-SEC01-027-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-027-P01 | alternative flow | API | The infrared hook depends on EPIC-API-03 (INTERNAL-TBD-Future). |

## US-SEC01-028 - Security test set run per release

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-028-01 (AC-SEC-PLT-01) | Given a caller without the permission, when they call any protected route, then the server refuses with the standard error and writes a security-log entry. No route is open unless it is on the written public list (health check, sign-in, set-password, forgot-password, second-factor). | TC-SEC01-028-S01 (security) | Proposed |
| AC-SEC01-028-02 (AC-SEC-PLT-03) | Given a button hidden for a role (Platform Support 10002 and Viewer 20002 have no admin actions), when the same action is called directly on the API as that role, then it is refused. | TC-SEC01-028-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-SEC01-028-P01 | alternative flow | API | A module that lacks a control records it as INTERNAL-TBD-Future in its section 15. |

### Security cases added by S23 (letter S, with the @owasp tag)

#### Abuse cases

This epic owns no route of its own; the routes it uses are covered by the abuse cases of their owner epic and by the route sweep of EPIC-SEC-01.


#### Route sweep and company-scope manifest (TC-SEC01-028-S03)

Case TC-SEC01-028-S03 | kind sweep | layer API (pytest with httpx) | Proposed

One test reads the route list below and sends the same hostile strings (NUL and control characters, header break, markup, SQL quote, very long, template syntax) in the path, the query and the body of every route. No route may answer 5xx or show a stack, a query or a library name. A new route is covered by adding it to the list. A route with an identifier in the path is also listed with the test that proves its company limit, or the reason that none applies.

92 routes from the contracts of the 25 epics.

| Contract | Method and path | Owner epic | Id in path | Company-scope proof |
|---|---|---|---|---|
| C-API01-01 | POST /v1/faces/enroll | EPIC-API-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API02-01 | POST /v1/faces/verify | EPIC-API-02 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API02-02 | POST /v1/faces/identify | EPIC-API-02 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API03-01 | POST /v1/faces/liveness | EPIC-API-03 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API03-02 | POST /v1/sessions/challenge | EPIC-API-03 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API04-03 | GET /admin/v1/sites/{id}/policy | EPIC-API-04 | yes | TC-API04-007-S06 |
| C-API04-04 | PUT /admin/v1/sites/{id}/policy | EPIC-API-04 | yes | TC-API04-007-S06 |
| C-API04-05 | POST /v1/faces/inspect-frame | EPIC-API-04 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API05-03 | POST /v1/faces/{verify|identify|liveness|enroll} | EPIC-API-05 | yes | TC-API05-015-S03 |
| C-API05-07 | POST /v1/api-keys | EPIC-API-05 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API05-08 | GET /v1/telemetry/logs | EPIC-API-05 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API05-09 | GET /openapi.json | EPIC-API-05 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API05-10 | GET /docs | EPIC-API-05 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API05-11 | POST /v1/faces/{verify|identify} | EPIC-API-05 | yes | TC-API05-015-S03 |
| C-API05-13 | PUT /admin/v1/webhook | EPIC-API-05 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API05-14 | GET /admin/v1/webhook-deliveries | EPIC-API-05 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API06-05 | POST /v1/faces/{verify|identify|liveness} | EPIC-API-06 | yes | TC-API06-011-S07 |
| C-API06-06 | POST /admin/v1/reports | EPIC-API-06 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API06-07 | GET /admin/v1/reports/{id} | EPIC-API-06 | yes | TC-API06-011-S07 |
| C-API06-08 | GET /admin/v1/reports/{id}/download | EPIC-API-06 | yes | TC-API06-011-S07 |
| C-API06-09 | POST /admin/v1/reports/schedules | EPIC-API-06 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API06-10 | DELETE /admin/v1/reports/schedules/{id} | EPIC-API-06 | yes | TC-API06-011-S07 |
| C-API07-01 | DELETE /v1/faces/{external_user_id} | EPIC-API-07 | yes | TC-API07-013-S06 |
| C-API07-02 | DELETE /admin/v1/employees/{employee_id} | EPIC-API-07 | yes | TC-API07-013-S06 |
| C-API08-01 | GET /health/live | EPIC-API-08 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API08-02 | GET /health/ready | EPIC-API-08 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-API08-03 | GET /metrics | EPIC-API-08 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-LGN01-01 | POST /admin/v1/auth/login | EPIC-LGN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-LGN01-02 | POST /admin/v1/auth/mfa | EPIC-LGN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-LGN01-03 | POST /admin/v1/accounts/{user_id}/unlock | EPIC-LGN-01 | yes | TC-LGN01-023-S06 |
| C-LGN01-04 | POST /admin/v1/auth/refresh | EPIC-LGN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-LGN01-05 | POST /admin/v1/auth/logout | EPIC-LGN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-LGN01-06 | POST /admin/v1/auth/links/check | EPIC-LGN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-LGN01-07 | POST /admin/v1/auth/set-password | EPIC-LGN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-LGN01-08 | POST /admin/v1/auth/mfa/setup | EPIC-LGN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-LGN01-09 | POST /admin/v1/auth/mfa/register | EPIC-LGN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-LGN01-10 | POST /admin/v1/auth/reset-requests | EPIC-LGN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-LGN01-11 | POST /admin/v1/auth/reset-requests/{request_id}/approve | EPIC-LGN-01 | yes | TC-LGN01-023-S06 |
| C-PLT01-01 | GET /admin/v1/tenants | EPIC-PLT-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-PLT01-02 | POST /admin/v1/tenants | EPIC-PLT-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-PLT01-03 | POST /admin/v1/tenants/{tenant_id}/suspend | EPIC-PLT-01 | yes | TC-PLT01-014-S07 |
| C-PLT01-04 | POST /admin/v1/tenants/{tenant_id}/reactivate | EPIC-PLT-01 | yes | TC-PLT01-014-S07 |
| C-PLT01-05 | POST /admin/v1/tenants/{tenant_id}/offboard | EPIC-PLT-01 | yes | TC-PLT01-014-S07 |
| C-PLT01-06 | POST /admin/v1/tenants/{tenant_id}/invitation/resend | EPIC-PLT-01 | yes | TC-PLT01-014-S07 |
| C-PLT02-01 | GET /admin/v1/tenants/{tenant_id} | EPIC-PLT-02 | yes | TC-PLT02-012-S09 |
| C-PLT02-02 | GET /admin/v1/tenants/picker | EPIC-PLT-02 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-PLT02-03 | PUT /admin/v1/tenants/{tenant_id}/limits-and-features | EPIC-PLT-02 | yes | TC-PLT02-012-S09 |
| C-PLT03-03 | GET /admin/v1/overview | EPIC-PLT-03 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-PLT04-01 | GET /admin/v1/platform-users | EPIC-PLT-04 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-PLT04-02 | POST /admin/v1/platform-users | EPIC-PLT-04 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-PLT04-03 | POST /admin/v1/platform-users/{user_id}/resend-invitation | EPIC-PLT-04 | yes | TC-PLT04-016-S10 |
| C-PLT04-04 | POST /admin/v1/platform-users/{user_id}/unlock | EPIC-PLT-04 | yes | TC-PLT04-016-S10 |
| C-PLT04-05 | PATCH /admin/v1/platform-users/{user_id} | EPIC-PLT-04 | yes | TC-PLT04-016-S10 |
| C-PLT04-06 | DELETE /admin/v1/platform-users/{user_id} | EPIC-PLT-04 | yes | TC-PLT04-016-S10 |
| C-PLT04-07 | GET /admin/v1/platform-audit | EPIC-PLT-04 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN01-01 | GET /v1/telemetry/summary | EPIC-TEN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN01-03 | GET /admin/v1/kpis | EPIC-TEN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN01-05 | GET /admin/v1/kpis/series?format=csv | EPIC-TEN-01 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN02-01 | GET /admin/v1/employees | EPIC-TEN-02 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN02-03 | PATCH /admin/v1/employees/{employee_id} | EPIC-TEN-02 | yes | TC-TEN02-012-S11 |
| C-TEN03-01 | POST /admin/v1/employees | EPIC-TEN-03 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN03-02 | POST /admin/v1/employees/{employee_id}/photos | EPIC-TEN-03 | yes | TC-TEN03-011-S11 |
| C-TEN03-03 | POST /admin/v1/employees/bulk | EPIC-TEN-03 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN03-04 | GET /admin/v1/jobs/{job_id} | EPIC-TEN-03 | yes | TC-TEN03-011-S11 |
| C-TEN04-01 | GET /admin/v1/sites | EPIC-TEN-04 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN04-02 | POST /admin/v1/sites | EPIC-TEN-04 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN04-04 | PATCH /admin/v1/sites/{site_id} | EPIC-TEN-04 | yes | TC-TEN04-012-S12 |
| C-TEN05-01 | GET /admin/v1/api-keys | EPIC-TEN-05 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN05-02 | POST /admin/v1/api-keys | EPIC-TEN-05 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN05-03 | DELETE /admin/v1/api-keys/{id} | EPIC-TEN-05 | yes | TC-TEN05-014-S11 |
| C-TEN05-04 | GET /v1/api-keys | EPIC-TEN-05 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN05-06 | DELETE /v1/api-keys/{key_id} | EPIC-TEN-05 | yes | TC-TEN05-014-S11 |
| C-TEN06-01 | GET /admin/v1/policy | EPIC-TEN-06 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN06-02 | PUT /admin/v1/policy | EPIC-TEN-06 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN07-01 | GET /admin/v1/logs | EPIC-TEN-07 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN07-02 | GET /admin/v1/logs/{check_id} | EPIC-TEN-07 | yes | TC-TEN07-015-S10 |
| C-TEN07-03 | GET /admin/v1/logs?format=csv | EPIC-TEN-07 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN08-01 | GET /admin/v1/usage | EPIC-TEN-08 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN08-02 | GET /admin/v1/usage?format=csv | EPIC-TEN-08 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN09-01 | GET /admin/v1/users | EPIC-TEN-09 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN09-02 | POST /admin/v1/users | EPIC-TEN-09 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN09-03 | POST /admin/v1/users/{id}/invitation/resend | EPIC-TEN-09 | yes | TC-TEN09-009-S09 |
| C-TEN09-04 | DELETE /admin/v1/users/{id}/invitation | EPIC-TEN-09 | yes | TC-TEN09-009-S09 |
| C-TEN09-05 | POST /admin/v1/users/{id}/reset-mfa | EPIC-TEN-09 | yes | TC-TEN09-009-S09 |
| C-TEN09-06 | POST /admin/v1/auth/invitation/redeem | EPIC-TEN-09 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN10-01 | GET /admin/v1/kpis/parameters | EPIC-TEN-10 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN10-02 | GET /admin/v1/kpis/evaluations | EPIC-TEN-10 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN10-03 | GET /admin/v1/kpis/series | EPIC-TEN-10 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN10-04 | GET /admin/v1/kpis/{panel}?format=csv | EPIC-TEN-10 | yes | TC-TEN10-008-S09 |
| C-TEN10-05 | GET /v1/telemetry/parameters | EPIC-TEN-10 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN10-06 | GET /v1/telemetry/evaluations | EPIC-TEN-10 | no | no id of a tenant in the path; the tenant comes from the credential |
| C-TEN10-07 | GET /v1/telemetry/series | EPIC-TEN-10 | no | no id of a tenant in the path; the tenant comes from the credential |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Every route has a guard or is on the five-route public list; a refusal is logged | AC-SEC-PLT-01 | TC-SEC01-001-S01, TC-SEC01-028-S01 | `@owasp A01 AC-SEC-PLT-01  (Every route has a guard or is on the five-route pu)` |
| A01 | Route inventory test fails when a route has no guard and is not public | AC-SEC-PLT-01 | TC-SEC01-001-S01, TC-SEC01-028-S01 | `@owasp A01 AC-SEC-PLT-01  (Route inventory test fails when a route has no gua)` |
| A01 | Tenant filter on every query; tenant comes from the credential, never the body | AC-SEC-PLT-02 | TC-SEC01-002-S01 | `@owasp A01 AC-SEC-PLT-02  (Tenant filter on every query; tenant comes from th)` |
| A01 | Row-level security is the second lock under the repository filter | AC-SEC-PLT-02 | TC-SEC01-002-S01 | `@owasp A01 AC-SEC-PLT-02  (Row-level security is the second lock under the re)` |
| A01 | Role check on the route itself, so a hidden button is not the only protection | AC-SEC-PLT-03 | TC-SEC01-003-S01, TC-SEC01-028-S02 | `@owasp A01 AC-SEC-PLT-03  (Role check on the route itself, so a hidden button)` |
| A01 | Role change applies on the next request (role read every request) | AC-SEC-PLT-04 | TC-SEC01-004-S01 | `@owasp A01 AC-SEC-PLT-04  (Role change applies on the next request (role read)` |
| A01 | An error inside a security check ends in refusal (second code of the criterion) | AC-SEC-PLT-23 | TC-SEC01-001-S02 | `@owasp A01 AC-SEC-PLT-23  (An error inside a security check ends in refusal ()` |
| A02 | Plain HTTP is redirected or refused; secure link settings for database, cache and outside calls | AC-SEC-PLT-05 | TC-SEC01-020-S01 | `@owasp A02 AC-SEC-PLT-05  (Plain HTTP is redirected or refused; secure link s)` |
| A02 | Encryption at rest is on and keys sit in a key service (evidence check) | AC-SEC-PLT-06 | TC-SEC01-020-S02 | `@owasp A02 AC-SEC-PLT-06  (Encryption at rest is on and keys sit in a key ser)` |
| A02 | Passwords stored as Argon2id hashes | AC-SEC-PLT-07 | TC-SEC01-013-S01 | `@owasp A02 AC-SEC-PLT-07  (Passwords stored as Argon2id hashes)` |
| A02 | API keys stored as SHA-256 hashes, secret shown once | AC-SEC-PLT-07 | TC-SEC01-013-S01 | `@owasp A02 AC-SEC-PLT-07  (API keys stored as SHA-256 hashes, secret shown on)` |
| A02 | No secret in repository, images, fixtures or logs | AC-SEC-PLT-08 | TC-SEC01-023-S01 | `@owasp A02 AC-SEC-PLT-08  (No secret in repository, images, fixtures or logs)` |
| A02 | Sensitive fields masked or left out of replies and log lines | AC-SEC-PLT-09 | TC-SEC01-017-S01 | `@owasp A02 AC-SEC-PLT-09  (Sensitive fields masked or left out of replies and)` |
| A02 | No-store on every response except health | AC-SEC-PLT-10 | TC-SEC01-021-S01 | `@owasp A02 AC-SEC-PLT-10  (No-store on every response except health)` |
| A02 | Tokens and one-time values from the secure random source only | AC-SEC-PLT-11 | TC-SEC01-013-S02 | `@owasp A02 AC-SEC-PLT-11  (Tokens and one-time values from the secure random )` |
| A02 | No secret or template in logs (second code of the criterion) | AC-SEC-PLT-48 | TC-SEC01-017-S02 | `@owasp A02 AC-SEC-PLT-48  (No secret or template in logs (second code of the )` |
| A03 | Every field checked by a strict request schema; the error names the field | AC-SEC-PLT-12 | TC-SEC01-005-S01 | `@owasp A03 AC-SEC-PLT-12  (Every field checked by a strict request schema; th)` |
| A03 | Parameterised queries only; search text escaped | AC-SEC-PLT-13 | TC-SEC01-006-S01 | `@owasp A03 AC-SEC-PLT-13  (Parameterised queries only; search text escaped)` |
| A03 | Text is shown as text; no raw HTML | AC-SEC-PLT-14 | TC-SEC01-007-S01 | `@owasp A03 AC-SEC-PLT-14  (Text is shown as text; no raw HTML)` |
| A03 | Image type read from content, size and name checked, decoded in memory only | AC-SEC-PLT-15 | TC-SEC01-008-S01 | `@owasp A03 AC-SEC-PLT-15  (Image type read from content, size and name checke)` |
| A03 | Sort and filter names must be on the allowed list | AC-SEC-PLT-16 | TC-SEC01-005-S02 | `@owasp A03 AC-SEC-PLT-16  (Sort and filter names must be on the allowed list)` |
| A03 | Line breaks removed from values that go into headers, logs and e-mail | AC-SEC-PLT-17 | TC-SEC01-006-S02 | `@owasp A03 AC-SEC-PLT-17  (Line breaks removed from values that go into heade)` |
| A03 | No shell and no command from input (static rule) | AC-SEC-PLT-18 | TC-SEC01-006-S03 | `@owasp A03 AC-SEC-PLT-18  (No shell and no command from input (static rule))` |
| A04 | Oversize image is refused with 413 before decoding (second code) | AC-SEC-PLT-15 | TC-SEC01-008-S01 | `@owasp A04 AC-SEC-PLT-15  (Oversize image is refused with 413 before decoding)` |
| A04 | Only allowed status changes | AC-SEC-PLT-19 | TC-SEC01-009-S01 | `@owasp A04 AC-SEC-PLT-19  (Only allowed status changes)` |
| A04 | A repeated action has no second effect (idempotency key) | AC-SEC-PLT-20 | TC-SEC01-010-S01 | `@owasp A04 AC-SEC-PLT-20  (A repeated action has no second effect (idempotenc)` |
| A04 | Size, page and rate limits with the standard error | AC-SEC-PLT-21 | TC-SEC01-011-S01 | `@owasp A04 AC-SEC-PLT-21  (Size, page and rate limits with the standard error)` |
| A04 | Threat note for the risky flows kept with the LLD (Appendix A) | AC-SEC-PLT-22 | TC-SEC01-025-S01 | `@owasp A04 AC-SEC-PLT-22  (Threat note for the risky flows kept with the LLD )` |
| A04 | A check that cannot decide refuses and never allows | AC-SEC-PLT-23 | TC-SEC01-001-S02 | `@owasp A04 AC-SEC-PLT-23  (A check that cannot decide refuses and never allow)` |
| A04 | Multi-write actions run in one unit of work and roll back as a whole | AC-SEC-PLT-24 | TC-SEC01-010-S02 | `@owasp A04 AC-SEC-PLT-24  (Multi-write actions run in one unit of work and ro)` |
| A05 | The project header set is added to every response | AC-SEC-PLT-25 | TC-SEC01-021-S02 | `@owasp A05 AC-SEC-PLT-25  (The project header set is added to every response)` |
| A05 | Origin allow-list from settings, no wildcard; unsafe methods need the console header | AC-SEC-PLT-26 | TC-SEC01-021-S03 | `@owasp A05 AC-SEC-PLT-26  (Origin allow-list from settings, no wildcard; unsa)` |
| A05 | Production profile: no default credentials, no debug, no documentation endpoints | AC-SEC-PLT-27 | TC-SEC01-022-S01 | `@owasp A05 AC-SEC-PLT-27  (Production profile: no default credentials, no deb)` |
| A05 | One standard failure body, no stack, query, path or library name | AC-SEC-PLT-28 | TC-SEC01-026-S01 | `@owasp A05 AC-SEC-PLT-28  (One standard failure body, no stack, query, path o)` |
| A05 | Settings only from the environment through config/; no production value in the repository | AC-SEC-PLT-29 | TC-SEC01-022-S02 | `@owasp A05 AC-SEC-PLT-29  (Settings only from the environment through config/)` |
| A05 | Container runs as a non-root user; no wildcard cloud permission | AC-SEC-PLT-30 | TC-SEC01-022-S03 | `@owasp A05 AC-SEC-PLT-30  (Container runs as a non-root user; no wildcard clo)` |
| A06 | Dependency audit: critical and high with a fix stop the build | AC-SEC-PLT-31 | TC-SEC01-023-S02 | `@owasp A06 AC-SEC-PLT-31  (Dependency audit: critical and high with a fix sto)` |
| A06 | Locked versions and a scheduled update | AC-SEC-PLT-32 | TC-SEC01-023-S03 | `@owasp A06 AC-SEC-PLT-32  (Locked versions and a scheduled update)` |
| A06 | Component list per release | AC-SEC-PLT-33 | TC-SEC01-023-S04 | `@owasp A06 AC-SEC-PLT-33  (Component list per release)` |
| A06 | Install only from the lock file with hashes from the approved registry | AC-SEC-PLT-34 | TC-SEC01-024-S01 | `@owasp A06 AC-SEC-PLT-34  (Install only from the lock file with hashes from t)` |
| A06 | Protected main line, two people, isolated runners, secrets in the secret service | AC-SEC-PLT-35 | TC-SEC01-024-S02 | `@owasp A06 AC-SEC-PLT-35  (Protected main line, two people, isolated runners,)` |
| A07 | Lock after 5 wrong sign-ins until an administrator unlocks | AC-SEC-PLT-36 | TC-SEC01-014-S01 | `@owasp A07 AC-SEC-PLT-36  (Lock after 5 wrong sign-ins until an administrator)` |
| A07 | Password of 12 characters, not one of the last 5 | AC-SEC-PLT-37 | TC-SEC01-014-S02 | `@owasp A07 AC-SEC-PLT-37  (Password of 12 characters, not one of the last 5)` |
| A07 | Reset and invitation link works once, 7 days, resend cancels the earlier | AC-SEC-PLT-37 | TC-SEC01-014-S02 | `@owasp A07 AC-SEC-PLT-37  (Reset and invitation link works once, 7 days, rese)` |
| A07 | Idle 15 minutes, token 15 minutes, refresh 8 hours rotating, server-side sign-out | AC-SEC-PLT-38 | TC-SEC01-015-S01 | `@owasp A07 AC-SEC-PLT-38  (Idle 15 minutes, token 15 minutes, refresh 8 hours)` |
| A07 | Rate limit on sign-in and reset; one answer for unknown, wrong or locked account | AC-SEC-PLT-39 | TC-SEC01-016-S01 | `@owasp A07 AC-SEC-PLT-39  (Rate limit on sign-in and reset; one answer for un)` |
| A07 | Cookie HttpOnly, Secure, SameSite; new session value at sign-in | AC-SEC-PLT-40 | TC-SEC01-015-S02 | `@owasp A07 AC-SEC-PLT-40  (Cookie HttpOnly, Secure, SameSite; new session val)` |
| A07 | Common and breached passwords refused | AC-SEC-PLT-41 | TC-SEC01-014-S03 | `@owasp A07 AC-SEC-PLT-41  (Common and breached passwords refused)` |
| A07 | Authenticator-app code at every sign-in for the named roles | AC-SEC-PLT-42 | TC-SEC01-016-S02 | `@owasp A07 AC-SEC-PLT-42  (Authenticator-app code at every sign-in for the na)` |
| A08 | Image checked by content, never trusted by name (second code) | AC-SEC-PLT-15 | TC-SEC01-008-S01 | `@owasp A08 AC-SEC-PLT-15  (Image checked by content, never trusted by name (s)` |
| A08 | Model file hash checked after fetch (second code) | AC-SEC-PLT-34 | TC-SEC01-024-S01 | `@owasp A08 AC-SEC-PLT-34  (Model file hash checked after fetch (second code))` |
| A08 | Release cannot be made by the author alone (second code) | AC-SEC-PLT-35 | TC-SEC01-024-S02 | `@owasp A08 AC-SEC-PLT-35  (Release cannot be made by the author alone (second)` |
| A08 | Reviewed change; release image built only by the pipeline | AC-SEC-PLT-43 | TC-SEC01-024-S03 | `@owasp A08 AC-SEC-PLT-43  (Reviewed change; release image built only by the p)` |
| A08 | Model checksum checked at fetch and start-up; a changed file is refused | AC-SEC-PLT-44 | TC-SEC01-024-S04 | `@owasp A08 AC-SEC-PLT-44  (Model checksum checked at fetch and start-up; a ch)` |
| A08 | Hash-chained, append-only audit log; changes are detected | AC-SEC-PLT-45 | TC-SEC01-018-S01 | `@owasp A08 AC-SEC-PLT-45  (Hash-chained, append-only audit log; changes are d)` |
| A08 | Queue jobs are JSON with a schema; no pickle, no object types | AC-SEC-PLT-46 | TC-SEC01-012-S01 | `@owasp A08 AC-SEC-PLT-46  (Queue jobs are JSON with a schema; no pickle, no o)` |
| A09 | Role change is written to the audit log (second code) | AC-SEC-PLT-04 | TC-SEC01-004-S01 | `@owasp A09 AC-SEC-PLT-04  (Role change is written to the audit log (second co)` |
| A09 | Sign-ins, refusals, administrator actions, privilege changes are recorded | AC-SEC-PLT-47 | TC-SEC01-018-S02 | `@owasp A09 AC-SEC-PLT-47  (Sign-ins, refusals, administrator actions, privile)` |
| A09 | Log scan finds no secret, image or template | AC-SEC-PLT-48 | TC-SEC01-017-S02 | `@owasp A09 AC-SEC-PLT-48  (Log scan finds no secret, image or template)` |
| A09 | Alert on repeated failed sign-ins or unusual key use | AC-SEC-PLT-49 | TC-SEC01-019-S01 | `@owasp A09 AC-SEC-PLT-49  (Alert on repeated failed sign-ins or unusual key u)` |
| A09 | Alert rules exist with an owner and a threshold | AC-SEC-PLT-49 | TC-SEC01-019-S01 | `@owasp A09 AC-SEC-PLT-49  (Alert rules exist with an owner and a threshold)` |
| A09 | One write-only log store, 3 months kept | AC-SEC-PLT-50 | TC-SEC01-019-S02 | `@owasp A09 AC-SEC-PLT-50  (One write-only log store, 3 months kept)` |
| A09 | Written incident plan walked through once before go-live | AC-SEC-PLT-51 | TC-SEC01-019-S03 | `@owasp A09 AC-SEC-PLT-51  (Written incident plan walked through once before g)` |
| A10 | Outside calls time out; no internal detail in the answer | AC-SEC-PLT-52 | TC-SEC01-027-S01 | `@owasp A10 AC-SEC-PLT-52  (Outside calls time out; no internal detail in the )` |
| A10 | Growing retry waits with a stop, a breaker, and a cap on calls at once | AC-SEC-PLT-53 | TC-SEC01-027-S02 | `@owasp A10 AC-SEC-PLT-53  (Growing retry waits with a stop, a breaker, and a )` |

## Baseline controls and their cases (S23)

Each control of the secure coding baseline v0.1. A control marked N/A has no case; the reason is in the baseline.

| Control | Applies | Criterion | Cases |
|---|---|---|---|
| SC-A01-01 | Yes | AC-SEC-PLT-01 | TC-SEC01-001-S01, TC-SEC01-028-S01 |
| SC-A01-02 | Yes | AC-SEC-PLT-02 | TC-SEC01-002-S01 |
| SC-A01-03 | Yes | AC-SEC-PLT-03 | TC-SEC01-003-S01, TC-SEC01-028-S02 |
| SC-A01-04 | N/A - no item in FDAPI waits for a named holder; an invitation is held by its one-time lin | - | - |
| SC-A01-05 | Yes | AC-SEC-PLT-04 | TC-SEC01-004-S01 |
| SC-A02-01 | Yes | AC-SEC-PLT-05 | TC-SEC01-020-S01 |
| SC-A02-02 | Yes | AC-SEC-PLT-06 | TC-SEC01-020-S02 |
| SC-A02-03 | Yes | AC-SEC-PLT-07 | TC-SEC01-013-S01 |
| SC-A02-04 | Yes | AC-SEC-PLT-08 | TC-SEC01-023-S01 |
| SC-A02-05 | Yes | AC-SEC-PLT-09 | TC-SEC01-017-S01 |
| SC-A02-06 | Yes | AC-SEC-PLT-10 | TC-SEC01-021-S01 |
| SC-A02-07 | Yes | AC-SEC-PLT-11 | TC-SEC01-013-S02 |
| SC-A03-01 | Yes | AC-SEC-PLT-12 | TC-SEC01-005-S01 |
| SC-A03-02 | Yes | AC-SEC-PLT-13 | TC-SEC01-006-S01 |
| SC-A03-03 | Yes | AC-SEC-PLT-14 | TC-SEC01-007-S01 |
| SC-A03-04 | Yes | AC-SEC-PLT-15 | TC-SEC01-008-S01 |
| SC-A03-05 | Yes | AC-SEC-PLT-16 | TC-SEC01-005-S02 |
| SC-A03-06 | Yes | AC-SEC-PLT-17 | TC-SEC01-006-S02 |
| SC-A03-07 | Yes | AC-SEC-PLT-18 | TC-SEC01-006-S03 |
| SC-A04-01 | Yes | AC-SEC-PLT-19 | TC-SEC01-009-S01 |
| SC-A04-02 | Yes | AC-SEC-PLT-20 | TC-SEC01-010-S01 |
| SC-A04-03 | Yes | AC-SEC-PLT-21 | TC-SEC01-011-S01 |
| SC-A04-04 | Yes | AC-SEC-PLT-22 | TC-SEC01-025-S01 |
| SC-A04-05 | Yes | AC-SEC-PLT-23 | TC-SEC01-001-S02 |
| SC-A04-06 | Yes | AC-SEC-PLT-24 | TC-SEC01-010-S02 |
| SC-A05-01 | Yes | AC-SEC-PLT-25 | TC-SEC01-021-S02 |
| SC-A05-02 | Yes | AC-SEC-PLT-26 | TC-SEC01-021-S03 |
| SC-A05-03 | Yes | AC-SEC-PLT-27 | TC-SEC01-022-S01 |
| SC-A05-04 | Yes | AC-SEC-PLT-28 | TC-SEC01-026-S01 |
| SC-A05-05 | Yes | AC-SEC-PLT-29 | TC-SEC01-022-S02 |
| SC-A05-06 | Yes | AC-SEC-PLT-30 | TC-SEC01-022-S03 |
| SC-A06-01 | Yes | AC-SEC-PLT-31 | TC-SEC01-023-S02 |
| SC-A06-02 | Yes | AC-SEC-PLT-32 | TC-SEC01-023-S03 |
| SC-A06-03 | Yes | AC-SEC-PLT-33 | TC-SEC01-023-S04 |
| SC-A06-04 | Yes | AC-SEC-PLT-34 | TC-SEC01-024-S01 |
| SC-A06-05 | Yes | AC-SEC-PLT-35 | TC-SEC01-024-S02 |
| SC-A07-01 | Yes | AC-SEC-PLT-36 | TC-SEC01-014-S01 |
| SC-A07-02 | Yes | AC-SEC-PLT-37 | TC-SEC01-014-S02 |
| SC-A07-03 | Yes | AC-SEC-PLT-38 | TC-SEC01-015-S01 |
| SC-A07-04 | Yes | AC-SEC-PLT-39 | TC-SEC01-016-S01 |
| SC-A07-05 | N/A - single sign-on is optional and not in Phase 1 (Q-IAM-01 open); revisit if ABC asks f | - | - |
| SC-A07-06 | Yes | AC-SEC-PLT-40 | TC-SEC01-015-S02 |
| SC-A07-07 | Yes | AC-SEC-PLT-41 | TC-SEC01-014-S03 |
| SC-A07-08 | Yes | AC-SEC-PLT-42 | TC-SEC01-016-S02 |
| SC-A08-01 | Yes | AC-SEC-PLT-43 | TC-SEC01-024-S03 |
| SC-A08-02 | Yes | AC-SEC-PLT-44 | TC-SEC01-024-S04 |
| SC-A08-03 | Yes | AC-SEC-PLT-45 | TC-SEC01-018-S01 |
| SC-A08-04 | N/A - FDAPI signs no documents | - | - |
| SC-A08-05 | N/A - the console loads no script or style from another origin; fonts and charts are self- | - | - |
| SC-A08-06 | Yes | AC-SEC-PLT-46 | TC-SEC01-012-S01 |
| SC-A08-07 | N/A - FDAPI sends and receives no callbacks or webhooks; the terminal passes the answer on | - | - |
| SC-A09-01 | Yes | AC-SEC-PLT-47 | TC-SEC01-018-S02 |
| SC-A09-02 | Yes | AC-SEC-PLT-48 | TC-SEC01-017-S02 |
| SC-A09-03 | Yes | AC-SEC-PLT-49 | TC-SEC01-019-S01 |
| SC-A09-04 | Yes | AC-SEC-PLT-50 | TC-SEC01-019-S02 |
| SC-A09-05 | Yes | AC-SEC-PLT-51 | TC-SEC01-019-S03 |
| SC-A10-01 | N/A - no feature fetches an address given by a user; bulk upload takes files, not links | - | - |
| SC-A10-02 | Yes | AC-SEC-PLT-52 | TC-SEC01-027-S01 |
| SC-A10-03 | Yes | AC-SEC-PLT-53 | TC-SEC01-027-S02 |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

