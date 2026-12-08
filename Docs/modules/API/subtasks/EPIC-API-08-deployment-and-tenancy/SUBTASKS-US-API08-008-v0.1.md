# Sub-tasks US-API08-008: One-command on-premise package that needs no outside connection

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-008. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-008 One-command on-premise package that needs no outside connection (BE) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.8), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 12 |
| Criteria | 3 (2 functional, 1 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-008-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-008-01 | AC-API-08-06 | One-command install | Given a clean customer server of the reference size (8 cores, 16 GB), when the install command is run once, then all services start and `/health/ready` reports ready. | TC-API08-008-J01 and TC-API08-008-P01 | `test_preflight_service.py` `TestPreflightService` (008-BE-09) and `test_onprem_ready.py` `TestOnPremReady` (008-BE-10) | ST-API08-008-BE-02, ST-API08-008-BE-03, ST-API08-008-BE-05, ST-API08-008-BE-06, ST-API08-008-BE-07, ST-API08-008-BE-10, ST-API08-008-BE-11 |
| AC-API08-008-02 | AC-API-08-07 | No outside connection | Given the server has no outside network, when it is installed, started and used to enrol, verify and identify, then everything works because all recognition models are inside the package. | TC-API08-008-J02 and TC-API08-008-P02 | `test_preflight_service.py` `TestPreflightService` (008-BE-09) and `test_onprem_ready.py` `TestOnPremReady` (008-BE-10) | ST-API08-008-BE-02, ST-API08-008-BE-04, ST-API08-008-BE-11 |
| AC-API08-008-03 | AC-SEC-API-08-12 | {blue}Encrypted local data | Given the on-premise server, when its storage settings are read, then the database disk and backups are encrypted; the install guide states who sets it up. | TC-API08-008-S01 | `test_onprem_ready.py` `TestOnPremReady` (008-BE-10) | ST-API08-008-BE-06 |

The test-pack card of the story is **ST-API08-008-BE-10** (`backend/tests/api/test_onprem_ready.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `HealthService` | EPIC-API-06 | 008-BE-03 | Fakes in `*_fakes.py` (LLD 8.1) |
| `ModelIntegrityService` | EPIC-SEC-01 | 008-BE-03 | Fakes in `*_fakes.py` (LLD 8.1) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-008-BE-10 | J01, J02, P01, P02, S01 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-008-BE-09 | J01, J02 | The test file itself (see Test first). |
| 3 | ST-API08-008-BE-11 | P01, P02 | The test file itself (see Test first). |
| 4 | ST-API08-008-BE-05 | J01, P01 | `__init__.py` (PreflightService, BundleVerificationService) |
| 5 | ST-API08-008-BE-06 | J01, P01, S01 | `preflight_service.py` (PreflightService) |
| 6 | ST-API08-008-BE-07 | J01, P01 | `preflight_command.py` (PreflightCommand) |
| 7 | ST-API08-008-BE-01 | - | `docker-compose.yml` |
| 8 | ST-API08-008-BE-02 | J01, P01, J02, P02 | `compose.onprem.yml` |
| 9 | ST-API08-008-BE-03 | J01, P01 | `install.sh` |
| 10 | ST-API08-008-BE-04 | J02, P02 | `nginx.conf` |
| 11 | ST-API08-008-BE-08 | - | `structure.config.json` |
| 12 | ST-API08-008-IN-01 | - | `INSTALL-GUIDE.md` |

## 5. The sub-tasks

### ST-API08-008-BE-01 docker-compose.yml

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `docker-compose.yml` - Keep (12 lines: PostgreSQL pgvector and Redis for a laptop; not changed) |
| Classes and methods | The package uses its own file below so the laptop file stays simple |
| What to do | 1. Leave unchanged `docker-compose.yml` (12 lines: PostgreSQL pgvector and Redis for a laptop; not changed).<br>2. Write: The package uses its own file below so the laptop file stays simple. |
| Depends on | ST-API08-008-BE-10 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-008-BE-10 (`backend/tests/api/test_onprem_ready.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-008-BE-02 compose.onprem.yml

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `deploy/onprem/compose.onprem.yml` - New |
| Classes and methods | `recognition_api` (4 cores, 6 GB), `admin_api`, `worker`, `scheduler`, PostgreSQL 16 with pgvector on a local encrypted volume, local Redis, Nginx; images loaded from the bundle, no pull from outside |
| What to do | 1. Create `deploy/onprem/compose.onprem.yml`.<br>2. Write: `recognition_api` (4 cores, 6 GB), `admin_api`, `worker`, `scheduler`, PostgreSQL 16 with pgvector on a local encrypted volume, local Redis, Nginx; images loaded from the bundle, no pull from outside. |
| Depends on | ST-API08-008-BE-10 (the story's tests are written first) |
| Test first | Write first, from ST-API08-008-BE-10 (`backend/tests/api/test_onprem_ready.py`): TC-API08-008-J01, TC-API08-008-P01, TC-API08-008-J02, TC-API08-008-P02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-008-BE-03 install.sh

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `deploy/onprem/install.sh` - New |
| Classes and methods | The single command: preflight, verify bundle, load images, start, wait for `/health/ready` |
| What to do | 1. Create `deploy/onprem/install.sh`.<br>2. Write: The single command: preflight, verify bundle, load images, start, wait for `/health/ready`.<br>3. Follow these method steps (LLD steps table of `install.sh (the single command)`):<br>&nbsp;&nbsp;1. Run `PreflightCommand`: 8 cores, 16 GB, ports free, disk encryption flag reported (control A02, blue). Uses: PreflightService.check.<br>&nbsp;&nbsp;2. Run `VerifyBundleCommand` on the bundle; refuse and stop on a bad signature (control A08). Uses: BundleVerificationService.verify_update_bundle (story 009).<br>&nbsp;&nbsp;3. Load the images from the bundle; no outside pull. Uses: compose.onprem.yml.<br>&nbsp;&nbsp;4. Start the services; models are inside the image; the ready probe stays 'not ready' until they are loaded and hash-checked. Uses: ModelIntegrityService.verify_all.<br>&nbsp;&nbsp;5. Wait for `/health/ready`; print the address and where the guide is. Uses: HealthService.ready. |
| Depends on | ST-API08-008-BE-10 (the story's tests are written first); ST-API08-001-BE-03; ST-API08-008-BE-05; ST-API08-008-BE-07; ST-API08-009-BE-08; Reuse ModelIntegrityService (EPIC-SEC-01); Reuse HealthService (EPIC-API-06) |
| Test first | Write first, from ST-API08-008-BE-10 (`backend/tests/api/test_onprem_ready.py`): TC-API08-008-J01, TC-API08-008-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / steps table of `install.sh (the single command)` |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-008-BE-04 nginx.conf

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `deploy/onprem/nginx.conf` - New |
| Classes and methods | TLS reverse proxy; certificate supplied by the customer (TBD-API08-B04) |
| What to do | 1. Create `deploy/onprem/nginx.conf`.<br>2. Write: TLS reverse proxy; certificate supplied by the customer (TBD-API08-B04). |
| Depends on | ST-API08-008-BE-10 (the story's tests are written first) |
| Test first | Write first, from ST-API08-008-BE-10 (`backend/tests/api/test_onprem_ready.py`): TC-API08-008-J02, TC-API08-008-P02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-008-IN-01 INSTALL-GUIDE.md

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `deploy/onprem/INSTALL-GUIDE.md` - New |
| Classes and methods | Document: who sets up disk encryption, backups, mail relay, time source (HLD 7.6.2) |
| What to do | 1. Create `deploy/onprem/INSTALL-GUIDE.md`.<br>2. Write: Document: who sets up disk encryption, backups, mail relay, time source (HLD 7.6.2). |
| Depends on | ST-API08-008-BE-10 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-008-BE-10 (`backend/tests/api/test_onprem_ready.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | the document is written and read by the test of its story; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-008-BE-05 PreflightService (__init__.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/__init__.py` - New |
| Classes and methods | Public door; exports `PreflightService`, `BundleVerificationService`, `BundleSigningService`, `ConfigChangeService` |
| What to do | 1. Create `backend/libs/deployment/__init__.py`.<br>2. Write: Public door; exports `PreflightService`, `BundleVerificationService`, `BundleSigningService`, `ConfigChangeService`.<br>3. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-008-BE-10 (the story's tests are written first) |
| Test first | Write first, from ST-API08-008-BE-10 (`backend/tests/api/test_onprem_ready.py`): TC-API08-008-J01, TC-API08-008-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-008-BE-06 PreflightService (preflight_service.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/deployment/services/preflight_service.py` - New |
| Classes and methods | `PreflightService`: `check`, `_cores_and_memory`, `_disk_encryption_on`, `_ports_free`. Pure function of host facts passed in; the command collects the facts |
| What to do | 1. Create `backend/libs/deployment/services/preflight_service.py`.<br>2. Write: `PreflightService`: `check`, `_cores_and_memory`, `_disk_encryption_on`, `_ports_free`.<br>3. Rule from the LLD: Pure function of host facts passed in; the command collects the facts.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-008-BE-10 (the story's tests are written first); ST-API08-008-BE-05 |
| Test first | Write first, from ST-API08-008-BE-10 (`backend/tests/api/test_onprem_ready.py`): TC-API08-008-J01, TC-API08-008-P01, TC-API08-008-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| OWASP | A02 · AC-SEC-API-08-12 · {blue}On-premise database disk and backups are encrypted; the guide says who sets it up{/blue} |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API08-008-S01) of `AC-SEC-API-08-12` passes, and `@owasp A02 AC-SEC-API-08-12` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-008-BE-07 PreflightCommand (preflight_command.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/control_panel/commands/preflight_command.py` - New (folder holds `.gitkeep` only) |
| Classes and methods | `PreflightCommand`: `run`. Reads cores, memory, disk flags, ports; calls the service; prints the result |
| What to do | 1. Create `backend/apps/control_panel/commands/preflight_command.py` (folder holds `.gitkeep` only).<br>2. Write: `PreflightCommand`: `run`.<br>3. Rule from the LLD: Reads cores, memory, disk flags, ports; calls the service; prints the result.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-008-BE-10 (the story's tests are written first) |
| Test first | Write first, from ST-API08-008-BE-10 (`backend/tests/api/test_onprem_ready.py`): TC-API08-008-J01, TC-API08-008-P01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-008-BE-08 structure.config.json

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/structure.config.json` - Extend (keep layers; add `deployment` to layer 1 'technical') |
| Classes and methods | Needed so `make lint-structure` accepts the new library |
| What to do | 1. Open `backend/structure.config.json` (keep layers; add `deployment` to layer 1 'technical').<br>2. Write: Needed so `make lint-structure` accepts the new library. |
| Depends on | ST-API08-008-BE-10 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-008-BE-10 (`backend/tests/api/test_onprem_ready.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-008-BE-09 Tests TestPreflightService

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/deployment/services/test_preflight_service.py` - New |
| Classes and methods | `TestPreflightService`: `test_small_server_refused`, `test_unencrypted_disk_reported`, `test_reference_server_passes` |
| What to do | 1. Create `backend/libs/deployment/services/test_preflight_service.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_small_server_refused`: small server refused.<br>3. Write `test_unencrypted_disk_reported`: unencrypted disk reported.<br>4. Write `test_reference_server_passes`: reference server passes.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-008-BE-10 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-008-J01, TC-API08-008-J02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-008-BE-10 Tests TestOnPremReady

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_onprem_ready.py` - New |
| Classes and methods | `TestOnPremReady`: `test_ready_probe_after_install` |
| What to do | 1. Create `backend/tests/api/test_onprem_ready.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_ready_probe_after_install`: ready probe after install.<br>3. This is the test-pack card of the story: record every test case id of section 2 here (J01, J02, P01, P02, S01) as a placeholder, so each other card starts from it.<br>4. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-008-J01, TC-API08-008-J02, TC-API08-008-P01, TC-API08-008-P02, TC-API08-008-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-008-BE-11 Tests TestOnPremInstall

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/e2e/test_onprem_install.py` - New |
| Classes and methods | `TestOnPremInstall`: `test_one_command_reaches_ready`, `test_enrol_verify_identify_with_network_off`. Clean virtual server of 8 cores and 16 GB; network switched off after the images are loaded |
| What to do | 1. Create `backend/tests/e2e/test_onprem_install.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_one_command_reaches_ready`: one command reaches ready.<br>3. Write `test_enrol_verify_identify_with_network_off`: enrol verify identify with network off.<br>4. LLD note: Clean virtual server of 8 cores and 16 GB; network switched off after the images are loaded.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-008-BE-10 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-008-P01, TC-API08-008-P02. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-008-BE-01 | supports the story | - | `docker-compose.yml` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |
| ST-API08-008-BE-02 | AC-API08-008-01, AC-API08-008-02 | J01, P01, J02, P02 | `deploy/onprem/compose.onprem.yml` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |
| ST-API08-008-BE-03 | AC-API08-008-01 | J01, P01 | `deploy/onprem/install.sh` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |
| ST-API08-008-BE-04 | AC-API08-008-02 | J02, P02 | `deploy/onprem/nginx.conf` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |
| ST-API08-008-IN-01 | supports the story | - | `deploy/onprem/INSTALL-GUIDE.md` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |
| ST-API08-008-BE-05 | AC-API08-008-01 | J01, P01 | `backend/libs/deployment/__init__.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |
| ST-API08-008-BE-06 | AC-API08-008-01, AC-API08-008-03 | J01, P01, S01 | `backend/libs/deployment/services/preflight_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |
| ST-API08-008-BE-07 | AC-API08-008-01 | J01, P01 | `backend/apps/control_panel/commands/preflight_command.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |
| ST-API08-008-BE-08 | supports the story | - | `backend/structure.config.json` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |
| ST-API08-008-BE-09 | AC-API08-008-01, AC-API08-008-02 | J01, J02 | `backend/libs/deployment/services/test_preflight_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |
| ST-API08-008-BE-10 | AC-API08-008-01 | J01, J02, P01, P02, S01 | `backend/tests/api/test_onprem_ready.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |
| ST-API08-008-BE-11 | AC-API08-008-01, AC-API08-008-02 | P01, P02 | `backend/tests/e2e/test_onprem_install.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.8 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-008-BE-10, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-008-01 | TBD-API08-B03: package form and install tool (Appendix B B-03) | Stand-in: Docker Compose on one server, one install script, no licence check. Resolved when: ABC and the on-premise customer decide. | Open |
| OP-008-02 | TBD-API08-B04: on-premise substitutes (Appendix B B-04) | Stand-in: Customer mail relay, local time source, customer certificate. Resolved when: Customer answers. | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
