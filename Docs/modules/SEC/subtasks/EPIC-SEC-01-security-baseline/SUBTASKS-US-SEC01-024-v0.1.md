# Sub-tasks US-SEC01-024 Configuration and delivery: trusted build chain and checked model files - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-024 Configuration and delivery: trusted build chain and checked model files (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 6 (024-BE-01, 024-BE-02, 024-BE-03, 024-BE-04, 024-BE-05, 024-BE-06) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Deepmindz DevOps engineer I want dependencies to come only from the approved registry and lock file with integrity hashes, a protected main line with review, isolated runners, and model files checked by hash after fetch and at start.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-024-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-024-01 | AC-SEC-PLT-34 (security) | {blue}Given a build, when dependencies are installed, then they come only from the approved registry, are installed from the lock file, and a package whose hash or signature does not match stops the build; model files are checked by hash after fetch.{/blue} | TC-SEC01-024-S01 | `TC-SEC01-024-S01`: `backend/scripts/test_gate_locked_install.py` (ST-SEC01-024-BE-01) (case names to be fixed from the criterion at pass 2) | ST-SEC01-024-BE-01, ST-SEC01-024-BE-05 |
| AC-SEC01-024-02 | AC-SEC-PLT-35 (security) | {blue}Given the pipeline, when its settings are read, then the main line is protected, the person who writes a change is not the only one who can release it, build runners are isolated, and pipeline secrets are held in the secret service.{/blue} | TC-SEC01-024-S02 | `TC-SEC01-024-S02`: `backend/scripts/test_gate_pipeline_settings.py` (ST-SEC01-024-BE-02) (case names to be fixed from the criterion at pass 2) | ST-SEC01-024-BE-02 |
| AC-SEC01-024-03 | AC-SEC-PLT-43 (security) | {blue}Given a change to the main line, when it is merged, then it was reviewed and the release image was built by the pipeline.{/blue} | TC-SEC01-024-S03 | `TC-SEC01-024-S03`: `backend/scripts/test_gate_image_provenance.py` (ST-SEC01-024-BE-03) (case names to be fixed from the criterion at pass 2) | ST-SEC01-024-BE-03 |
| AC-SEC01-024-04 | AC-SEC-PLT-44 (security) | {blue}Given a model file, when it is fetched and at start-up, then its checksum is checked and a changed file is refused.{/blue} | TC-SEC01-024-S04 | `TC-SEC01-024-S04`: `backend/tests/security/test_model_tamper.py` (ST-SEC01-024-BE-06): `test_changed_model_refused_at_fetch_and_start` | ST-SEC01-024-BE-04, ST-SEC01-024-BE-06 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-024-BE-06 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-024-BE-06: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-024-BE-06 | TC-SEC01-024-S04 (all cases of the story, as placeholders) | `backend/tests/security/test_model_tamper.py` |
| 2 | ST-SEC01-024-BE-01 | TC-SEC01-024-S01; unit file `test_gate_locked_install.py` | LockedInstallGate |
| 3 | ST-SEC01-024-BE-02 | TC-SEC01-024-S02; unit file `test_gate_pipeline_settings.py` | PipelineSettingsGate |
| 4 | ST-SEC01-024-BE-03 | TC-SEC01-024-S03; unit file `test_gate_image_provenance.py` | ImageProvenanceGate |
| 5 | ST-SEC01-024-BE-04 | TC-SEC01-024-S04; unit file `test_model_integrity_service.py` | ModelIntegrityService |
| 6 | ST-SEC01-024-BE-05 | TC-SEC01-024-S01; unit file `test_fetch_models.py` | ModelFetchScript |

## 5. The sub-tasks

