# Sub-tasks US-SEC01-006 Input handling: hostile text, line breaks and operating-system commands - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-006 Input handling: hostile text, line breaks and operating-system commands (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 5 (006-BE-01, 006-BE-02, 006-BE-03, 006-BE-04, 006-BE-05) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a security reviewer I want quotes, comments and statement separators to be plain text, line breaks to be removed from headers, logs and e-mail headers, and no command ever started from input so that no query, header or command is altered.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-006-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-006-01 | AC-SEC-PLT-13 (security) | Given hostile strings (quote, comment, statement separator) in any field or search, when they are sent, then they are treated as plain text and no query is altered. | TC-SEC01-006-S01 | `TC-SEC01-006-S01`: `backend/tests/security/test_injection.py`, `backend/tests/security/test_line_breaks.py` (ST-SEC01-006-BE-04): `test_hostile_string_is_plain_text`<br>`TC-SEC01-006-S01`: `backend/scripts/test_gate_static_rules.py` (ST-SEC01-006-BE-05) (case names to be fixed from the criterion at pass 2) | ST-SEC01-006-BE-01, ST-SEC01-006-BE-04, ST-SEC01-006-BE-05 |
| AC-SEC01-006-02 | AC-SEC-PLT-17 (security) | {blue}Given a value with line-break characters in a field that is written to a response header, a log line or an e-mail header, when it is used, then the line breaks are removed or encoded and no extra header, log entry or e-mail recipient appears.{/blue} | TC-SEC01-006-S02 | `TC-SEC01-006-S02`: `backend/tests/security/test_injection.py`, `backend/tests/security/test_line_breaks.py` (ST-SEC01-006-BE-04): `test_no_extra_header_log_entry_or_recipient` | ST-SEC01-006-BE-02, ST-SEC01-006-BE-04 |
| AC-SEC01-006-03 | AC-SEC-PLT-18 (security) | {blue}Given the code, when it is scanned, then no operating-system command is started from input and no shell is used; where a command is unavoidable, the arguments are fixed or whitelisted.{/blue} | TC-SEC01-006-S03 | `TC-SEC01-006-S03`: `backend/scripts/test_gate_static_rules.py` (ST-SEC01-006-BE-05) (case names to be fixed from the criterion at pass 2) | ST-SEC01-006-BE-05 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-005-BE-02 | US-SEC01-005 - ListQueryModel | ST-SEC01-006-BE-01 |
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-006-BE-04 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-006-BE-04: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-006-BE-04 | TC-SEC01-006-S01, TC-SEC01-006-S02 (all cases of the story, as placeholders) | `backend/tests/data/hostile_strings.json` |
| 2 | ST-SEC01-006-BE-01 | TC-SEC01-006-S01; unit file `test_safe_query_service.py` | SafeQueryService |
| 3 | ST-SEC01-006-BE-02 | TC-SEC01-006-S02; unit file `test_line_break_sanitizer_service.py` | LineBreakSanitizerService |
| 4 | ST-SEC01-006-BE-03 | unit file `test_mail_header_service.py` | MailHeaderService |
| 5 | ST-SEC01-006-BE-05 | TC-SEC01-006-S03; unit file `test_gate_static_rules.py` | StaticRulesGate |

## 5. The sub-tasks

