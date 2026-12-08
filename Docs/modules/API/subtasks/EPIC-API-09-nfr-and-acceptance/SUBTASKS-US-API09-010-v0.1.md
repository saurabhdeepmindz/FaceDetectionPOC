# Sub-tasks US-API09-010 Encryption, memory-only photos and clean logs are proved - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API09-010 Encryption, memory-only photos and clean logs are proved (BE) |
| Epic | EPIC-API-09 Non-functional requirements and acceptance |
| Built from | `LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 4 (010-BE-01, 010-BE-02, 010-BE-03, 010-BE-04) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a security reviewer I want proof that connections and stored data are encrypted, photos stay in memory and logs hold no key, image, secret or template so that FR-044.2 is demonstrated.

## 2. Acceptance criteria and tests

Test case ids: `TC-API09-010-<letter><nn>`. J = unit test (pytest, beside the code); P = API test (pytest and httpx); S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-API09-010-01 | AC-API-09-11 | Encrypted connection and storage. Given the entry point and the storage settings, when they are checked, then connections use the TLS version fixed in Appendix B (FR-044.2 says 1.3) and stored data and backups are encrypted with AES-256. | TC-API09-010-J01<br>TC-API09-010-P01 | `TC-API09-010-J01`: no J test file of this epic fits this criterion; the cases sit beside the reused class (see Depends on of the cards that make it pass); names fixed from the criterion at pass 2<br>`TC-API09-010-P01`: `backend/tests/api/test_acceptance_privacy_proofs.py` (ST-API09-010-BE-04): `test_tls_and_storage_settings_match_decision` | ST-API09-010-BE-01, ST-API09-010-BE-04 |
| AC-API09-010-02 | AC-API-09-12 | Live photos in memory only. Given photos sent to any call, when the call ends, then no image is on disk (proved by AC-API-07-07 to 09). | TC-API09-010-J02<br>TC-API09-010-P02 | `TC-API09-010-J02`: no J test file of this epic fits this criterion; the cases sit beside the reused class (see Depends on of the cards that make it pass); names fixed from the criterion at pass 2<br>`TC-API09-010-P02`: `backend/tests/api/test_acceptance_privacy_proofs.py` (ST-API09-010-BE-04): `test_memory_only_proofs_of_api07_pass` | ST-API09-010-BE-01, ST-API09-010-BE-04 |
| AC-API09-010-03 | AC-SEC-API-09-14 (security) | Keys and images never logged. Given the logs of a test run, when they are scanned, then no key, secret, image or template is present. | TC-API09-010-S01 | `TC-API09-010-S01`: `backend/tests/security/test_log_scan_util.py` (ST-API09-010-BE-02): `test_detects_key_pattern`, `test_ignores_clean_line`<br>`TC-API09-010-S01`: `backend/tests/security/test_acceptance_log_scan.py` (ST-API09-010-BE-03): `test_logs_of_full_run_hold_no_key_image_template_secret` | ST-API09-010-BE-01, ST-API09-010-BE-03, ST-API09-010-BE-02 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) | Platform or another epic; reused, not rebuilt | ST-API09-010-BE-02, ST-API09-010-BE-03, ST-API09-010-BE-04 |
| Reuse LogMaskingService (EPIC-SEC-01, ST-SEC01-017-BE-02) | Platform or another epic; reused, not rebuilt | ST-API09-010-BE-03 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-API09-010-BE-03: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-API09-010-BE-03 | TC-API09-010-S01 (all cases of the story, as placeholders) | `backend/tests/security/test_acceptance_log_scan.py` |
| 2 | ST-API09-010-BE-02 | TC-API09-010-S01 | `backend/tests/security/test_log_scan_util.py` (tests only) |
| 3 | ST-API09-010-BE-04 | TC-API09-010-P01, TC-API09-010-P02 | `backend/tests/api/test_acceptance_privacy_proofs.py` (tests only) |
| 4 | ST-API09-010-BE-01 | TC-API09-010-J01, TC-API09-010-P01, TC-API09-010-J02, TC-API09-010-P02, TC-API09-010-S01 | LogScanner |

## 5. The sub-tasks

### ST-API09-010-BE-01 - LogScanner

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/log_scan_util.py` - New |
| Classes and methods | `LogScanner`: `scan`. Finds key, secret, image or template patterns in the logs of a run |
| What to do | 1. Create `backend/tests/security/log_scan_util.py`.<br>2. Build what the LLD names: `LogScanner`: `scan`. Finds key, secret, image or template patterns in the logs of a run.<br>3. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | `TC-API09-010-J01` (AC-API-09-11): no J test file of this epic fits; the cases sit beside the reused class, names fixed at pass 2<br>`TC-API09-010-P01` (AC-API-09-11) in `backend/tests/api/test_acceptance_privacy_proofs.py` (card ST-API09-010-BE-04)<br>`TC-API09-010-J02` (AC-API-09-12): no J test file of this epic fits; the cases sit beside the reused class, names fixed at pass 2<br>`TC-API09-010-P02` (AC-API-09-12) in `backend/tests/api/test_acceptance_privacy_proofs.py` (card ST-API09-010-BE-04)<br>`TC-API09-010-S01` (AC-SEC-API-09-14) in `backend/tests/security/test_log_scan_util.py` (card ST-API09-010-BE-02) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 file table row (no steps table for this card) |
| OWASP | A02 · AC-SEC-API-09-14 · No key, secret, image or template in the logs of a full test run (LogScanner.scan) |
| Done when | the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-API-09-14` passes, and `@owasp A02 AC-SEC-API-09-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-010-BE-02 - TestLogScanner

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_log_scan_util.py` - New |
| Classes and methods | `TestLogScanner`: `test_detects_key_pattern`, `test_ignores_clean_line` |
| What to do | 1. Create `backend/tests/security/test_log_scan_util.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-API09-010-BE-01 (LogScanner)<br>Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-010-S01` (AC-SEC-API-09-14): `test_detects_key_pattern`, `test_ignores_clean_line` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-010-BE-03 - TestAcceptanceLogScan

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/security/test_acceptance_log_scan.py` - New |
| Classes and methods | `TestAcceptanceLogScan`: `test_logs_of_full_run_hold_no_key_image_template_secret`. Calls `LogMaskingService.filter` (EPIC-SEC-01) in a negative test |
| What to do | 1. Create `backend/tests/security/test_acceptance_log_scan.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | Reuse LogMaskingService (EPIC-SEC-01, ST-SEC01-017-BE-02)<br>Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-010-S01` (AC-SEC-API-09-14): `test_logs_of_full_run_hold_no_key_image_template_secret`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 file table row (no steps table for this card) |
| OWASP | A09 · AC-SEC-API-09-14 · Logs of a full test run hold no key, secret, image or template (scan) (TestAcceptanceLogScan.test_logs_of_full_run_hold_no_key_image_template_secret) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-API09-010-J01, TC-API09-010-P01, TC-API09-010-J02, TC-API09-010-P02, TC-API09-010-S01; the security test `S01` of `AC-SEC-API-09-14` passes, and `@owasp A09 AC-SEC-API-09-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-API09-010-BE-04 - TestAcceptancePrivacyProofs

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/test_acceptance_privacy_proofs.py` - New |
| Classes and methods | `TestAcceptancePrivacyProofs`: `test_tls_and_storage_settings_match_decision`, `test_memory_only_proofs_of_api07_pass` |
| What to do | 1. Create `backend/tests/api/test_acceptance_privacy_proofs.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built. |
| Depends on | Reuse SecurityTestKit (EPIC-SEC-01, ST-SEC01-028-IN-01) |
| Test first | This card holds the tests; write them first.<br>`TC-API09-010-P01` (AC-API-09-11): `test_tls_and_storage_settings_match_decision`<br>`TC-API09-010-P02` (AC-API-09-12): `test_memory_only_proofs_of_api07_pass` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite; its cases pass once the cards that build the behaviour are done; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-API09-010-BE-01 | AC-API09-010-01, AC-API09-010-02, AC-API09-010-03 | TC-API09-010-J01, TC-API09-010-P01, TC-API09-010-J02, TC-API09-010-P02, TC-API09-010-S01 | `backend/tests/security/log_scan_util.py` | EPIC-API-09 LLD 6.10 |
| ST-API09-010-BE-02 | AC-API09-010-03 | TC-API09-010-S01 | `backend/tests/security/test_log_scan_util.py` | EPIC-API-09 LLD 6.10 |
| ST-API09-010-BE-03 | AC-API09-010-03 | TC-API09-010-S01 | `backend/tests/security/test_acceptance_log_scan.py` | EPIC-API-09 LLD 6.10 |
| ST-API09-010-BE-04 | AC-API09-010-01, AC-API09-010-02 | TC-API09-010-J01, TC-API09-010-P01, TC-API09-010-J02, TC-API09-010-P02 | `backend/tests/api/test_acceptance_privacy_proofs.py` | EPIC-API-09 LLD 6.10 |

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
| 1 | TBD-API09-B04: TLS minimum version (Appendix B B-04) | {blue}Use the Suggested stand-in of the LLD (section 8); change by setting only{/blue} | Open |
| 2 | LLD point B-04: TLS 1.3 against 1.2 or higher. | {blue}Decide with EPIC-API-07 B-02 after checking the terminal.{/blue} | Open |

## 9. Version history

| Version | Date | Change |
|---|---|---|
| v0.1 | 5 December 2026 | First draft from the LLD v0.1, stories v0.1 and the decision register (no pseudo-code yet) |
