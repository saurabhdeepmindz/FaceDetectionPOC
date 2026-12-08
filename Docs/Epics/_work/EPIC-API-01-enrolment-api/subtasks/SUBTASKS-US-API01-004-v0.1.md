# Sub-tasks US-API01-004: Integrator developer can trust that only a face template is kept, never the photo

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: no screen, so no HF reference row.

## 1. Purpose and status

This document is the work list of one story. It names, for each reserved sub-task, the file, the class and method, what to do, what it needs, the test written first and when it is done. IDs come from the LLD and are not changed. Where the decision register (`docs/foundation/DECISIONS-LLD-v0.1.md`) differs from the LLD, the register wins and the card says so. The story: *As an integrator developer, I want only a versioned face template and the quality figures to be stored, so that the customer's privacy risk is as low as possible.*

| Item | Value |
|---|---|
| Story | US-API01-004 Integrator developer can trust that only a face template is kept, never the photo (BE) |
| Epic | EPIC-API-01 Enrolment API |
| Built from | LLD-EPIC-API-01-enrolment-api-v0.1.md; stories.json (v0.1); decision register DR-01..DR-22 |
| Contracts | none owned; uses C-API01-01 |
| Sub-tasks (cards) | 12 (BE-01, BE-02, BE-03, BE-04, BE-05, BE-06, BE-07, BE-08, BE-09, BE-10, BE-11, BE-12) |
| Test-pack card | ST-API01-004-BE-12 |
| Version | v0.1, 5 December 2026, draft for review |
| Pseudo-code | Not yet written (pass 2 of the LLD). Each card names the LLD method steps instead. |

## 2. Acceptance criteria and tests

Test case id form: `TC-API01-004-<letter><nn>`. J = unit test (pytest, beside the code), P = API test (pytest and httpx), E = end-to-end journey (pytest and httpx in `backend/tests/e2e`, per DR-19), S = security test (one per security criterion, in `backend/tests/security`). The J, P and E numbers count the functional criteria only; the S numbers count the security criteria.

| Criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API01-004-01 | AC-API-01-10 | Given a successful enrolment, when the data is read back, then only the face template (versioned, length-normalised), its quality figures and the employee fields are stored; the photo, the burst and the infrared image are not written to disk, database, cache or log. | TC-API01-004-J01 (unit, `backend/libs/employees/repositories/face_template/test_face_template_repository.py`); TC-API01-004-P01 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-004-BE-09, ST-API01-004-BE-11, ST-API01-004-BE-01, ST-API01-004-BE-12 |
| AC-US-API01-004-02 | AC-API-01-11 | Given a stored template, when it is read, then it carries the model version (for example auraface-v1-r100-512d) and one template per employee is marked current; the template is never part of any reply. The size of the template (128 in the FRD, 512 in the HLD) is an open point (Appendix B, item 1). | TC-API01-004-J02 (unit, `backend/libs/employees/repositories/face_template/test_face_template_repository.py`); TC-API01-004-P02 (API, `backend/tests/api/test_enroll.py` (class per story; file owned by ST-API01-013-IN-01)) | ST-API01-004-BE-09, ST-API01-004-BE-01, ST-API01-004-BE-07, ST-API01-004-BE-12 |
| AC-US-API01-004-03 | AC-SEC-API-01-08 | Given any reply, error body, log line or trace of POST /v1/faces/enroll, when it is read, then it holds no photo, no face template, no key secret, no token and no stack, query, path or library name; the log scan of the pipeline finds none. | TC-API01-004-S01 (security test, `backend/tests/security/`) | ST-API01-004-BE-12 |
| AC-US-API01-004-04 | AC-SEC-API-01-16 | Given a database query that forgets the tenant (a defect), when the tenant tests run against two tenants, then every table returns nothing across tenants, so a face template of tenant B is never read or replaced by a call of tenant A. | TC-API01-004-S02 (security test, `backend/tests/security/`) | ST-API01-004-BE-09, ST-API01-004-BE-12 |

## 3. What must exist first

This epic reserves no foundation sub-tasks with story number 000. Its thin foundation is slice 6.0 of the LLD; those cards carry their own story numbers and are listed here when this story needs them.

| Needed first | Used by | Note |
|---|---|---|
| ST-API01-002-BE-03 | ST-API01-004-BE-04 | backend/libs/ml_runtime/ports/image_decoder_port.py |
| ST-API01-005-BE-06 | ST-API01-004-BE-06 | backend/libs/employees/services/enrollment_service.py |
| ST-API01-005-BE-05 | ST-API01-004-BE-06 | backend/libs/employees/ports/enrollment_port.py |

