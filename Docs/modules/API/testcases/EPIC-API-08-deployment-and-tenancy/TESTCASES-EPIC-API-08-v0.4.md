# Test cases - EPIC-API-08 EPIC-API-08 Deployment and tenancy - User stories (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 15 |
| Acceptance criteria | 33 |
| Criteria with at least one proposed case | 33 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 94 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 2 |
| Functional cases added by S21: error and edge | 27 |
| Functional cases added by S21: contract | 6 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 0 |
| Security cases added by S23: control 3, abuse 7, sweep 0, status matrix 0 | 10 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-API08-001 - Health and metrics calls

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-001-01 (AC-SEC-API-08-07) | Probe and metrics routes. Given a caller outside the platform network, when it requests `/metrics`, then it is refused; `/health/live` and `/health/ready` answer with a status only, with no version, setting or dependency detail. | TC-API08-001-S01 (security) | Proposed |
| AC-API08-001-02 (AC-SEC-API-08-17) | Standard failure body. Given any failure at start-up or in a call, when the server answers, then the body is the standard failure body without stack, path, setting or secret. | TC-API08-001-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-001-P01 | alternative flow | API | A dependency is down: `/health/ready` answers 503 with the standard failure body. |
| TC-API08-001-P02 | alternative flow | API | Cold start of a container: the ready probe stays not ready until the models are loaded. |
| TC-API08-001-P03 | alternative flow | API | `/metrics` called from outside the platform network: refused. |
| TC-API08-001-P04 | named error | API | SERVICE_UNAVAILABLE: Dependency down or models not loaded -> 503, standard body, no detail |
| TC-API08-001-P05 | named error | API | UNAUTHORIZED / FORBIDDEN: Metrics from outside -> Refused, logged |
| TC-API08-001-C01 | contract | contract | C-API08-01: request and response shape (fields, types, status codes); extra fields refused |
| TC-API08-001-C02 | contract | contract | C-API08-02: request and response shape (fields, types, status codes); extra fields refused |
| TC-API08-001-C03 | contract | contract | C-API08-03: request and response shape (fields, types, status codes); extra fields refused |

## US-API08-002 - Tenants are kept apart on every call

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-002-01 (AC-API-08-01) | Tenants kept apart. Given tenants A and B in the cloud service, when each calls the device and console APIs with its own credential, then each sees only its own employees, logs, keys and figures, and no call of A returns data of B. | TC-API08-002-J01 (unit), TC-API08-002-P01 (API) | Proposed |
| AC-API08-002-02 (AC-SEC-API-08-01) | Tenant comes from the credential. Given a key or session of tenant A, when the request carries another tenant's id in the path, query or body, then the id is ignored or refused and only tenant A's data is touched. | TC-API08-002-S01 (security) | Proposed |
| AC-API08-002-03 (AC-SEC-API-08-02) | Row-level safety net. Given a repository query written without the tenant filter, when it runs against the database, then row-level security returns no row of another tenant. | TC-API08-002-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-002-P02 | alternative flow | API | A repository query written without the filter: row-level security still returns nothing of another tenant. |
| TC-API08-002-P03 | alternative flow | API | Platform Super Admin acts across tenants: the tenant comes from the route and the audit entry names it. |

## US-API08-003 - Cache entries and stored objects are tenant-prefixed

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-003-01 (AC-SEC-API-08-03) | Cache and storage are tenant-prefixed. Given any cache entry or object path, when it is listed, then it starts with the tenant; a key of tenant A cannot read an entry of tenant B. | TC-API08-003-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-003-P01 | alternative flow | API | A call without a tenant is refused by the builder. |
| TC-API08-003-C01 | contract | contract | C-API08-04: request and response shape (fields, types, status codes); extra fields refused |

