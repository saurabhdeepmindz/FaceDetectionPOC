# Sub-tasks US-API08-009: Signed update bundle and checked model files

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1, 5 December 2026. Colour: black is stated or agreed; {blue}blue{/blue} is Suggested, to confirm.

## 1. Purpose and status

This document lists the sub-tasks of story US-API08-009. Each card names the file, class and method, what to do, what it needs, the test written first, and when it is done. The sub-task ids were reserved by the LLD and are not changed here. Pseudo-code does not exist yet (pass 2 of the LLD): the card's steps come from the LLD steps table.

| Item | Value |
|---|---|
| Story | US-API08-009 Signed update bundle and checked model files (BE) |
| Epic | EPIC-API-08 |
| Built from | `LLD-EPIC-API-08-deployment-and-tenancy-v0.1.md` (slice 6.9), `stories.json`, decision register `DECISIONS-LLD-v0.1.md` (DR-01 to DR-22) |
| Sub-task count | 13 |
| Criteria | 3 (0 functional, 3 security) |
| Register decisions applied | none changed a card in this story |
| Version | v0.1 |
| Status | Draft for review, pass 1 (no pseudo-code yet) |

## 2. Acceptance criteria and tests

Test case ids have the form `TC-API08-009-<letter><nn>`. Letters: J = unit test (pytest), P = API test (pytest and httpx), S = security test (`tests/security`). Security criteria have one `S` case; the J, P and E numbers count only the other criteria.

| Story criterion | Epic criterion | Meaning | Given, when, then | Test cases | Test file and class | Made to pass by |
|---|---|---|---|---|---|---|
| AC-API08-009-01 | AC-SEC-API-08-08 | Signed update bundle | Given an update bundle that is unsigned or has been changed, when the customer installs it, then the install is refused and nothing changes. | TC-API08-009-S01 | `test_update_bundle.py` `TestUpdateBundle` (009-BE-11) | ST-API08-009-BE-02 |
| AC-API08-009-02 | AC-SEC-API-08-09 | Model files are checked | Given a model file that has been changed, when the service starts, then the start is refused with a clear message; the hash of each model is checked at start. | TC-API08-009-S02 | `test_update_bundle.py` `TestUpdateBundle` (009-BE-11) | ST-API08-009-BE-12 |
| AC-API08-009-03 | AC-SEC-API-08-10 | Components list per release | Given a release, when asked, then a list of all components and versions of the package exists for that release, and the image scan found no critical or high finding with a fix. | TC-API08-009-S03 | `test_update_bundle.py` `TestUpdateBundle` (009-BE-11) | ST-API08-009-BE-06 |

The test-pack card of the story is **ST-API08-009-BE-11** (`backend/tests/security/test_update_bundle.py`). It lists every case above as a placeholder before any code is written. Supporting tests without their own case id (for example contract checks of the routes) carry the story id and the criterion.

All criteria of this story are security criteria, so there are no J or P cases; each has one S case.

## 3. What must exist first

The LLD reserves no foundation sub-tasks for this epic (section 6.0): the shared items below are built by the epic named, and this story reuses them, never rebuilds them (DR-01).

| Needed item | Owner | Used by cards | Stand-in until it exists |
|---|---|---|---|
| `ModelIntegrityService` | EPIC-SEC-01 | 009-BE-09 | Fakes in `*_fakes.py` (LLD 8.1) |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Then the code to write |
|---|---|---|---|
| 1 | ST-API08-009-BE-11 | S01, S02, S03 | Nothing yet: this card only holds the tests of the whole story. |
| 2 | ST-API08-009-BE-12 | S01, S02, S03 | The test file itself (see Test first). |
| 3 | ST-API08-009-BE-13 | S01, S02, S03 | The test file itself (see Test first). |
| 4 | ST-API08-009-BE-03 | - | `bundle_signature_exception.py` (BundleSignatureException) |
| 5 | ST-API08-009-BE-04 | - | `signing_key_port.py` (SigningKeyPort) |
| 6 | ST-API08-009-BE-05 | - | `signing_key_fakes.py` (InMemorySigningKey) |
| 7 | ST-API08-009-BE-01 | - | `bundle_signing_service.py` (BundleSigningService, SigningKeyPort) |
| 8 | ST-API08-009-BE-02 | S01 | `bundle_verification_service.py` (BundleVerificationService) |
| 9 | ST-API08-009-BE-06 | S03 | `release_inventory_service.py` (ReleaseInventoryService) |
| 10 | ST-API08-009-BE-07 | - | `sign_bundle_command.py` (SignBundleCommand) |
| 11 | ST-API08-009-BE-08 | - | `verify_bundle_command.py` (VerifyBundleCommand) |
| 12 | ST-API08-009-BE-09 | - | `model_manifest.json` (ModelIntegrityService.verify_all) |
| 13 | ST-API08-009-BE-10 | - | `pyproject.toml` |

