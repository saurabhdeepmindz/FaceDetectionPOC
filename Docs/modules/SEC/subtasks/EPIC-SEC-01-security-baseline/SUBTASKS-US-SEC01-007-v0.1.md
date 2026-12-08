# Sub-tasks US-SEC01-007 Input handling: text from users is shown as text on every screen - v0.1

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026. Author: Deepmindz. Status: draft for review. Colours: black is stated or agreed; {blue}blue is Suggested - to confirm{/blue}.

## 1. Purpose and status

This document splits the story into the smallest pieces a developer picks up. Each card names the file, the class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are not changed. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-SEC01-007 Input handling: text from users is shown as text on every screen (BE) |
| Epic | EPIC-SEC-01 Security baseline |
| Built from | `LLD-EPIC-SEC-01-security-baseline-v0.1.md` (reserved ids, file tables, steps, section 7a), `stories.json` (criteria), decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01 to DR-22; the register wins) |
| Sub-tasks | 4 (007-FE-01, 007-FE-02, 007-FE-03, 007-FE-04) |
| Cards changed by the register | 0 |
| Pseudo-code | Not yet written (pass 2); each card points to the LLD steps table |
| Version | v0.1, 5 December 2026 |

**Story.** As a Tenant Admin I want text that contains markup or script to be shown as text and never run so that a stored name cannot attack another user.

## 2. Acceptance criteria and tests

Test case ids: `TC-SEC01-007-<letter><nn>`. S = security test (marker `security`, saved under `test-results/security/`). Security criteria are counted separately (S01, S02, ...); the J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test case ids | Test file and methods | Made to pass by |
|---|---|---|---|---|---|
| AC-SEC01-007-01 | AC-SEC-PLT-14 (security) | Given text that contains markup or script, when it is shown on any screen, then it is shown as text and does not run. | TC-SEC01-007-S01 | `TC-SEC01-007-S01`: `frontend/tests/e2e/script-strings.spec.ts` (ST-SEC01-007-FE-04): `shows_script_strings_as_text` | ST-SEC01-007-FE-01, ST-SEC01-007-FE-04 |


## 3. What must exist first

No foundation sub-tasks (story number 000) are reserved in the LLD for this epic; section 6.0 of the LLD lists shared items only. What must exist before or beside this story:

| Needed | Where it comes from | Used by |
|---|---|---|
| ST-SEC01-028-IN-01 | US-SEC01-028 - SecurityTestKit | ST-SEC01-007-FE-04 |

Stand-ins, ports and open items from the LLD (section 8) that touch this story are in section 8 of this document.

## 4. Work order (test first)

Step 1 is the test-pack card ST-SEC01-007-FE-04: it writes every test of the story as a placeholder. Every other card then starts by writing its own tests from it. The pack card closes last, when all cases pass.

| Order | Sub-task | Tests to write first | Code to write |
|---|---|---|---|
| 1 | ST-SEC01-007-FE-04 | TC-SEC01-007-S01 (all cases of the story, as placeholders) | `frontend/tests/e2e/script-strings.spec.ts` |
| 2 | ST-SEC01-007-FE-01 | TC-SEC01-007-S01; unit file `SafeText.test.tsx` | SafeText, SafeLink |
| 3 | ST-SEC01-007-FE-02 | unit file `csv-safe.test.ts` | escapeCsvCell |
| 4 | ST-SEC01-007-FE-03 | supporting test only | (lint rules) |

## 5. The sub-tasks