### ST-SEC01-024-BE-01 - LockedInstallGate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/scripts/gate_locked_install.py` - New<br>`backend/scripts/test_gate_locked_install.py` - New (unit test beside the class) |
| Classes and methods | **LockedInstallGate**: `run()` install only from the lock file with hashes from the approved registry; a mismatch stops the build |
| What to do | 1. Write the unit test file `backend/scripts/test_gate_locked_install.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/scripts/gate_locked_install.py`.<br>3. Build what the LLD names: LockedInstallGate: `run()` install only from the lock file with hashes from the approved registry; a mismatch stops the build.<br>4. Steps of `LockedInstallGate.run` (LLD 6.5): 1. **control:** `uv sync --frozen` and `npm ci`; the lock sources must be the approved registry; a hash mismatch stops the build<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/scripts/test_gate_locked_install.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).<br>`TC-SEC01-024-S01` (AC-SEC-PLT-34) in `backend/scripts/test_gate_locked_install.py` (card ST-SEC01-024-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`LockedInstallGate.run`) |
| OWASP | {blue}A06 · AC-SEC-PLT-34 · Install only from the lock file with hashes from the approved registry (LockedInstallGate.run){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-34` passes, and `@owasp A06 AC-SEC-PLT-34` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-024-BE-02 - PipelineSettingsGate

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/scripts/gate_pipeline_settings.py` - New<br>`docs/modules/SEC/evidence/pipeline-settings.json` - New<br>`backend/scripts/test_gate_pipeline_settings.py` - New (unit test beside the class) |
| Classes and methods | **PipelineSettingsGate**: `verify(settings_export)` main line protected, change author is not the only releaser, runners isolated, secrets in the secret service |
| What to do | 1. Write the unit test file `backend/scripts/test_gate_pipeline_settings.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/scripts/gate_pipeline_settings.py`; Create `docs/modules/SEC/evidence/pipeline-settings.json`.<br>3. Build what the LLD names: PipelineSettingsGate: `verify(settings_export)` main line protected, change author is not the only releaser, runners isolated, secrets in the secret service.<br>4. Steps of `PipelineSettingsGate.verify` (LLD 6.5): 1. **control:** Fail unless the export shows: main line protected, review required, the change author cannot be the only releaser, runners isolated, secrets in the secret service<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/scripts/test_gate_pipeline_settings.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).<br>`TC-SEC01-024-S02` (AC-SEC-PLT-35) in `backend/scripts/test_gate_pipeline_settings.py` (card ST-SEC01-024-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`PipelineSettingsGate.verify`) |
| OWASP | {blue}A06 · AC-SEC-PLT-35 · Protected main line, two people, isolated runners, secrets in the secret service (PipelineSettingsGate.verify){/blue}<br>{blue}A08 · AC-SEC-PLT-35 · Release cannot be made by the author alone (second code) (PipelineSettingsGate.verify){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-35` passes, and `@owasp A06 AC-SEC-PLT-35` is in the class block of the pseudo-code; the security test `S02` of `AC-SEC-PLT-35` passes, and `@owasp A08 AC-SEC-PLT-35` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-024-BE-03 - ImageProvenanceGate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/scripts/gate_image_provenance.py` - New<br>`backend/scripts/test_gate_image_provenance.py` - New (unit test beside the class) |
| Classes and methods | **ImageProvenanceGate**: `verify(image_labels)` release image carries the pipeline build id and the reviewed commit |
| What to do | 1. Write the unit test file `backend/scripts/test_gate_image_provenance.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/scripts/gate_image_provenance.py`.<br>3. Build what the LLD names: ImageProvenanceGate: `verify(image_labels)` release image carries the pipeline build id and the reviewed commit.<br>4. Steps of `ImageProvenanceGate.verify` (LLD 6.5): 1. **control:** The release image carries the pipeline build id and the reviewed commit; an image without them is not released<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/scripts/test_gate_image_provenance.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).<br>`TC-SEC01-024-S03` (AC-SEC-PLT-43) in `backend/scripts/test_gate_image_provenance.py` (card ST-SEC01-024-BE-03) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`ImageProvenanceGate.verify`) |
| OWASP | {blue}A08 · AC-SEC-PLT-43 · Reviewed change; release image built only by the pipeline (ImageProvenanceGate.verify){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-43` passes, and `@owasp A08 AC-SEC-PLT-43` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-024-BE-04 - ModelIntegrityService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/ml_runtime/services/model_integrity_service.py` - New<br>`backend/models/models.manifest.json` - New<br>`backend/libs/ml_runtime/services/test_model_integrity_service.py` - New (unit test beside the class) |
| Classes and methods | **ModelIntegrityService**: `verify_file(path)`, `verify_all()` at start-up; a changed file is refused |
| What to do | 1. Write the unit test file `backend/libs/ml_runtime/services/test_model_integrity_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/ml_runtime/services/model_integrity_service.py`; Create `backend/models/models.manifest.json`.<br>3. Build what the LLD names: ModelIntegrityService: `verify_file(path)`, `verify_all()` at start-up; a changed file is refused.<br>4. Steps of `ModelIntegrityService.verify_file` (LLD 6.5): 1. **Compare the SHA-256 with `models.manifest.json`; a changed file is refused** (after fetch and at start-up)<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/ml_runtime/services/test_model_integrity_service.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).<br>`TC-SEC01-024-S04` (AC-SEC-PLT-44) in `backend/tests/security/test_model_tamper.py` (card ST-SEC01-024-BE-06) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`ModelIntegrityService.verify_file`) |
| OWASP | {blue}A08 · AC-SEC-PLT-44 · Model checksum checked at fetch and start-up; a changed file is refused (ModelIntegrityService.verify_all){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S04` of `AC-SEC-PLT-44` passes, and `@owasp A08 AC-SEC-PLT-44` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-024-BE-05 - ModelFetchScript

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/scripts/fetch_models.py` - New<br>`backend/scripts/test_fetch_models.py` - New (unit test beside the class) |
| Classes and methods | **ModelFetchScript**: `run()` fixed arguments, no shell, approved address from settings, hash check after fetch |
| What to do | 1. Write the unit test file `backend/scripts/test_fetch_models.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/scripts/fetch_models.py`.<br>3. Build what the LLD names: ModelFetchScript: `run()` fixed arguments, no shell, approved address from settings, hash check after fetch.<br>4. Steps of `ModelFetchScript.run` (LLD 6.5): 1. Fixed arguments, no shell, address from settings, then `verify_file` for each file<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-024-BE-04 (ModelIntegrityService) |
| Test first | Unit test beside the class: `backend/scripts/test_fetch_models.py` (supporting, no TC id; carries US-SEC01-024 and the criterion).<br>`TC-SEC01-024-S01` (AC-SEC-PLT-34) in `backend/scripts/test_gate_locked_install.py` (card ST-SEC01-024-BE-01) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 steps table (`ModelFetchScript.run`) |
| OWASP | {blue}A08 · AC-SEC-PLT-34 · Model file hash checked after fetch (second code) (ModelFetchScript.run){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-34` passes, and `@owasp A08 AC-SEC-PLT-34` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-024-BE-06 - TestModelTamper

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_model_tamper.py` - New |
| Classes and methods | **TestModelTamper**: `test_changed_model_refused_at_fetch_and_start` |
| What to do | 1. Create `backend/tests/security/test_model_tamper.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-024-S04` (AC-SEC-PLT-44): `test_changed_model_refused_at_fetch_and_start`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.5 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-024-S01, TC-SEC01-024-S02, TC-SEC01-024-S03, TC-SEC01-024-S04; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-024-BE-01 | AC-SEC01-024-01 | TC-SEC01-024-S01 | `backend/scripts/gate_locked_install.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-024-BE-02 | AC-SEC01-024-02 | TC-SEC01-024-S02 | `backend/scripts/gate_pipeline_settings.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-024-BE-03 | AC-SEC01-024-03 | TC-SEC01-024-S03 | `backend/scripts/gate_image_provenance.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-024-BE-04 | AC-SEC01-024-04 | TC-SEC01-024-S04 | `backend/libs/ml_runtime/services/model_integrity_service.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-024-BE-05 | AC-SEC01-024-01 | TC-SEC01-024-S01 | `backend/scripts/fetch_models.py` | EPIC-SEC-01 LLD 6.5 |
| ST-SEC01-024-BE-06 | AC-SEC01-024-04 | TC-SEC01-024-S04 | `backend/tests/security/test_model_tamper.py` | EPIC-SEC-01 LLD 6.5 |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD (pass 2 adds it to each card). Until then use the LLD steps table named in the card.
- Write the test first. The test-pack card holds the cases; each other card starts by turning its own cases from placeholder to real.
- Reuse, do not rebuild: where a card says `Reuse <class> (EPIC-...)`, call the class and test only the behaviour (DR-01).
- Update the LLD with the code. Status values in the class block: `pseudo`, `elaborated`, `built`. A control class is not `built` before its security test passes and `@owasp <code> <criterion>` is in its block.
- No secret, key, token, image or template in a log line, a reply or a test report.
- Class under 250 lines, method under 30 lines. Where the decision register and the LLD differ, the register applies.

## 8. Open points

| # | Point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | LLD point 19: Pipeline settings are read from an export file | {blue}`pipeline-settings.json` is exported by the DevOps engineer at each release and checked by `PipelineSettingsGate`{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