## 5. The sub-tasks

### ST-API08-009-BE-01 BundleSigningService (bundle_signing_service.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/services/bundle_signing_service.py` - New |
| Classes and methods | `BundleSigningService`: `sign`. Run in the pipeline at release; the private key comes from `SigningKeyPort` |
| What to do | 1. Create `backend/libs/deployment/services/bundle_signing_service.py`.<br>2. Write: `BundleSigningService`: `sign`.<br>3. Rule from the LLD: Run in the pipeline at release; the private key comes from `SigningKeyPort`.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first); ST-API08-008-BE-05; ST-API08-009-BE-04 |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-009-BE-11 (`backend/tests/security/test_update_bundle.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-02 BundleVerificationService (bundle_verification_service.py)

| Row | Content |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/deployment/services/bundle_verification_service.py` - New |
| Classes and methods | `BundleVerificationService`: `verify_update_bundle`, `_check_signature`, `_check_file_hashes`. Refuses an unsigned or changed bundle and changes nothing |
| What to do | 1. Create `backend/libs/deployment/services/bundle_verification_service.py`.<br>2. Write: `BundleVerificationService`: `verify_update_bundle`, `_check_signature`, `_check_file_hashes`.<br>3. Rule from the LLD: Refuses an unsigned or changed bundle and changes nothing.<br>4. Follow these method steps (LLD steps table of `BundleVerificationService.verify_update_bundle`):<br>&nbsp;&nbsp;1. Read the manifest and the signature file from the bundle. Uses: bundle layout.<br>&nbsp;&nbsp;2. `_check_signature`: verify the signature over the manifest with the public key inside the package; failure raises `BundleSignatureException` (control A08). Uses: SigningKeyPort.public_key.<br>&nbsp;&nbsp;3. `_check_file_hashes`: compare the SHA-256 of every file with the manifest; any difference raises the same exception (control A08). Uses: hashlib.<br>&nbsp;&nbsp;4. Only after both checks return control to the install script; nothing was written before this point. Uses: install.sh.<br>5. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first); ST-API08-008-BE-05; ST-API08-009-BE-03; ST-API08-009-BE-04 |
| Test first | Write first, from ST-API08-009-BE-11 (`backend/tests/security/test_update_bundle.py`): TC-API08-009-S01. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / steps table of `BundleVerificationService.verify_update_bundle` |
| OWASP | A08 · AC-SEC-API-08-08 · An unsigned or changed update bundle is refused and nothing changes |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S01` (TC-API08-009-S01) of `AC-SEC-API-08-08` passes, and `@owasp A08 AC-SEC-API-08-08` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-03 BundleSignatureException (bundle_signature_exception.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/errors/bundle_signature_exception.py` - New |
| Classes and methods | `BundleSignatureException`. One reason per file (rule B7) |
| What to do | 1. Create `backend/libs/deployment/errors/bundle_signature_exception.py`.<br>2. Write: `BundleSignatureException`.<br>3. Rule from the LLD: One reason per file (rule B7).<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-009-BE-11 (`backend/tests/security/test_update_bundle.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-04 SigningKeyPort (signing_key_port.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/ports/signing_key_port.py` - New |
| Classes and methods | `SigningKeyPort`: `private_key`, `public_key`. Private key from the pipeline secret store; public key is inside the package |
| What to do | 1. Create `backend/libs/deployment/ports/signing_key_port.py`.<br>2. Write: `SigningKeyPort`: `private_key`, `public_key`.<br>3. Rule from the LLD: Private key from the pipeline secret store; public key is inside the package.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-009-BE-11 (`backend/tests/security/test_update_bundle.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-05 InMemorySigningKey (signing_key_fakes.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/ports/signing_key_fakes.py` - New |
| Classes and methods | `InMemorySigningKey`: `private_key`, `public_key`. Test stand-in |
| What to do | 1. Create `backend/libs/deployment/ports/signing_key_fakes.py`.<br>2. Write: `InMemorySigningKey`: `private_key`, `public_key`.<br>3. Rule from the LLD: Test stand-in.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-009-BE-11 (`backend/tests/security/test_update_bundle.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-06 ReleaseInventoryService (release_inventory_service.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/libs/deployment/services/release_inventory_service.py` - New |
| Classes and methods | `ReleaseInventoryService`: `build`. Components and versions of the package, attached to the release |
| What to do | 1. Create `backend/libs/deployment/services/release_inventory_service.py`.<br>2. Write: `ReleaseInventoryService`: `build`.<br>3. Rule from the LLD: Components and versions of the package, attached to the release.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first) |
| Test first | Write first, from ST-API08-009-BE-11 (`backend/tests/security/test_update_bundle.py`): TC-API08-009-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| OWASP | A06 · AC-SEC-API-08-10 · Components list per release; image scan has no critical or high finding with a fix |
| Done when | the code does what the steps above say and the cases named in Test first pass; the security test `S03` (TC-API08-009-S03) of `AC-SEC-API-08-10` passes, and `@owasp A06 AC-SEC-API-08-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-07 SignBundleCommand (sign_bundle_command.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/control_panel/commands/sign_bundle_command.py` - New |
| Classes and methods | `SignBundleCommand`: `run` |
| What to do | 1. Create `backend/apps/control_panel/commands/sign_bundle_command.py`.<br>2. Write: `SignBundleCommand`: `run`.<br>3. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-009-BE-11 (`backend/tests/security/test_update_bundle.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-08 VerifyBundleCommand (verify_bundle_command.py)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/apps/control_panel/commands/verify_bundle_command.py` - New |
| Classes and methods | `VerifyBundleCommand`: `run`. Called by `install.sh` before anything is installed |
| What to do | 1. Create `backend/apps/control_panel/commands/verify_bundle_command.py`.<br>2. Write: `VerifyBundleCommand`: `run`.<br>3. Rule from the LLD: Called by `install.sh` before anything is installed.<br>4. Keep the class under 250 lines and each method under 30 lines; log no secret, image or template. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-009-BE-11 (`backend/tests/security/test_update_bundle.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-09 ModelIntegrityService.verify_all (model_manifest.json)

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/models/model_manifest.json` - New (folder holds `.gitkeep`; the `.onnx` files are fetched at build and never committed) |
| Classes and methods | Name and SHA-256 of each model file; read by `ModelIntegrityService.verify_all` of EPIC-SEC-01 |
| What to do | 1. Create `backend/models/model_manifest.json` (folder holds `.gitkeep`; the `.onnx` files are fetched at build and never committed).<br>2. Write: Name and SHA-256 of each model file; read by `ModelIntegrityService.verify_all` of EPIC-SEC-01. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first); Reuse ModelIntegrityService (EPIC-SEC-01) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-009-BE-11 (`backend/tests/security/test_update_bundle.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-10 pyproject.toml

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/pyproject.toml` - Extend (keep dependencies; add `cryptography`) |
| Classes and methods | One new library; the lock file is regenerated with `uv lock` |
| What to do | 1. Open `backend/pyproject.toml` (keep dependencies; add `cryptography`).<br>2. Write: One new library; the lock file is regenerated with `uv lock`. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first) |
| Test first | Supporting code: no case of its own; covered by the cases of ST-API08-009-BE-11 (`backend/tests/security/test_update_bundle.py`). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | the code does what the steps above say and the cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-11 Tests TestUpdateBundle

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_update_bundle.py` - New |
| Classes and methods | `TestUpdateBundle`: `test_unsigned_bundle_refused_nothing_changes`, `test_changed_bundle_refused` |
| What to do | 1. Create `backend/tests/security/test_update_bundle.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_unsigned_bundle_refused_nothing_changes`: unsigned bundle refused nothing changes.<br>3. Write `test_changed_bundle_refused`: changed bundle refused.<br>4. This is the test-pack card of the story: record every test case id of section 2 here (S01, S02, S03) as a placeholder, so each other card starts from it.<br>5. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | None |
| Test first | This card is a test file. Cases it holds: TC-API08-009-S01, TC-API08-009-S02, TC-API08-009-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-12 Tests TestModelHashCheck

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_model_hash_check.py` - New |
| Classes and methods | `TestModelHashCheck`: `test_changed_model_file_refuses_start_with_clear_message` |
| What to do | 1. Create `backend/tests/security/test_model_hash_check.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_changed_model_file_refuses_start_with_clear_message`: changed model file refuses start with clear message.<br>3. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-009-S01, TC-API08-009-S02, TC-API08-009-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| OWASP | A08 · AC-SEC-API-08-09 · A changed model file refuses the start with a clear message (hash checked at start) |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); the security test `S02` (TC-API08-009-S02) of `AC-SEC-API-08-09` passes, and `@owasp A08 AC-SEC-API-08-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

### ST-API08-009-BE-13 Tests TestReleaseInventory

| Row | Content |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_release_inventory.py` - New |
| Classes and methods | `TestReleaseInventory`: `test_components_list_exists_and_scan_has_no_critical_or_high_with_fix` |
| What to do | 1. Create `backend/tests/security/test_release_inventory.py` (test first: each test starts red, then goes green as the code cards land).<br>2. Write `test_components_list_exists_and_scan_has_no_critical_or_high_with_fix`: components list exists and scan has no critical or high with fix.<br>3. Run it before any code exists: it must fail for the right reason, not by a typing mistake. |
| Depends on | ST-API08-009-BE-11 (the story's tests are written first) |
| Test first | This card is a test file. Cases it holds: TC-API08-009-S01, TC-API08-009-S02, TC-API08-009-S03. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 / file table row of this card |
| Done when | every test of this file is written, named as in the LLD, and runs (red before the code, green after it); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no shared client or guard, no multi-row write, no date comparison, no route identifier, no form and no sign-out in this card. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API08-009-BE-01 | supports the story | - | `backend/libs/deployment/services/bundle_signing_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-02 | AC-API08-009-01 | S01 | `backend/libs/deployment/services/bundle_verification_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-03 | supports the story | - | `backend/libs/deployment/errors/bundle_signature_exception.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-04 | supports the story | - | `backend/libs/deployment/ports/signing_key_port.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-05 | supports the story | - | `backend/libs/deployment/ports/signing_key_fakes.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-06 | AC-API08-009-03 | S03 | `backend/libs/deployment/services/release_inventory_service.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-07 | supports the story | - | `backend/apps/control_panel/commands/sign_bundle_command.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-08 | supports the story | - | `backend/apps/control_panel/commands/verify_bundle_command.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-09 | supports the story | - | `backend/models/model_manifest.json` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-10 | supports the story | - | `backend/pyproject.toml` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-11 | AC-API08-009-01, AC-API08-009-02, AC-API08-009-03 | S01, S02, S03 | `backend/tests/security/test_update_bundle.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-12 | AC-API08-009-02 | S01, S02, S03 | `backend/tests/security/test_model_hash_check.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |
| ST-API08-009-BE-13 | AC-API08-009-01, AC-API08-009-02, AC-API08-009-03 | S01, S02, S03 | `backend/tests/security/test_release_inventory.py` | LLD-EPIC-API-08-deployment-and-tenancy section 6.9 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD; when pass 2 exists each card gains the path of its pseudo-code file.
- Test first: open ST-API08-009-BE-11, take your cases, write them red, then write the code.
- Update the LLD with the code in the same change; `@status` moves pseudo -> elaborated -> built, and a control card is not `built` before its security test passes.
- Reuse the platform classes named in Depends on; do not rebuild them (DR-01). Platform method names are LLD suggestions until the EPIC-SEC-01 LLD fixes them.
- No secret, key, image or template in a log, a reply or a test fixture. Keep to the secure coding baseline (`SECURITY-BASELINE-v0.1.md`).

## 8. Open points

| No. | Point | Suggested answer | Decision made |
|---|---|---|---|
| OP-009-01 | None raised for this story. | - | Open |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 December 2026 | Deepmindz | First draft of the sub-tasks (pass 1, no pseudo-code). |
