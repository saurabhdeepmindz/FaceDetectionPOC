# Test cases - EPIC-API-08 EPIC-API-08 Deployment and tenancy - User stories (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 15 |
| Acceptance criteria | 33 |
| Criteria with at least one proposed case | 33 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 51 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 2 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-API08-001 - Health and metrics calls

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-001-01 (AC-SEC-API-08-07) | Probe and metrics routes. Given a caller outside the platform network, when it requests `/metrics`, then it is refused; `/health/live` and `/health/ready` answer with a status only, with no version, setting or dependency detail. | TC-API08-001-S01 (security) | Proposed |
| AC-API08-001-02 (AC-SEC-API-08-17) | Standard failure body. Given any failure at start-up or in a call, when the server answers, then the body is the standard failure body without stack, path, setting or secret. | TC-API08-001-S02 (security) | Proposed |

## US-API08-002 - Tenants are kept apart on every call

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-002-01 (AC-API-08-01) | Tenants kept apart. Given tenants A and B in the cloud service, when each calls the device and console APIs with its own credential, then each sees only its own employees, logs, keys and figures, and no call of A returns data of B. | TC-API08-002-J01 (unit), TC-API08-002-P01 (API) | Proposed |
| AC-API08-002-02 (AC-SEC-API-08-01) | Tenant comes from the credential. Given a key or session of tenant A, when the request carries another tenant's id in the path, query or body, then the id is ignored or refused and only tenant A's data is touched. | TC-API08-002-S01 (security) | Proposed |
| AC-API08-002-03 (AC-SEC-API-08-02) | Row-level safety net. Given a repository query written without the tenant filter, when it runs against the database, then row-level security returns no row of another tenant. | TC-API08-002-S02 (security) | Proposed |

## US-API08-003 - Cache entries and stored objects are tenant-prefixed

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-003-01 (AC-SEC-API-08-03) | Cache and storage are tenant-prefixed. Given any cache entry or object path, when it is listed, then it starts with the tenant; a key of tenant A cannot read an entry of tenant B. | TC-API08-003-S01 (security) | Proposed |

## US-API08-004 - Cloud service in India with managed, closed data stores

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-004-01 (AC-API-08-02) | Data centre in India. Given the production cloud service, when its configuration is inspected, then the application, database, cache and backups are all in a data centre in India; the exact region follows Q-011 (the HLD assumes Mumbai). | TC-API08-004-J01 (unit), TC-API08-004-P01 (API) | Proposed |
| AC-API08-004-02 (AC-API-08-04) | Managed database and cache, secured access. Given the cloud set-up, when the database and cache are reached from outside the application network, then the connection is refused; only the application zone reaches them. | TC-API08-004-J02 (unit), TC-API08-004-P02 (API) | Proposed |
| AC-API08-004-03 (AC-SEC-API-08-04) | Only the load balancer is public. Given a scan from the internet, when it probes the cloud set-up, then only the load balancer answers; database, cache and tasks accept traffic from the application zone only. | TC-API08-004-S01 (security) | Proposed |

## US-API08-005 - Closed production configuration and encryption settings

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-005-01 (AC-SEC-API-08-05) | Production configuration is closed. Given the production configuration, when it is inspected, then there are no default credentials outside the sandbox tenant, documentation endpoints are off, and containers run as a non-root user with least-privilege cloud roles. | TC-API08-005-S01 (security) | Proposed |
| AC-API08-005-02 (AC-SEC-API-08-06) | Encryption settings. Given the cloud storage, when the settings are read, then database, backups and object storage are encrypted with managed keys, and transport is secure at the edge, to the database and to the cache. | TC-API08-005-S02 (security) | Proposed |

## US-API08-006 - Scale out with load without session state

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-006-01 (AC-API-08-03) | Scale with load. Given the service runs on about 2 instances, when load rises to the rush level in a load test, then more instances start (up to 6 or 8) and checks continue without failures, and when load falls the number returns to about 2. | TC-API08-006-J01 (unit), TC-API08-006-P01 (API) | Proposed |

## US-API08-007 - Confirm the hosting provider and region

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-007-01 (AC-API-08-05) | Provider and region confirmed. Given the production go-live is planned, when ABC's answer to Q-011 (country and preferred cloud) is on file, then the provider and region used equal that answer; otherwise the assumption is recorded as open. | TC-API08-007-E01 (end-to-end), TC-API08-007-P01 (API) | Proposed |