## US-API08-004 - Cloud service in India with managed, closed data stores

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-004-01 (AC-API-08-02) | Data centre in India. Given the production cloud service, when its configuration is inspected, then the application, database, cache and backups are all in a data centre in India; the exact region follows Q-011 (the HLD assumes Mumbai). | TC-API08-004-J01 (unit), TC-API08-004-P01 (API) | Proposed |
| AC-API08-004-02 (AC-API-08-04) | Managed database and cache, secured access. Given the cloud set-up, when the database and cache are reached from outside the application network, then the connection is refused; only the application zone reaches them. | TC-API08-004-J02 (unit), TC-API08-004-P02 (API) | Proposed |
| AC-API08-004-03 (AC-SEC-API-08-04) | Only the load balancer is public. Given a scan from the internet, when it probes the cloud set-up, then only the load balancer answers; database, cache and tasks accept traffic from the application zone only. | TC-API08-004-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-004-P03 | alternative flow | API | Provider or region not yet confirmed: the HLD assumption (AWS Mumbai) is used and marked open (Q-011). |

## US-API08-005 - Closed production configuration and encryption settings

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-005-01 (AC-SEC-API-08-05) | Production configuration is closed. Given the production configuration, when it is inspected, then there are no default credentials outside the sandbox tenant, documentation endpoints are off, and containers run as a non-root user with least-privilege cloud roles. | TC-API08-005-S01 (security) | Proposed |
| AC-API08-005-02 (AC-SEC-API-08-06) | Encryption settings. Given the cloud storage, when the settings are read, then database, backups and object storage are encrypted with managed keys, and transport is secure at the edge, to the database and to the cache. | TC-API08-005-S02 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-005-P01 | alternative flow | API | A default credential is found outside the sandbox tenant: the release stops. |

## US-API08-006 - Scale out with load without session state

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-006-01 (AC-API-08-03) | Scale with load. Given the service runs on about 2 instances, when load rises to the rush level in a load test, then more instances start (up to 6 or 8) and checks continue without failures, and when load falls the number returns to about 2. | TC-API08-006-J01 (unit), TC-API08-006-P01 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-006-P02 | alternative flow | API | One instance stops during a rush: others carry on. |
| TC-API08-006-P03 | alternative flow | API | Autoscaling rules and the services that scale are decided after the load test (Appendix B B-02). |

## US-API08-007 - Confirm the hosting provider and region

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-007-01 (AC-API-08-05) | Provider and region confirmed. Given the production go-live is planned, when ABC's answer to Q-011 (country and preferred cloud) is on file, then the provider and region used equal that answer; otherwise the assumption is recorded as open. | TC-API08-007-E01 (end-to-end), TC-API08-007-P01 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-007-P02 | alternative flow | API | No answer yet: the assumption stays open and is listed. |

## US-API08-008 - One-command on-premise package that needs no outside connection

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-008-01 (AC-API-08-06) | One-command install. Given a clean customer server of the reference size (8 cores, 16 GB), when the install command is run once, then all services start and `/health/ready` reports ready. | TC-API08-008-J01 (unit), TC-API08-008-P01 (API) | Proposed |
| AC-API08-008-02 (AC-API-08-07) | No outside connection. Given the server has no outside network, when it is installed, started and used to enrol, verify and identify, then everything works because all recognition models are inside the package. | TC-API08-008-J02 (unit), TC-API08-008-P02 (API) | Proposed |
| AC-API08-008-03 (AC-SEC-API-08-12) | Encrypted local data. Given the on-premise server, when its storage settings are read, then the database disk and backups are encrypted; the install guide states who sets it up. | TC-API08-008-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-008-P03 | alternative flow | API | Nothing at start-up may need an outside address: certificate checks, model fetch, time source, mail (Appendix B B-04). |
| TC-API08-008-P04 | alternative flow | API | The single server is a single point of failure; a second server is a customer decision. |

