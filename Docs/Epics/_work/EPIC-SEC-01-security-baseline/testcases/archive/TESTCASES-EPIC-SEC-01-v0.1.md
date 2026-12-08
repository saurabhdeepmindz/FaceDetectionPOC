# Test cases - EPIC-SEC-01 EPIC-SEC-01 Security baseline (platform epic) - User stories (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 28 |
| Acceptance criteria | 55 |
| Criteria with at least one proposed case | 55 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 55 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 0 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-SEC01-001 - Access control: guards on every route, public list and refuse when a check fails

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-001-01 (AC-SEC-PLT-01) | Given a caller without the permission, when they call any protected route, then the server refuses with the standard error and writes a security-log entry. No route is open unless it is on the written public list (health check, sign-in, set-password, forgot-password, second-factor). | TC-SEC01-001-S01 (security) | Proposed |
| AC-SEC01-001-02 (AC-SEC-PLT-23) | Given an error inside a security check (permission lookup, token check, key check), when the request is handled, then it is refused with the standard error, never allowed. | TC-SEC01-001-S02 (security) | Proposed |

## US-SEC01-002 - Access control: tenant scope and record isolation

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-002-01 (AC-SEC-PLT-02) | Given a signed-in user, when they change an ID in the request to another user's or another tenant's record, then the record is not returned or changed. | TC-SEC01-002-S01 (security) | Proposed |

## US-SEC01-003 - Access control: hidden buttons are refused on direct calls

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-003-01 (AC-SEC-PLT-03) | Given a button hidden for a role (Platform Support 10002 and Viewer 20002 have no admin actions), when the same action is called directly on the API as that role, then it is refused. | TC-SEC01-003-S01 (security) | Proposed |

## US-SEC01-004 - Access control: a role change applies at once and is audited

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-004-01 (AC-SEC-PLT-04) | Given a role or permission change, when the user makes their next request, then the new rights apply, and the change is in the audit log with who, what and when. | TC-SEC01-004-S01 (security) | Proposed |

## US-SEC01-005 - Input handling: every field is checked by a request schema

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-005-01 (AC-SEC-PLT-12) | Given a request with a wrong type, length, format or range in any field, when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | TC-SEC01-005-S01 (security) | Proposed |
| AC-SEC01-005-02 (AC-SEC-PLT-16) | Given a sort or filter name that is not on the list, when it is sent, then it is refused. | TC-SEC01-005-S02 (security) | Proposed |

## US-SEC01-006 - Input handling: hostile text, line breaks and operating-system commands

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-006-01 (AC-SEC-PLT-13) | Given hostile strings (quote, comment, statement separator) in any field or search, when they are sent, then they are treated as plain text and no query is altered. | TC-SEC01-006-S01 (security) | Proposed |
| AC-SEC01-006-02 (AC-SEC-PLT-17) | Given a value with line-break characters in a field that is written to a response header, a log line or an e-mail header, when it is used, then the line breaks are removed or encoded and no extra header, log entry or e-mail recipient appears. | TC-SEC01-006-S02 (security) | Proposed |
| AC-SEC01-006-03 (AC-SEC-PLT-18) | Given the code, when it is scanned, then no operating-system command is started from input and no shell is used; where a command is unavoidable, the arguments are fixed or whitelisted. | TC-SEC01-006-S03 (security) | Proposed |

## US-SEC01-007 - Input handling: text from users is shown as text on every screen

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-007-01 (AC-SEC-PLT-14) | Given text that contains markup or script, when it is shown on any screen, then it is shown as text and does not run. | TC-SEC01-007-S01 (security) | Proposed |

## US-SEC01-008 - Input handling: images are checked by content and not stored

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-008-01 (AC-SEC-PLT-15) | Given an image with a wrong type (by content, not name), too large, an unsafe name or damaged, when it is uploaded, then it is refused (413 for oversize) and an accepted image is processed in memory and not stored. | TC-SEC01-008-S01 (security) | Proposed |

