# Sub-tasks US-API05-011 Integration guide for ABC's developers (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As an Integrator developer I want a written guide with examples, so that I can get a key, enrol one employee and run a check in a day.

| Item | Value |
|---|---|
| Story | US-API05-011 Integration guide for ABC's developers |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | INT (integration; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices J), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | none owned (test, document or integration story) |
| Sub-tasks | 1 (ST-API05-011-IN-01 to ST-API05-011-IN-01) |
| Criteria | 1 (1 functional, 0 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-011-IN-01**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-011-01 | AC-API-05-16 | {blue}Given the integration guide, when it is read by ABC's developer, then it holds request and reply examples, the code list and capture guidelines (distance, lighting, number of photos), and walks through get a key, enrol one employee, run a check. | `TC-API05-011-P01`, `TC-API05-011-E01` | ST-API05-011-IN-01 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-10 | `TC-API05-011-C10` | `backend/tests/api/test_contract_versions.py` | ST-API05-011-IN-01 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| none outside this story | - | - |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| none | - | - |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-011-IN-01 | `TC-API05-011-C10`, `TC-API05-011-E01`, `TC-API05-011-P01` | doc `FDAPI-Integration-Guide-v0.1.md` |

## 5. The sub-tasks

### ST-API05-011-IN-01 FDAPI-Integration-Guide-v0.1.md (doc, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `docs/guides/FDAPI-Integration-Guide-v0.1.md` (New) |
| Classes and methods | document, no class |
| What to do | 1. Write the guide in English, in Markdown, rendered to HTML (blue: author, language and place are to be confirmed).<br>2. Contents: get a key (Tenant Admin); enrol one employee; run a check; request and reply examples taken from the OpenAPI file (never invented); the code table of Annex D.5; capture guidelines (distance, lighting, number of photos; values from HLD 12.3); versioning and the notice period; the sandbox.<br>3. Test values only: no secret appears in an example.<br>4. Review with ABC. |
| Depends on | this card writes the story's tests first |
| Test first | `TC-API05-011-C10` in `backend/tests/api/test_contract_versions.py`; `TC-API05-011-E01` in `backend/tests/e2e/test_terminal_link.py`; `TC-API05-011-P01` in `backend/tests/api/test_contract_versions.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.10 slice J |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-011-IN-01 | AC-API-05-16 | TC-API05-011-C10, TC-API05-011-E01, TC-API05-011-P01 | `docs/guides/FDAPI-Integration-Guide-v0.1.md` | 6.10 slice J |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD steps; when pass 2 of the LLD exists the card gains the file path, and `@status` moves pseudo -> elaborated -> built.
- Test first: write the failing test of the card from the criterion's Given / When / Then, then the code, then run it green.
- Reuse the platform classes of EPIC-SEC-01 (and the owners named by the decision register); never build a copy.
- Limits: 250 lines a class, 30 lines a method; one job per class; the router stays thin.
- Update the LLD with the code when a file, class or method changes; the sub-task id never changes.
- No secret, key, image, template or token in a log line, a reply or a test fixture; use test values only.
- A control card is not marked built until its security test passes and `@owasp <code> <criterion>` is in the class block.

## 8. Open points

| # | Question | Suggested answer | Decision made |
|---|---|---|---|
| 1 | Notice period for an old version (LLD point 9) | {blue}6 months, stated in the guide; ABC to confirm.{/blue} | Open: suggested answer applies |
| 2 | Integration guide: author, language, format, place (LLD point 13) | {blue}Deepmindz, English, Markdown rendered to HTML, in `docs/guides/`.{/blue} | Open: suggested answer applies |
| 3 | Request examples (LLD point 14) | {blue}Take them from the OpenAPI file; do not invent them here.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