## US-API08-009 - Signed update bundle and checked model files

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-009-01 (AC-SEC-API-08-08) | Signed update bundle. Given an update bundle that is unsigned or has been changed, when the customer installs it, then the install is refused and nothing changes. | TC-API08-009-S01 (security) | Proposed |
| AC-API08-009-02 (AC-SEC-API-08-09) | Model files are checked. Given a model file that has been changed, when the service starts, then the start is refused with a clear message; the hash of each model is checked at start. | TC-API08-009-S02 (security) | Proposed |
| AC-API08-009-03 (AC-SEC-API-08-10) | Components list per release. Given a release, when asked, then a list of all components and versions of the package exists for that release, and the image scan found no critical or high finding with a fix. | TC-API08-009-S03 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-009-P01 | alternative flow | API | Unsigned or changed bundle: install refused, nothing changes. |
| TC-API08-009-P02 | alternative flow | API | Changed model file: start refused with a clear message. |
| TC-API08-009-P03 | named error | API | BUNDLE_REFUSED: Unsigned or changed bundle -> Install stops, nothing changes |
| TC-API08-009-C01 | contract | contract | C-API08-06: request and response shape (fields, types, status codes); extra fields refused |

## US-API08-010 - Same features in both delivery modes and same security controls

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-010-01 (AC-API-08-09) | Same features in both modes. Given the same release in the cloud and on-premise, when the route list of the generated OpenAPI file and the console menus are compared, then they are identical; only settings differ. | TC-API08-010-E01 (end-to-end), TC-API08-010-P01 (API) | Proposed |
| AC-API08-010-02 (AC-SEC-API-08-11) | Same security controls. Given the on-premise instance, when the security tests of the cloud run against it, then the same refusals, tenant checks and error bodies result. | TC-API08-010-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-010-P02 | alternative flow | API | Only settings may differ between modes. |

## US-API08-011 - Reference server load run

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-011-01 (AC-API-08-08) | Reference size sustains the target. Given the reference server, when the load test of EPIC-API-09 runs, then the measured checks per second and response times are reported against the target of 15 to 25 checks a second; the figure is a target until measured. | TC-API08-011-E01 (end-to-end), TC-API08-011-P01 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-011-P02 | alternative flow | API | The figure is a target until measured. |

## US-API08-012 - Thresholds and limits come from settings and bad values stop the start

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-012-01 (AC-API-08-10) | Change without a code change. Given a new value for the recognition threshold, live-person pass mark, a presence limit or the request limit, when it is set in configuration and the service reads it, then the new value applies without a new build or code change. (server side; the stored policy values of EPIC-TEN-06 and EPIC-PLT-02 are separate). | TC-API08-012-J01 (unit), TC-API08-012-P01 (API) | Proposed |
| AC-API08-012-02 (AC-API-08-11) | Bad values are refused. Given a value that is missing, not a number or out of its allowed range, when the service starts, then it refuses to start and names the setting. | TC-API08-012-J02 (unit), TC-API08-012-P02 (API) | Proposed |
| AC-API08-012-03 (AC-SEC-API-08-14) | Settings only from configuration. Given the code, when it is checked, then settings are read only in the configuration folder; no production value is stored in the repository. | TC-API08-012-S01 (security) | Proposed |
| AC-API08-012-04 (AC-SEC-API-08-15) | Limits cannot be switched off in production. Given the production profile, when the request limit, size limit or bulk limit is set to zero, unlimited or disabled, then the service refuses to start. | TC-API08-012-S02 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-API08-012-V01 | Each setting: Present, a number, inside its allowed range -> Start refused naming the setting | Proposed |
| TC-API08-012-V02 | Request limit, size limit, bulk limit (production): Not zero, not unlimited -> Start refused | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-012-P03 | alternative flow | API | A value is missing, not a number or out of range: the service refuses to start and names the setting. |
| TC-API08-012-P04 | alternative flow | API | Whether a restart is needed is open (Appendix B B-06). |
| TC-API08-012-P05 | named error | API | START_REFUSED: Missing, bad or unlimited value -> Service does not start; standard message, no secret |
| TC-API08-012-C01 | contract | contract | C-API08-05: request and response shape (fields, types, status codes); extra fields refused |