## US-SEC01-009 - Input handling: only allowed status changes

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-009-01 (AC-SEC-PLT-19) | Given an item in any status (tenant: active, suspended, offboarded; API key: active, revoked), when a change that is not an allowed transition is requested, then it is refused and the status is unchanged. | TC-SEC01-009-S01 (security) | Proposed |

## US-SEC01-010 - Input handling: repeat has no second effect; failed multi-step actions are undone

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-010-01 (AC-SEC-PLT-20) | Given an action sent twice (double click, retry, replay) such as enrol, create tenant, create key or bulk upload, when the second arrives, then it has no second effect. | TC-SEC01-010-S01 (security) | Proposed |
| AC-SEC01-010-02 (AC-SEC-PLT-24) | Given an action with several writes (offboarding, bulk enrolment, deletion), when a step fails, then every earlier write of that action is undone and the caller gets the standard error. | TC-SEC01-010-S02 (security) | Proposed |

## US-SEC01-011 - Input handling: size, page and rate limits

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-011-01 (AC-SEC-PLT-21) | Given a request beyond the stated size, page size or rate, when it is sent, then it is refused or limited with the standard error. | TC-SEC01-011-S01 (security) | Proposed |

## US-SEC01-012 - Input handling: background jobs accept plain data only

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-012-01 (AC-SEC-PLT-46) | Given a background job read from the queue, when it is read, then only plain data with a schema is accepted and no code or object type comes from the input. | TC-SEC01-012-S01 (security) | Proposed |

## US-SEC01-013 - Session and credentials: secrets stored as salted hashes and tokens from a secure random source

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-013-01 (AC-SEC-PLT-07) | Given the database after a password or API key is saved, when the stored value is read, then it is a salted hash, never the original. | TC-SEC01-013-S01 (security) | Proposed |
| AC-SEC01-013-02 (AC-SEC-PLT-11) | Given a token, session value, reset link or one-time value, when it is created, then it comes from the platform's secure random source and is long enough to be guessed only by chance; a non-secure random call in security code is refused by the static rule. | TC-SEC01-013-S02 (security) | Proposed |

## US-SEC01-014 - Session and credentials: lock-out, password rules and password list

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-014-01 (AC-SEC-PLT-36) | Given 5 wrong sign-ins in a row, when another is tried, then the account is locked until an administrator unlocks it (T-D2). | TC-SEC01-014-S01 (security) | Proposed |
| AC-SEC01-014-02 (AC-SEC-PLT-37) | Given a new password that is shorter than 12 characters or repeats one of the last 5, when it is set, then it is refused; a reset or invitation link works once, expires after 7 days (T-D8), and a resend cancels the earlier link. | TC-SEC01-014-S02 (security) | Proposed |
| AC-SEC01-014-03 (AC-SEC-PLT-41) | Given a new password that is on the list of common or breached passwords, when it is set, then it is refused with the standard error and the rule is stated to the user (list source to be confirmed). | TC-SEC01-014-S03 (security) | Proposed |

## US-SEC01-015 - Session and credentials: session life, refresh rotation and cookies

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-015-01 (AC-SEC-PLT-38) | Given an idle session (15 minutes, T-D2) or an access token older than 15 minutes with no valid 8-hour refresh, when a request arrives, then it is refused; sign-out ends the session on the server; each refresh value is replaced by a new one. | TC-SEC01-015-S01 (security) | Proposed |
| AC-SEC01-015-02 (AC-SEC-PLT-40) | Given a cookie that holds a session value, when it is set, then it is not readable by page scripts, is sent only over secure transport and is not sent on cross-site requests; and given a successful sign-in, then a new session value is issued and the old one no longer works. | TC-SEC01-015-S02 (security) | Proposed |

## US-SEC01-016 - Session and credentials: sign-in rate limit with one message, and second factor

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-016-01 (AC-SEC-PLT-39) | Given repeated sign-in or reset requests, when the limit is passed, then they are limited; the answer is the same whether or not the account exists. | TC-SEC01-016-S01 (security) | Proposed |
| AC-SEC01-016-02 (AC-SEC-PLT-42) | Given a Platform Super Admin or Tenant Admin, when they sign in, then a second proof from the authenticator app is required at every sign-in (L-D4); no text message and no recovery codes in Phase 1. | TC-SEC01-016-S02 (security) | Proposed |

