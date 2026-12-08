# Sub-tasks US-SEC01-017 Audit and logging: sensitive fields masked in replies and logs - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-017 Audit and logging: sensitive fields masked in replies and logs (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 5 (017-BE-01, 017-BE-02, 017-BE-03, 017-BE-04, 017-BE-05) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a security reviewer I want face templates, key secrets, password hashes, second-factor secrets and tokens to be masked or left out of every reply and log line, and a scan of test logs to find none, so that nothing sensitive leaks through output.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-017-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-017-01 | AC-SEC-PLT-09 (security) | Given a response or a log line that carries a sensitive field (face template, API key secret, password hash, second-factor secret, tokens), when it is produced, then the field is masked or left out. | TC-SEC01-017-S01 | `TC-SEC01-017-S01`: `backend/tests/security/test_masking.py` (ST-SEC01-017-BE-05): `test_response_leaves_out_field` | ST-SEC01-017-BE-01, ST-SEC01-017-BE-05 |
| AC-SEC01-017-02 | AC-SEC-PLT-48 (security) | Given the logs of a test run, when they are scanned, then no secret, image, face template or unmasked sensitive value is present. | TC-SEC01-017-S02 | `TC-SEC01-017-S02`: `backend/scripts/test_gate_log_scan.py` (ST-SEC01-017-BE-04) (case names to be fixed from the criterion at pass 2) | ST-SEC01-017-BE-02, ST-SEC01-017-BE-04 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-006-BE-02 | US-SEC01-006 - LineBreakSanitizerService | ST-SEC01-017-BE-02 |
| ST-SEC01-023-BE-01 | US-SEC01-023 - GateResult, SecretsScanGate | ST-SEC01-017-BE-04 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-017-BE-05 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-017-BE-05: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-017-BE-05 | TC-SEC01-017-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_masking.py` |
| 2 | ST-SEC01-017-BE-01 | TC-SEC01-017-S01; unit file `test_sensitive_field_policy.py` | SensitiveFieldPolicy |
| 3 | ST-SEC01-017-BE-02 | TC-SEC01-017-S02; unit file `test_log_masking_service.py` | LogMaskingService |
| 4 | ST-SEC01-017-BE-03 | unit file `test_base_presenter.py` | BasePresenter |
| 5 | ST-SEC01-017-BE-04 | TC-SEC01-017-S02; unit file `test_gate_log_scan.py` | LogScanGate |

## 5. The sub-tasks

### ST-SEC01-017-BE-01 - SensitiveFieldPolicy

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/common/policies/sensitive_field_policy.py` - New<br>`backend/libs/common/policies/test_sensitive_field_policy.py` - New (unit test beside the class) |
| Classes and methods | **SensitiveFieldPolicy**: `SENSITIVE_FIELDS`, `is_sensitive(name)`, `mask(value)`, `strip(mapping)` (drop or mask, nested) |
| What to do | 1. Write the unit test file `backend/libs/common/policies/test_sensitive_field_policy.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/policies/sensitive_field_policy.py`.<br>3. Build what the LLD names: SensitiveFieldPolicy: `SENSITIVE_FIELDS`, `is_sensitive(name)`, `mask(value)`, `strip(mapping)` (drop or mask, nested).<br>4. Steps of `SensitiveFieldPolicy.strip` (LLD 6.4): 1. **Drop or mask, at any depth, every field named in `SENSITIVE_FIELDS`** (face template, API key secret, password hash, second-factor secret, session and refresh values, employee id with name in logs)<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/policies/test_sensitive_field_policy.py` (supporting, no TC id; carries US-SEC01-017 and the criterion).<br>`TC-SEC01-017-S01` (AC-SEC-PLT-09) in `backend/tests/security/test_masking.py` (card ST-SEC01-017-BE-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table (`SensitiveFieldPolicy.strip`) |
| OWASP | A02 · AC-SEC-PLT-09 · Sensitive fields masked or left out of replies and log lines (SensitiveFieldPolicy.strip) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-09` passes, and `@owasp A02 AC-SEC-PLT-09` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-017-BE-02 - LogMaskingService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/observability/services/log_masking_service.py` - New<br>`backend/libs/observability/services/test_log_masking_service.py` - New (unit test beside the class) |
| Classes and methods | **LogMaskingService**: `filter(record)` masks sensitive fields, removes line breaks, never logs images, templates, passwords, keys, codes or tokens |
| What to do | 1. Write the unit test file `backend/libs/observability/services/test_log_masking_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/observability/services/log_masking_service.py`.<br>3. Build what the LLD names: LogMaskingService: `filter(record)` masks sensitive fields, removes line breaks, never logs images, templates, passwords, keys, codes or tokens.<br>4. Steps of `LogMaskingService.filter` (LLD 6.4): 1. **control:** Mask sensitive fields and token-shaped strings; remove line breaks; never log an image or a template<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-006-BE-02 (LineBreakSanitizerService) - story 006<br>ST-SEC01-017-BE-01 (SensitiveFieldPolicy) |
| Test first | Unit test beside the class: `backend/libs/observability/services/test_log_masking_service.py` (supporting, no TC id; carries US-SEC01-017 and the criterion).<br>`TC-SEC01-017-S02` (AC-SEC-PLT-48) in `backend/scripts/test_gate_log_scan.py` (card ST-SEC01-017-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table (`LogMaskingService.filter`) |
| OWASP | A02 · AC-SEC-PLT-48 · No secret or template in logs (second code of the criterion) (LogMaskingService.filter) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-48` passes, and `@owasp A02 AC-SEC-PLT-48` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-017-BE-03 - BasePresenter

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/apps/recognition_api/presenters/base_presenter.py` - New<br>`backend/apps/admin_api/presenters/base_presenter.py` - New<br>`backend/apps/recognition_api/presenters/test_base_presenter.py` - New (unit test beside the class) |
| Classes and methods | **BasePresenter**: `present(model, allowed_fields)` returns only listed fields, then `SensitiveFieldPolicy.strip` |
| What to do | 1. Write the unit test file `backend/apps/recognition_api/presenters/test_base_presenter.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/apps/recognition_api/presenters/base_presenter.py`; Create `backend/apps/admin_api/presenters/base_presenter.py`.<br>3. Build what the LLD names: BasePresenter: `present(model, allowed_fields)` returns only listed fields, then `SensitiveFieldPolicy.strip`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-017-BE-01 (SensitiveFieldPolicy) |
| Test first | Unit test beside the class: `backend/apps/recognition_api/presenters/test_base_presenter.py` (supporting, no TC id; carries US-SEC01-017 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-017-BE-04 - LogScanGate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/scripts/gate_log_scan.py` - New<br>`backend/scripts/test_gate_log_scan.py` - New (unit test beside the class) |
| Classes and methods | **LogScanGate**: `run(log_folder)` scans test-run logs for keys, tokens, hashes, base64 images, 512-value vectors |
| What to do | 1. Write the unit test file `backend/scripts/test_gate_log_scan.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/scripts/gate_log_scan.py`.<br>3. Build what the LLD names: LogScanGate: `run(log_folder)` scans test-run logs for keys, tokens, hashes, base64 images, 512-value vectors.<br>4. Steps of `LogScanGate.run` (LLD 6.4): 1. **control:** Scan the logs written by a test run for key shapes, tokens, hashes, base64 images, 512-value vectors; any hit fails the build<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-023-BE-01 (GateResult) - story 023 |
| Test first | Unit test beside the class: `backend/scripts/test_gate_log_scan.py` (supporting, no TC id; carries US-SEC01-017 and the criterion).<br>`TC-SEC01-017-S02` (AC-SEC-PLT-48) in `backend/scripts/test_gate_log_scan.py` (card ST-SEC01-017-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 steps table (`LogScanGate.run`) |
| OWASP | A09 · AC-SEC-PLT-48 · Log scan finds no secret, image or template (LogScanGate.run) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-48` passes, and `@owasp A09 AC-SEC-PLT-48` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-017-BE-05 - TestMasking

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_masking.py` - New |
| Classes and methods | **TestMasking**: `test_response_leaves_out_field(field)`, `test_log_masks_field(field)` one case per sensitive field |
| What to do | 1. Create `backend/tests/security/test_masking.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-017-S01` (AC-SEC-PLT-09): `test_response_leaves_out_field`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-017-S01, TC-SEC01-017-S02; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-017-BE-01 | AC-SEC01-017-01 | TC-SEC01-017-S01 | `backend/libs/common/policies/sensitive_field_policy.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-017-BE-02 | AC-SEC01-017-02 | TC-SEC01-017-S02 | `backend/libs/observability/services/log_masking_service.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-017-BE-03 | - | - | `backend/apps/recognition_api/presenters/base_presenter.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-017-BE-04 | AC-SEC01-017-02 | TC-SEC01-017-S02 | `backend/scripts/gate_log_scan.py` | EPIC-SEC-01 LLD 6.4 |
| ST-SEC01-017-BE-05 | AC-SEC01-017-01 | TC-SEC01-017-S01 | `backend/tests/security/test_masking.py` | EPIC-SEC-01 LLD 6.4 |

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
| 1 | No open point for this story beyond the LLD. | - | - |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