Stand-ins: the presence gate, the live-person check, the tenant policy, the check log and the usage counter are other epics. They are reached through ports and stand-ins of the LLD (section 8); a stand-in is bound only when `PIPELINE_STAND_INS=true` and never in the production profile.

## 4. Work order (test first)

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API01-004-BE-12 | all cases of the story as placeholders: TC-API01-004-J01/TC-API01-004-P01, TC-API01-004-J02/TC-API01-004-P02, TC-API01-004-S01, TC-API01-004-S02 | tests of backend/libs/employees/repositories/face_template/test_face_template_repository.py |
| 2 | ST-API01-004-BE-01 | TC-API01-004-J01, TC-API01-004-P01, TC-API01-004-J02, TC-API01-004-P02 | backend/libs/ml_runtime/ports/face_embedder_port.py |
| 3 | ST-API01-004-BE-02 | cases of the test-pack card stay green | backend/libs/ml_runtime/services/auraface_embedder_service.py |
| 4 | ST-API01-004-BE-03 | cases of the test-pack card stay green | backend/libs/ml_runtime/factory.py |
| 5 | ST-API01-004-BE-04 | cases of the test-pack card stay green | backend/libs/ml_runtime/__init__.py |
| 6 | ST-API01-004-BE-05 | cases of the test-pack card stay green | backend/config/models.py |
| 7 | ST-API01-004-BE-06 | cases of the test-pack card stay green | backend/libs/employees/__init__.py |
| 8 | ST-API01-004-BE-07 | TC-API01-004-J02, TC-API01-004-P02 | backend/libs/employees/models/face_template_model.py |
| 9 | ST-API01-004-BE-08 | cases of the test-pack card stay green | backend/libs/employees/repositories/face_template/contract.py |
| 10 | ST-API01-004-BE-09 | TC-API01-004-J01, TC-API01-004-P01, TC-API01-004-J02, TC-API01-004-P02, TC-API01-004-S02 | backend/libs/employees/repositories/face_template/database.py |
| 11 | ST-API01-004-BE-10 | cases of the test-pack card stay green | backend/libs/employees/repositories/face_template/__init__.py |
| 12 | ST-API01-004-BE-11 | TC-API01-004-J01, TC-API01-004-P01 | backend/migrations/versions/0011_biometrics.py |

## 5. The sub-tasks