## US-SEC01-017 - Audit and logging: sensitive fields masked in replies and logs

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-017-01 (AC-SEC-PLT-09) | Given a response or a log line that carries a sensitive field (face template, API key secret, password hash, second-factor secret, tokens), when it is produced, then the field is masked or left out. | TC-SEC01-017-S01 (security) | Proposed |
| AC-SEC01-017-02 (AC-SEC-PLT-48) | Given the logs of a test run, when they are scanned, then no secret, image, face template or unmasked sensitive value is present. | TC-SEC01-017-S02 (security) | Proposed |

## US-SEC01-018 - Audit and logging: audit writer, events and tamper detection

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-018-01 (AC-SEC-PLT-45) | Given the audit log, when a past entry is changed or removed, then the change is detected; only the retention job deletes. | TC-SEC01-018-S01 (security) | Proposed |
| AC-SEC01-018-02 (AC-SEC-PLT-47) | Given a sign-in (success or failure), a refusal, an administrator action or a privilege change, when it happens, then an entry with who, what, when and result is written. | TC-SEC01-018-S02 (security) | Proposed |

## US-SEC01-019 - Audit and logging: alerts, one log store and an incident plan

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-019-01 (AC-SEC-PLT-49) | Given repeated failed sign-ins or unusual key use passing the stated threshold, when it happens, then an alert is raised to the named owner. | TC-SEC01-019-S01 (security) | Proposed |
| AC-SEC01-019-02 (AC-SEC-PLT-50) | Given the logs of every service, when the settings are read, then they go to one store, cannot be changed by the services that write them, and are kept for 3 months (T-D4). | TC-SEC01-019-S02 (security) | Proposed |
| AC-SEC01-019-03 (AC-SEC-PLT-51) | Given a suspected security event, when the team needs to act, then a short written plan names the owner, steps, contacts and evidence to keep, and it was walked through once before go-live. | TC-SEC01-019-S03 (security) | Proposed |

## US-SEC01-020 - Configuration and delivery: encrypted transport and storage

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-020-01 (AC-SEC-PLT-05) | Given any request over plain HTTP, when it reaches the entry point, then it is redirected or refused; secure transport settings are on for the database, cache and outside calls. | TC-SEC01-020-S01 (security) | Proposed |
| AC-SEC01-020-02 (AC-SEC-PLT-06) | Given stored business data and backups, when the storage settings are read, then encryption at rest is on and keys are held in a key service. | TC-SEC01-020-S02 (security) | Proposed |

## US-SEC01-021 - Configuration and delivery: header set, cross-origin allow-list and no-store

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-021-01 (AC-SEC-PLT-10) | Given a response that carries sensitive data (sign-in, personal data, keys, exports), when it is returned, then it tells browsers and proxies not to store it. | TC-SEC01-021-S01 (security) | Proposed |
| AC-SEC01-021-02 (AC-SEC-PLT-25) | Given any response, when its headers are read, then the project's header set is present (content policy, no content-type guessing, frame protection, referrer policy, transport policy). | TC-SEC01-021-S02 (security) | Proposed |
| AC-SEC01-021-03 (AC-SEC-PLT-26) | Given a request from an origin that is not on the allow-list, when it is made, then it is refused. | TC-SEC01-021-S03 (security) | Proposed |

## US-SEC01-022 - Configuration and delivery: closed production profile, settings and container

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-022-01 (AC-SEC-PLT-27) | Given the production configuration, when it is inspected, then there are no default credentials and no debug or documentation endpoints. | TC-SEC01-022-S01 (security) | Proposed |
| AC-SEC01-022-02 (AC-SEC-PLT-29) | Given the repository, when it is searched, then no production value is stored; each environment reads its own settings. | TC-SEC01-022-S02 (security) | Proposed |
| AC-SEC01-022-03 (AC-SEC-PLT-30) | Given a running service or container, when its settings are read, then it does not run as the administrator user and holds only the cloud permissions it needs (no wildcard permissions). | TC-SEC01-022-S03 (security) | Proposed |