## US-API08-013 - Secrets come from the secret store and never from code

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-013-01 (AC-API-08-12) | No secret in code. Given the repository and the images, when they are scanned for the database address, cache address, admin master key and certificates, then none is found; values arrive from the secret store or equivalent. | TC-API08-013-J01 (unit), TC-API08-013-P01 (API) | Proposed |
| AC-API08-013-02 (AC-API-08-13) | Missing secret stops the start. Given a required secret is absent, when the service starts, then it stops with a clear message and never runs with a default. | TC-API08-013-J02 (unit), TC-API08-013-P02 (API) | Proposed |
| AC-API08-013-03 (AC-API-08-14) | Rotated secret applies without a rebuild. Given a secret is replaced in the store, when the service is restarted, then the new value is used and no image is rebuilt. | TC-API08-013-J03 (unit), TC-API08-013-P03 (API) | Proposed |
| AC-API08-013-04 (AC-SEC-API-08-13) | No secret in repository, image or logs. Given the repository, the build images, test fixtures and logs, when they are scanned, then no secret, key, token or password is found; `.env.example` holds names only. | TC-API08-013-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-013-P04 | alternative flow | API | On-premise secret store: container secrets or a file with owner-only rights (Appendix B B-08). |
| TC-API08-013-P05 | alternative flow | API | The 'admin master key' is not defined elsewhere (Appendix B B-07). |

## US-API08-014 - Record a change of a threshold or limit

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-014-01 (AC-SEC-API-08-16) | A configuration change is recorded. Given a change of a threshold or limit in production, when it is made, then the change is recorded (who, what, when) in the release or change record. | TC-API08-014-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-014-P01 | alternative flow | API | A change outside the process is found at the next start by comparing settings with the last record. |

## US-API08-015 - Hosting-mode test pack

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-015-01 (AC-API-08-03) | Scale with load. Given the service runs on about 2 instances, when load rises to the rush level in a load test, then more instances start (up to 6 or 8) and checks continue without failures, and when load falls the number returns to about 2. | TC-API08-015-E01 (end-to-end), TC-API08-015-P01 (API) | Proposed |
| AC-API08-015-02 (AC-API-08-06) | One-command install. Given a clean customer server of the reference size (8 cores, 16 GB), when the install command is run once, then all services start and `/health/ready` reports ready. | TC-API08-015-E02 (end-to-end), TC-API08-015-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-API08-015-P03 | alternative flow | API | A test fails: the release is not promoted. |

### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-API08-015-S01 | A03: N/A |  | `@owasp A03   (N/A)` |
| TC-API08-015-S02 | A07: N/A |  | `@owasp A07   (N/A)` |
| TC-API08-015-S03 | A10: N/A |  | `@owasp A10   (N/A)` |

#### Abuse cases for the routes of this epic