### ST-API01-004-BE-01 FaceEmbedderPort.embed

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/ports/face_embedder_port.py` (New) |
| Classes and methods | FaceEmbedderPort.embed |
| What to do | Write the `typing.Protocol` with the methods and data types named. No implementation. The real class of the other epic satisfies it without an adapter.<br>Steps (from LLD 6.2, EnrollmentPipelineService.enroll (stays under 30 lines)):<br>1. Embed the best photo with the current model; record the model version (FaceEmbedderPort.embed) |
| Depends on | None (no other card needed) |
| Test first | TC-API01-004-J01, TC-API01-004-P01, TC-API01-004-J02, TC-API01-004-P02 (written first in ST-API01-004-BE-12) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 table "Steps: EnrollmentPipelineService.enroll (stays under 30 lines)" |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-004-BE-02 AuraFaceEmbedderService.embed

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/ml_runtime/services/auraface_embedder_service.py` (New) |
| Classes and methods | AuraFaceEmbedderService.embed; AuraFaceEmbedderService._normalise |
| What to do | Write the service class. Keep every method under 30 lines; split a long method into the private helpers named.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-004-BE-12 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-004-BE-03 MlFactory.image_decoder

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/ml_runtime/factory.py` (New) |
| Classes and methods | MlFactory.image_decoder; MlFactory.face_embedder |
| What to do | Write the code named in Class and methods.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-004-BE-12 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-004-BE-04 __init__.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/ml_runtime/__init__.py` (Extend; empty door today) |
| Classes and methods | __all__ = ImageDecoderPort, FaceEmbedderPort, MlFactory |
| What to do | Replace the empty `__all__` with the names listed in the LLD and import each from its file. Nothing else goes in this file; the door lists what other libraries may import (rule B17).<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | ST-API01-002-BE-03; ST-API01-004-BE-01; ST-API01-004-BE-03 |
| Test first | No case of its own; the cases of ST-API01-004-BE-12 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-004-BE-05 ModelSettings

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/models.py` (New) |
| Classes and methods | ModelSettings (back-end names, model version) |
| What to do | Write the settings class. Settings are read from `config/` only (rule B12); nothing is read from the environment elsewhere.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-004-BE-12 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-004-BE-06 __init__.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/__init__.py` (Extend; empty door today) |
| Classes and methods | __all__ = EnrollmentService, EnrollmentPort, EnrollCommand, EnrollResult |
| What to do | Replace the empty `__all__` with the names listed in the LLD and import each from its file. Nothing else goes in this file; the door lists what other libraries may import (rule B17).<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | ST-API01-005-BE-06; ST-API01-005-BE-05 |
| Test first | No case of its own; the cases of ST-API01-004-BE-12 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.0 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-004-BE-07 FaceTemplateModel

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/models/face_template_model.py` (New) |
| Classes and methods | FaceTemplateModel (table face_templates, vector(512), is_current) |
| What to do | Write the SQLAlchemy model of the table with a tenant id column, the keys and indexes the LLD names. No photo column exists.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | TC-API01-004-J02, TC-API01-004-P02 (written first in ST-API01-004-BE-12) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-004-BE-08 FaceTemplateRepository.retire_current

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/repositories/face_template/contract.py` (New) |
| Classes and methods | FaceTemplateRepository.retire_current; FaceTemplateRepository.add_current |
| What to do | Write the repository contract (a `typing.Protocol`) with the methods named. Every query carries the tenant id.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-004-BE-12 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-004-BE-09 DatabaseFaceTemplateRepository.retire_current

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/repositories/face_template/database.py` (New) |
| Classes and methods | DatabaseFaceTemplateRepository.retire_current; DatabaseFaceTemplateRepository.add_current |
| What to do | Write the database class that satisfies the contract. Every query is filtered by the tenant id; use bound parameters only.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none).<br>Controls built here: Tenant filter in every query plus row-level security as the second lock; two-tenant tests prove a template of tenant B is never read or replaced<br>**Per DR-11:** Row-level security for face_templates is written in migration 0004 row_level_security (EPIC-SEC-01). A two-tenant test fails if the policy is missing. |
| Depends on | ST-API01-004-BE-08 |
| Test first | TC-API01-004-J01, TC-API01-004-P01, TC-API01-004-J02, TC-API01-004-P02, TC-API01-004-S02 (written first in ST-API01-004-BE-12) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| OWASP | A01 · AC-SEC-API-01-16 · Tenant filter in every query plus row-level security as the second lock; two-tenant tests prove a template of tenant B is never read or replaced |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S02` of `AC-SEC-API-01-16` passes, and `@owasp A01 AC-SEC-API-01-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. |

### ST-API01-004-BE-10 __init__.py

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/employees/repositories/face_template/__init__.py` (New) |
| Classes and methods | door of the template repository |
| What to do | Write the small door file of this repository folder: it exposes the contract and the database class only.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none). |
| Depends on | None (no other card needed) |
| Test first | No case of its own; the cases of ST-API01-004-BE-12 cover it |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the code matches the LLD file table and the tests of the test-pack card stay green; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |

### ST-API01-004-BE-11 upgrade

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/migrations/versions/0011_biometrics.py` (New; versions folder holds .gitkeep today). Register wins: LLD says backend/migrations/versions/0004_biometrics.py |
| Classes and methods | upgrade; downgrade (employees, face_templates, partial unique index on is_current, HNSW cosine index m 16 ef_construction 64) |
| What to do | Write `upgrade` and `downgrade` for the tables, keys and indexes named. The downgrade removes everything the upgrade made.<br>The LLD gives no step table for this method; build it from the Class and methods row and the contract (none).<br>**Per DR-11:** The migration is number 0011 (biometrics: employees and face templates), not 0004. It follows 0008 sites and 0009 api_keys. Row-level security lines are not written here: they come from migration 0004 row_level_security (EPIC-SEC-01). |
| Depends on | None (no other card needed) |
| Test first | TC-API01-004-J01, TC-API01-004-P01 (written first in ST-API01-004-BE-12) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the unit test cases named in Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. |

### ST-API01-004-BE-12 TestFaceTemplateRepository.test_one_current_per_employee

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/employees/repositories/face_template/test_face_template_repository.py` (New) |
| Classes and methods | TestFaceTemplateRepository.test_one_current_per_employee; TestFaceTemplateRepository.test_no_photo_column |
| What to do | Write the tests named in Class and methods first. They fail until the cards they cover are built, and then they pass.<br>**Per DR-11:** The test that fails when row-level security is missing refers to migration 0004 row_level_security (EPIC-SEC-01). |
| Depends on | None to start (written first). |
| Test first | Writes all cases of the story first: TC-API01-004-J01/TC-API01-004-P01, TC-API01-004-J02/TC-API01-004-P02, TC-API01-004-S01, TC-API01-004-S02; named tests: TestFaceTemplateRepository.test_one_current_per_employee; TestFaceTemplateRepository.test_no_photo_column |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this card) |
| OWASP | A02, A05 · AC-SEC-API-01-08 · Proved by security test TC-API01-004-S01: given any reply, error body, log line or trace of POST /v1/faces/enroll, when it is read, then it holds no photo, no face template, no key secret, no token and no stack, query, path or library name; the log scan of the pipeline fi. |
| Prevention checks | Not applicable: no shared guard, no multi-row write, no date rule, no identifier in the path (API only: no form, no sign-out). |
| Done when | the security test `S01` of `AC-SEC-API-01-08` is real, runs in the security suite and passes; every test case of this story is written, first, as a placeholder and is green when the other cards of the story are built (security cases save under `.../test-results/security/`); pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the DR-11 value above is used, not the LLD value. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | File | LLD section |
|---|---|---|---|---|
| ST-API01-004-BE-01 | AC-US-API01-004-01, AC-US-API01-004-02 | TC-API01-004-J01, TC-API01-004-P01, TC-API01-004-J02, TC-API01-004-P02 | backend/libs/ml_runtime/ports/face_embedder_port.py | 6.0 |
| ST-API01-004-BE-02 | supporting | covered by ST-API01-004-BE-12 | backend/libs/ml_runtime/services/auraface_embedder_service.py | 6.0 |
| ST-API01-004-BE-03 | supporting | covered by ST-API01-004-BE-12 | backend/libs/ml_runtime/factory.py | 6.0 |
| ST-API01-004-BE-04 | supporting | covered by ST-API01-004-BE-12 | backend/libs/ml_runtime/__init__.py | 6.0 |
| ST-API01-004-BE-05 | supporting | covered by ST-API01-004-BE-12 | backend/config/models.py | 6.0 |
| ST-API01-004-BE-06 | supporting | covered by ST-API01-004-BE-12 | backend/libs/employees/__init__.py | 6.0 |
| ST-API01-004-BE-07 | AC-US-API01-004-02 | TC-API01-004-J02, TC-API01-004-P02 | backend/libs/employees/models/face_template_model.py | 6.3 |
| ST-API01-004-BE-08 | supporting | covered by ST-API01-004-BE-12 | backend/libs/employees/repositories/face_template/contract.py | 6.3 |
| ST-API01-004-BE-09 | AC-US-API01-004-01, AC-US-API01-004-02, AC-US-API01-004-04 | TC-API01-004-J01, TC-API01-004-P01, TC-API01-004-J02, TC-API01-004-P02, TC-API01-004-S02 | backend/libs/employees/repositories/face_template/database.py | 6.3 |
| ST-API01-004-BE-10 | supporting | covered by ST-API01-004-BE-12 | backend/libs/employees/repositories/face_template/__init__.py | 6.3 |
| ST-API01-004-BE-11 | AC-US-API01-004-01 | TC-API01-004-J01, TC-API01-004-P01 | backend/migrations/versions/0011_biometrics.py | 6.3 |
| ST-API01-004-BE-12 | AC-US-API01-004-03 | TC-API01-004-S01 | backend/libs/employees/repositories/face_template/test_face_template_repository.py | 6.3 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 gives the file; until then use the LLD method steps named on the card). `@status` moves pseudo -> elaborated -> built; `/dev` does not mark a class built before its security test passes.
- Test first: the test-pack card writes every case of the story as a placeholder; each other card starts by making its own cases real.
- Update the LLD with the code when a name, path or step changes; the register of decisions wins over the LLD.
- A method stays under 30 lines and a service under 250 lines; split as the card says.
- No secrets, photos, templates or vectors in logs, errors or replies (secure coding baseline). Reuse the platform classes; do not copy them.
- The routes have no identifier in the path; the credential question (forms) and the late call after a sign-out do not apply to this API-only story.
- Sizes are relative; hours are shared out at sprint planning.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | LLD open point 1: Template size. FR-011.3 says a 128-number template; HLD 12.3, 12.4, Annex C C.4 and Annex G say 512 numbers (AuraFace-v1, vector(512)). | {blue}Correct the FRD wording to a versioned template of the model's size (512 for auraface-v1-r100-512d).{/blue} | |
| 2 | ST-API01-004-BE-09: LLD says the row-level security policies are in migration 0006. The register (DR-11) is used on the card. | {blue}Fold DR-11 into LLD v0.2{/blue} | |
| 3 | ST-API01-004-BE-11: LLD says backend/migrations/versions/0004_biometrics.py. The register (DR-11) is used on the card. | {blue}Fold DR-11 into LLD v0.2{/blue} | |
| 4 | ST-API01-004-BE-12: LLD says migration 0006. The register (DR-11) is used on the card. | {blue}Fold DR-11 into LLD v0.2{/blue} | |
| 5 | The LLD names no API-test file for this story; its P cases go in `backend/tests/api/test_enroll.py` (owned by ST-API01-013-IN-01), one class per story. | {blue}Keep one API test file per epic with a class per story{/blue} | |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First draft of the sub-tasks (written from LLD v0.1, stories v0.1 and the decision register). |