### ST-SEC01-007-FE-01 - SafeText, SafeLink

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `frontend/src/components/ui/SafeText/SafeText.tsx` - New<br>`frontend/src/components/ui/SafeText/index.ts` - New<br>`frontend/src/components/ui/SafeText/SafeText.test.tsx` - New (unit test beside the class)<br>`frontend/src/components/ui/SafeLink/SafeLink.tsx` - New<br>`frontend/src/components/ui/SafeLink/index.ts` - New<br>`frontend/src/components/ui/SafeLink/SafeLink.test.tsx` - New (unit test beside the class) |
| Classes and methods | **SafeText**, **SafeLink**: `render({value, max})` of SafeText prints text as text, removes bidi and control characters; `render({href})` of SafeLink allows `https`, `http`, `mailto` only |
| What to do | 1. Write the unit test file `frontend/src/components/ui/SafeText/SafeText.test.tsx` first, one test per method named above; run it and see it fail.<br>2. Create `frontend/src/components/ui/SafeText/SafeText.tsx`; Create `frontend/src/components/ui/SafeText/index.ts`; Create `frontend/src/components/ui/SafeLink/SafeLink.tsx`; Create `frontend/src/components/ui/SafeLink/index.ts`.<br>3. Build what the LLD names: SafeText, SafeLink: `render({value, max})` of SafeText prints text as text, removes bidi and control characters; `render({href})` of SafeLink allows `https`, `http`, `mailto` only.<br>4. Steps of `SafeText.render` (LLD 6.8): 1. Print the value as a React text node; **remove bidirectional and control characters; no `dangerouslySetInnerHTML`**<br>5. Steps of `SafeLink.render` (LLD 6.8): 1. **control:** Allow only `https`, `http`, `mailto`; any other scheme (`javascript:`, `data:`) renders as plain text<br>6. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `frontend/src/components/ui/SafeText/SafeText.test.tsx` (supporting, no TC id; carries US-SEC01-007 and the criterion).<br>`TC-SEC01-007-S01` (AC-SEC-PLT-14) in `frontend/tests/e2e/script-strings.spec.ts` (card ST-SEC01-007-FE-04) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 steps table (`SafeLink.render`, `SafeText.render`) |
| OWASP | A03 · AC-SEC-PLT-14 · Text is shown as text; no raw HTML (SafeText.render) |
| HF reference | Not applicable: no screen of its own; the piece appears inside the screens of other epics (LLD 6.8). No UX test id here. |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; the security test `S01` of `AC-SEC-PLT-14` passes, and `@owasp A03 AC-SEC-PLT-14` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; `/dev` does not mark the class `built` before the security test passes; no UX state of its own; the screen epic proves the states. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-007-FE-02 - escapeCsvCell

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/src/lib/csv-safe.ts` - New<br>`frontend/src/lib/csv-safe.test.ts` - New (unit test beside the class) |
| Classes and methods | **escapeCsvCell**: `escapeCsvCell(value)` prefixes a quote when a cell starts with `=`, `+`, `-`, `@` |
| What to do | 1. Write the unit test file `frontend/src/lib/csv-safe.test.ts` first, one test per method named above; run it and see it fail.<br>2. Create `frontend/src/lib/csv-safe.ts`.<br>3. Build what the LLD names: escapeCsvCell: `escapeCsvCell(value)` prefixes a quote when a cell starts with `=`, `+`, `-`, `@`.<br>4. Steps of `escapeCsvCell` (LLD 6.8): 1. **control:** A cell that starts with `=`, `+`, `-` or `@` gets a leading quote; quotes doubled; line breaks kept inside quotes<br>5. Keep the class under 250 lines and each method under 30 lines (rule); no secret and no personal value in a log line. |
| Depends on | none inside this epic; skeleton files only |
| Test first | Unit test beside the class: `frontend/src/lib/csv-safe.test.ts` (supporting, no TC id; carries US-SEC01-007 and the criterion). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 steps table (`escapeCsvCell`) |
| HF reference | Not applicable: no screen of its own; the piece appears inside the screens of other epics (LLD 6.8). No UX test id here. |
| Done when | the unit tests of the class pass; the class is within 250 lines and 30 lines a method; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-007-FE-03 - (lint rules)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/eslint.config.mjs` - New |
| Classes and methods | (lint rules): no `dangerouslySetInnerHTML`, no `innerHTML`, no `eval`; fails `npm run lint` |
| What to do | 1. Create `frontend/eslint.config.mjs`.<br>2. Build what the LLD names: (lint rules): no `dangerouslySetInnerHTML`, no `innerHTML`, no `eval`; fails `npm run lint`. |
| Depends on | none inside this epic; skeleton files only |
| Test first | No test case of its own. Supporting test (no TC id): {blue}a Vitest unit test beside the file{/blue} that carries US-SEC01-007; the story's cases are closed in ST-SEC01-007-FE-04. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table row (no steps table for this card) |
| HF reference | Not applicable: no screen of its own; the piece appears inside the screens of other epics (LLD 6.8). No UX test id here. |
| Done when | pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


### ST-SEC01-007-FE-04 - ScriptStringsSpec

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `frontend/tests/e2e/script-strings.spec.ts` - New |
| Classes and methods | **ScriptStringsSpec**: `shows_script_strings_as_text(screen)` runs `hostile_strings.json` on each screen epic's text fields |
| What to do | 1. Create `frontend/tests/e2e/script-strings.spec.ts`. Write one test per name in the row above, each a placeholder named from the Given / When / Then of its criterion; it turns real as the control cards are built.<br>2. Mark the tests with the pytest marker `security` (frontend specs: Playwright). Results are saved under `test-results/security/`. |
| Depends on | ST-SEC01-028-IN-01 (SecurityTestKit) - story 028 |
| Test first | This card holds the tests; write them first.<br>`TC-SEC01-007-S01` (AC-SEC-PLT-14): `shows_script_strings_as_text`<br>This is the test-pack card of the story: it closes the story's tests and lists every case (section 2). It is started first and closed when all of them pass. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.8 file table row (no steps table for this card) |
| HF reference | Not applicable: no screen of its own; the piece appears inside the screens of other epics (LLD 6.8). No UX test id here. |
| Done when | every test named in this card exists and runs in the suite `security`; all cases of the story pass: TC-SEC01-007-S01; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; no UX state of its own; the screen epic proves the states. |
| Prevention checks | Not applicable: no guard or client, no multi-row write, no date comparison, no route identifier, no form, no sign-out in this card. |


## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files (first) | LLD section |
|---|---|---|---|---|
| ST-SEC01-007-FE-01 | AC-SEC01-007-01 | TC-SEC01-007-S01 | `frontend/src/components/ui/SafeText/SafeText.tsx` | EPIC-SEC-01 LLD 6.8 |
| ST-SEC01-007-FE-02 | - | - | `frontend/src/lib/csv-safe.ts` | EPIC-SEC-01 LLD 6.8 |
| ST-SEC01-007-FE-03 | - | - | `frontend/eslint.config.mjs` | EPIC-SEC-01 LLD 6.8 |
| ST-SEC01-007-FE-04 | AC-SEC01-007-01 | TC-SEC01-007-S01 | `frontend/tests/e2e/script-strings.spec.ts` | EPIC-SEC-01 LLD 6.8 |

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