Routes: C-API08-01 GET /health/live; C-API08-02 GET /health/ready; C-API08-03 GET /metrics

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-API08-015-S04 | No credential | no key, an unknown key, a revoked key, or only a console cookie -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-API08-015-S05 | Wrong role or scope | a key without the scope of the route (the scope list of the route decides) -> 403 and nothing is changed (A01). |
| TC-API08-015-S06 | Wrong company | a key of tenant DMO02 calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-API08-015-S07 | Forged id in the path | These routes carry no id in the path; the case then checks the ids and filters in the query and the body the same way (A01). |
| TC-API08-015-S08 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-API08-015-S09 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-API08-015-S10 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Tenant comes from the credential; a tenant id in path, query or body is ignored or refused | AC-SEC-API-08-01 | TC-API08-002-S01 | `@owasp A01 AC-SEC-API-08-01  (Tenant comes from the credential; a tenant id in p)` |
| A01 | Row-level security is the second lock when a query has no tenant filter | AC-SEC-API-08-02 | TC-API08-002-S02 | `@owasp A01 AC-SEC-API-08-02  (Row-level security is the second lock when a query)` |
| A01 | Cache keys and object paths start with the tenant; tenant A cannot read tenant B's entry | AC-SEC-API-08-03 | TC-API08-003-S01 | `@owasp A01 AC-SEC-API-08-03  (Cache keys and object paths start with the tenant;)` |
| A01 | `/metrics` is refused outside the platform network | AC-SEC-API-08-07 | TC-API08-001-S01 | `@owasp A01 AC-SEC-API-08-07  (`/metrics` is refused outside the platform network)` |
| A01 | The on-premise instance gives the same refusals and tenant checks as the cloud | AC-SEC-API-08-11 | TC-API08-010-S01 | `@owasp A01 AC-SEC-API-08-11  (The on-premise instance gives the same refusals an)` |
| A02 | Database, backups and object storage encrypted with managed keys; secure transport at edge, database and cache | AC-SEC-API-08-06 | TC-API08-005-S02 | `@owasp A02 AC-SEC-API-08-06  (Database, backups and object storage encrypted wit)` |
| A02 | On-premise database disk and backups are encrypted; the guide says who sets it up | AC-SEC-API-08-12 | TC-API08-008-S01 | `@owasp A02 AC-SEC-API-08-12  (On-premise database disk and backups are encrypted)` |
| A02 | No secret in repository, images, fixtures or logs; secrets arrive from the store | AC-SEC-API-08-13 | TC-API08-013-S01 | `@owasp A02 AC-SEC-API-08-13  (No secret in repository, images, fixtures or logs;)` |
| A04 | A request, size or bulk limit set to zero, unlimited or disabled stops the start in production | AC-SEC-API-08-15 | TC-API08-012-S02 | `@owasp A04 AC-SEC-API-08-15  (A request, size or bulk limit set to zero, unlimit)` |
| A05 | Only the load balancer is public; database, cache and tasks accept the application zone only | AC-SEC-API-08-04 | TC-API08-004-S01 | `@owasp A05 AC-SEC-API-08-04  (Only the load balancer is public; database, cache )` |
| A05 | Production profile is closed: no default credentials, docs off, non-root, least privilege | AC-SEC-API-08-05 | TC-API08-005-S01 | `@owasp A05 AC-SEC-API-08-05  (Production profile is closed: no default credentia)` |
| A05 | `/health/live` and `/health/ready` answer with a status only; no version, setting or dependency detail | AC-SEC-API-08-07 | TC-API08-001-S01 | `@owasp A05 AC-SEC-API-08-07  (`/health/live` and `/health/ready` answer with a s)` |
| A05 | Same security controls and error bodies in the on-premise instance | AC-SEC-API-08-11 | TC-API08-010-S01 | `@owasp A05 AC-SEC-API-08-11  (Same security controls and error bodies in the on-)` |
| A05 | No secret value or setting in any failure body; `.env.example` holds names only | AC-SEC-API-08-13 | TC-API08-013-S01 | `@owasp A05 AC-SEC-API-08-13  (No secret value or setting in any failure body; `.)` |
| A05 | Settings are read only in the configuration folder; no production value in the repository | AC-SEC-API-08-14 | TC-API08-012-S01 | `@owasp A05 AC-SEC-API-08-14  (Settings are read only in the configuration folder)` |
| A05 | Any start-up or call failure gives the standard failure body without stack, path, setting or secret | AC-SEC-API-08-17 | TC-API08-001-S02 | `@owasp A05 AC-SEC-API-08-17  (Any start-up or call failure gives the standard fa)` |
| A06 | Components list per release; image scan has no critical or high finding with a fix | AC-SEC-API-08-10 | TC-API08-009-S03 | `@owasp A06 AC-SEC-API-08-10  (Components list per release; image scan has no cri)` |
| A08 | An unsigned or changed update bundle is refused and nothing changes | AC-SEC-API-08-08 | TC-API08-009-S01 | `@owasp A08 AC-SEC-API-08-08  (An unsigned or changed update bundle is refused an)` |
| A08 | A changed model file refuses the start with a clear message (hash checked at start) | AC-SEC-API-08-09 | TC-API08-009-S02 | `@owasp A08 AC-SEC-API-08-09  (A changed model file refuses the start with a clea)` |
| A09 | A change of a threshold or limit is recorded (who, what, when)  in the change record | AC-SEC-API-08-16 | TC-API08-014-S01 | `@owasp A09 AC-SEC-API-08-16  (A change of a threshold or limit is recorded (who,)` |
| A03 | N/A |  | TC-API08-015-S01 | `@owasp A03   (N/A)` |
| A07 | N/A |  | TC-API08-015-S02 | `@owasp A07   (N/A)` |
| A10 | N/A |  | TC-API08-015-S03 | `@owasp A10   (N/A)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