## US-SEC01-023 - Configuration and delivery: secrets scan, dependency audit, lock files and component list

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-023-01 (AC-SEC-PLT-08) | Given the repository, build images, test fixtures and logs, when they are scanned, then no secret, key, token or password is found. | TC-SEC01-023-S01 (security) | Proposed |
| AC-SEC01-023-02 (AC-SEC-PLT-31) | Given a build, when the dependency audit runs, then known critical and high findings that have a fix stop the build; findings without a fix are logged with a reason. | TC-SEC01-023-S02 (security) | Proposed |
| AC-SEC01-023-03 (AC-SEC-PLT-32) | Given the dependency files, when they are read, then versions are locked and updates are done on a schedule. | TC-SEC01-023-S03 (security) | Proposed |
| AC-SEC01-023-04 (AC-SEC-PLT-33) | Given a release, when asked, then the list of all components, direct and indirect, with versions is available for that exact release. | TC-SEC01-023-S04 (security) | Proposed |

## US-SEC01-024 - Configuration and delivery: trusted build chain and checked model files

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-024-01 (AC-SEC-PLT-34) | Given a build, when dependencies are installed, then they come only from the approved registry, are installed from the lock file, and a package whose hash or signature does not match stops the build; model files are checked by hash after fetch. | TC-SEC01-024-S01 (security) | Proposed |
| AC-SEC01-024-02 (AC-SEC-PLT-35) | Given the pipeline, when its settings are read, then the main line is protected, the person who writes a change is not the only one who can release it, build runners are isolated, and pipeline secrets are held in the secret service. | TC-SEC01-024-S02 (security) | Proposed |
| AC-SEC01-024-03 (AC-SEC-PLT-43) | Given a change to the main line, when it is merged, then it was reviewed and the release image was built by the pipeline. | TC-SEC01-024-S03 (security) | Proposed |
| AC-SEC01-024-04 (AC-SEC-PLT-44) | Given a model file, when it is fetched and at start-up, then its checksum is checked and a changed file is refused. | TC-SEC01-024-S04 (security) | Proposed |

## US-SEC01-025 - Configuration and delivery: threat notes for the risky flows

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-025-01 (AC-SEC-PLT-22) | Given the sign-in, API key, tenant switch, deletion and terminal-link flows, when the design is reviewed, then a short threat note exists with the abuse cases and the controls that answer them. | TC-SEC01-025-S01 (security) | Proposed |

## US-SEC01-026 - Error handling: one standard failure body

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-026-01 (AC-SEC-PLT-28) | Given any failure, when the server answers, then the body is the standard failure body without stack, query, path or library names. | TC-SEC01-026-S01 (security) | Proposed |

## US-SEC01-027 - Error handling: outside calls time out, retry with back-off and stop on a breaker

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-027-01 (AC-SEC-PLT-52) | Given a slow or failing outside system (e-mail service, key service, infrared hook), when the server calls it, then the call times out, the failure is handled and no internal detail is returned. | TC-SEC01-027-S01 (security) | Proposed |
| AC-SEC01-027-02 (AC-SEC-PLT-53) | Given an outside system that fails or is slow and is called repeatedly, when retries happen, then each waits longer and they stop after a stated number, a breaker stops further calls for a stated time, and the number of calls at once is capped. | TC-SEC01-027-S02 (security) | Proposed |

## US-SEC01-028 - Security test set run per release

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-028-01 (AC-SEC-PLT-01) | Given a caller without the permission, when they call any protected route, then the server refuses with the standard error and writes a security-log entry. No route is open unless it is on the written public list (health check, sign-in, set-password, forgot-password, second-factor). | TC-SEC01-028-S01 (security) | Proposed |
| AC-SEC01-028-02 (AC-SEC-PLT-03) | Given a button hidden for a role (Platform Support 10002 and Viewer 20002 have no admin actions), when the same action is called directly on the API as that role, then it is refused. | TC-SEC01-028-S02 (security) | Proposed |