## US-API08-008 - One-command on-premise package that needs no outside connection

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-008-01 (AC-API-08-06) | One-command install. Given a clean customer server of the reference size (8 cores, 16 GB), when the install command is run once, then all services start and `/health/ready` reports ready. | TC-API08-008-J01 (unit), TC-API08-008-P01 (API) | Proposed |
| AC-API08-008-02 (AC-API-08-07) | No outside connection. Given the server has no outside network, when it is installed, started and used to enrol, verify and identify, then everything works because all recognition models are inside the package. | TC-API08-008-J02 (unit), TC-API08-008-P02 (API) | Proposed |
| AC-API08-008-03 (AC-SEC-API-08-12) | Encrypted local data. Given the on-premise server, when its storage settings are read, then the database disk and backups are encrypted; the install guide states who sets it up. | TC-API08-008-S01 (security) | Proposed |

## US-API08-009 - Signed update bundle and checked model files

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-009-01 (AC-SEC-API-08-08) | Signed update bundle. Given an update bundle that is unsigned or has been changed, when the customer installs it, then the install is refused and nothing changes. | TC-API08-009-S01 (security) | Proposed |
| AC-API08-009-02 (AC-SEC-API-08-09) | Model files are checked. Given a model file that has been changed, when the service starts, then the start is refused with a clear message; the hash of each model is checked at start. | TC-API08-009-S02 (security) | Proposed |
| AC-API08-009-03 (AC-SEC-API-08-10) | Components list per release. Given a release, when asked, then a list of all components and versions of the package exists for that release, and the image scan found no critical or high finding with a fix. | TC-API08-009-S03 (security) | Proposed |

## US-API08-010 - Same features in both delivery modes and same security controls

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-010-01 (AC-API-08-09) | Same features in both modes. Given the same release in the cloud and on-premise, when the route list of the generated OpenAPI file and the console menus are compared, then they are identical; only settings differ. | TC-API08-010-E01 (end-to-end), TC-API08-010-P01 (API) | Proposed |
| AC-API08-010-02 (AC-SEC-API-08-11) | Same security controls. Given the on-premise instance, when the security tests of the cloud run against it, then the same refusals, tenant checks and error bodies result. | TC-API08-010-S01 (security) | Proposed |

## US-API08-011 - Reference server load run

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-011-01 (AC-API-08-08) | Reference size sustains the target. Given the reference server, when the load test of EPIC-API-09 runs, then the measured checks per second and response times are reported against the target of 15 to 25 checks a second; the figure is a target until measured. | TC-API08-011-E01 (end-to-end), TC-API08-011-P01 (API) | Proposed |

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

## US-API08-013 - Secrets come from the secret store and never from code

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-013-01 (AC-API-08-12) | No secret in code. Given the repository and the images, when they are scanned for the database address, cache address, admin master key and certificates, then none is found; values arrive from the secret store or equivalent. | TC-API08-013-J01 (unit), TC-API08-013-P01 (API) | Proposed |
| AC-API08-013-02 (AC-API-08-13) | Missing secret stops the start. Given a required secret is absent, when the service starts, then it stops with a clear message and never runs with a default. | TC-API08-013-J02 (unit), TC-API08-013-P02 (API) | Proposed |
| AC-API08-013-03 (AC-API-08-14) | Rotated secret applies without a rebuild. Given a secret is replaced in the store, when the service is restarted, then the new value is used and no image is rebuilt. | TC-API08-013-J03 (unit), TC-API08-013-P03 (API) | Proposed |
| AC-API08-013-04 (AC-SEC-API-08-13) | No secret in repository, image or logs. Given the repository, the build images, test fixtures and logs, when they are scanned, then no secret, key, token or password is found; `.env.example` holds names only. | TC-API08-013-S01 (security) | Proposed |

## US-API08-014 - Record a change of a threshold or limit

Type BE | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-014-01 (AC-SEC-API-08-16) | A configuration change is recorded. Given a change of a threshold or limit in production, when it is made, then the change is recorded (who, what, when) in the release or change record. | TC-API08-014-S01 (security) | Proposed |

## US-API08-015 - Hosting-mode test pack

Type INT | workflow none (no IA workflow drawn for this module) | screens -

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-API08-015-01 (AC-API-08-03) | Scale with load. Given the service runs on about 2 instances, when load rises to the rush level in a load test, then more instances start (up to 6 or 8) and checks continue without failures, and when load falls the number returns to about 2. | TC-API08-015-E01 (end-to-end), TC-API08-015-P01 (API) | Proposed |
| AC-API08-015-02 (AC-API-08-06) | One-command install. Given a clean customer server of the reference size (8 cores, 16 GB), when the install command is run once, then all services start and `/health/ready` reports ready. | TC-API08-015-E02 (end-to-end), TC-API08-015-P02 (API) | Proposed |