### ST-SEC01-006-BE-01 - SafeQueryService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/database/services/safe_query_service.py` - New<br>`backend/libs/database/services/test_safe_query_service.py` - New (unit test beside the class) |
| Classes and methods | **SafeQueryService**: `like_pattern(text)` escapes `%` and `_`; `order_by(statement, model, sort, allowed)` |
| What to do | 1. Write the unit test file `backend/libs/database/services/test_safe_query_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/database/services/safe_query_service.py`.<br>3. Build what the LLD names: SafeQueryService: `like_pattern(text)` escapes `%` and `_`; `order_by(statement, model, sort, allowed)`.<br>4. Steps of `SafeQueryService.like_pattern` and `order_by` (LLD 6.2): 1. **control:** Escape `%`, `_` and the escape character; sort column comes from the allowed map, never from text<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | ST-SEC01-005-BE-02 (ListQueryModel) - story 005 |
| Test first | Unit test beside the class: `backend/libs/database/services/test_safe_query_service.py` (supporting, no TC id; carries US-SEC01-006 and the criterion).<br>`TC-SEC01-006-S01` (AC-SEC-PLT-13) in `backend/tests/security/test_injection.py`, `backend/tests/security/test_line_breaks.py` (card ST-SEC01-006-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 steps table (`SafeQueryService.like_pattern` and `order_by`) |
| OWASP | A03 · AC-SEC-PLT-13 · Parameterised queries only; search text escaped (SafeQueryService.like_pattern) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-13` passes, and `@owasp A03 AC-SEC-PLT-13` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-006-BE-02 - LineBreakSanitizerService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/services/line_break_sanitizer_service.py` - New<br>`backend/libs/common/services/test_line_break_sanitizer_service.py` - New (unit test beside the class) |
| Classes and methods | **LineBreakSanitizerService**: `clean(value)` removes CR, LF and other control characters; `clean_all(mapping)` |
| What to do | 1. Write the unit test file `backend/libs/common/services/test_line_break_sanitizer_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/services/line_break_sanitizer_service.py`.<br>3. Build what the LLD names: LineBreakSanitizerService: `clean(value)` removes CR, LF and other control characters; `clean_all(mapping)`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/services/test_line_break_sanitizer_service.py` (supporting, no TC id; carries US-SEC01-006 and the criterion).<br>`TC-SEC01-006-S02` (AC-SEC-PLT-17) in `backend/tests/security/test_injection.py`, `backend/tests/security/test_line_breaks.py` (card ST-SEC01-006-BE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| OWASP | {blue}A03 · AC-SEC-PLT-17 · Line breaks removed from values that go into headers, logs and e-mail (LineBreakSanitizerService.clean){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S02` of `AC-SEC-PLT-17` passes, and `@owasp A03 AC-SEC-PLT-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-006-BE-03 - MailHeaderService

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/services/mail_header_service.py` - New<br>`backend/libs/common/services/test_mail_header_service.py` - New (unit test beside the class) |
| Classes and methods | **MailHeaderService**: `build(to, subject)` returns safe header values; refuses an address with a line break or a second recipient |
| What to do | 1. Write the unit test file `backend/libs/common/services/test_mail_header_service.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/libs/common/services/mail_header_service.py`.<br>3. Build what the LLD names: MailHeaderService: `build(to, subject)` returns safe header values; refuses an address with a line break or a second recipient.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/libs/common/services/test_mail_header_service.py` (supporting, no TC id; carries US-SEC01-006 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Date rule: compare days and times through `ClockService` (the shared day helper); {blue}a case with the clock at 23:00 local time{/blue} |


### ST-SEC01-006-BE-04 - TestInjection, TestLineBreaks

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/tests/data/hostile_strings.json` - New<br>`backend/tests/security/test_injection.py` - New<br>`backend/tests/security/test_line_breaks.py` - New |
| Classes and methods | **TestInjection**, **TestLineBreaks**: `test_hostile_string_is_plain_text(field)`; `test_no_extra_header_log_entry_or_recipient` (log and mail trap) |
| What to do | 1. Create `backend/tests/data/hostile_strings.json`, `backend/tests/security/test_injection.py`, `backend/tests/security/test_line_breaks.py`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-006-S01` (AC-SEC-PLT-13): `test_hostile_string_is_plain_text`<br>`TC-SEC01-006-S02` (AC-SEC-PLT-17): `test_no_extra_header_log_entry_or_recipient`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-006-S01, TC-SEC01-006-S02, TC-SEC01-006-S03; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-006-BE-05 - StaticRulesGate

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/scripts/gate_static_rules.py` - New<br>`backend/scripts/test_gate_static_rules.py` - New (unit test beside the class) |
| Classes and methods | **StaticRulesGate**: `run(root)` fails on: shell or command from input, string-built SQL, `pickle`, `random` in security code, `eval`/`exec`; `scan_file(path)` |
| What to do | 1. Write the unit test file `backend/scripts/test_gate_static_rules.py` first, one test per method named above; run it and see it fail.<br>2. Create `backend/scripts/gate_static_rules.py`.<br>3. Build what the LLD names: StaticRulesGate: `run(root)` fails on: shell or command from input, string-built SQL, `pickle`, `random` in security code, `eval`/`exec`; `scan_file(path)`.<br>4. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `backend/scripts/test_gate_static_rules.py` (supporting, no TC id; carries US-SEC01-006 and the criterion).<br>`TC-SEC01-006-S03` (AC-SEC-PLT-18) in `backend/scripts/test_gate_static_rules.py` (card ST-SEC01-006-BE-05) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.2 file table row (no steps table for this card) |
| OWASP | {blue}A03 · AC-SEC-PLT-18 · No shell and no command from input (static rule) (StaticRulesGate.run){/blue} |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S03` of `AC-SEC-PLT-18` passes, and `@owasp A03 AC-SEC-PLT-18` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-006-BE-01 | AC-SEC01-006-01 | TC-SEC01-006-S01 | `backend/libs/database/services/safe_query_service.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-006-BE-02 | AC-SEC01-006-02 | TC-SEC01-006-S02 | `backend/libs/common/services/line_break_sanitizer_service.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-006-BE-03 | - | - | `backend/libs/common/services/mail_header_service.py` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-006-BE-04 | AC-SEC01-006-01, AC-SEC01-006-02 | TC-SEC01-006-S01, TC-SEC01-006-S02 | `backend/tests/data/hostile_strings.json` | EPIC-SEC-01 LLD 6.2 |
| ST-SEC01-006-BE-05 | AC-SEC01-006-01, AC-SEC01-006-03 | TC-SEC01-006-S01, TC-SEC01-006-S03 | `backend/scripts/gate_static_rules.py` | EPIC-SEC-01 LLD 6.2 |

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
