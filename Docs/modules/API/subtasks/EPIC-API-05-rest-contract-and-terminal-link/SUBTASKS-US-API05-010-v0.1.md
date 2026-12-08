# Sub-tasks US-API05-010 Interactive reference page at /docs (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As an Integrator developer I want an interactive reference page, so that I can see every call and try it with a test key.

| Item | Value |
|---|---|
| Story | US-API05-010 Interactive reference page at /docs |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices I), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-10 |
| Sub-tasks | 1 (ST-API05-010-BE-01 to ST-API05-010-BE-01) |
| Criteria | 2 (1 functional, 1 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-010-BE-01**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-010-01 | AC-API-05-14 | Given a non-production environment, when `/docs` is opened, then an interactive reference lists every call, request, reply and code and can send a sample call with a test key. | `TC-API05-010-J01`, `TC-API05-010-P01` | ST-API05-010-BE-01 |
| SC-API05-010-02 | AC-SEC-API-05-16 (security) | {blue}Given the production configuration, when `/docs` and the OpenAPI description are requested, then they follow the decision on documentation in production (Appendix B 5); no debug endpoint is present. | `TC-API05-010-S01` | ST-API05-010-BE-01 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-10 | `TC-API05-010-C10` | `backend/tests/api/test_contract_versions.py` | ST-API05-010-BE-01 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| ST-API05-004-BE-01 `ApiContractSettings` | ST-API05-010-BE-01 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |
| Object of the reference page decision (Appendix B 5), notice period (Appendix B 9), reply compression (Appendix B 8) | ABC and Deepmindz | defaults suggested in section 11 |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-010-BE-01 | `TC-API05-010-C10`, `TC-API05-010-J01`, `TC-API05-010-P01`, `TC-API05-010-S01` | util `docs_page_util.py` (DocsPageUtil) |

## 5. The sub-tasks

### ST-API05-010-BE-01 DocsPageUtil (util, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/utils/docs_page_util.py` (New) |
| Classes and methods | `DocsPageUtil`: `mount_docs`, `_enabled` |
| What to do | **`DocsPageUtil.mount_docs`**<br>1. `_enabled`: read `docs_mode` from `ApiContractSettings`: `on` (sandbox, staging), `key` (needs a key) or `off`.<br>2. Control (A05, AC-SEC-API-05-16): {blue}in production the page and `/openapi.json` are off or behind a key (decision of Appendix B 5); no debug route exists.{/blue}<br>3. Serve the page assets from the locked package, not from a CDN. |
| Depends on | ST-API05-004-BE-01 `ApiContractSettings`; this card writes the story's tests first |
| Test first | `TC-API05-010-C10` in `backend/tests/api/test_contract_versions.py`; `TC-API05-010-J01` in `backend/apps/recognition_api/utils/test_docs_page_util.py`; `TC-API05-010-P01` in `backend/tests/api/test_contract_versions.py`; `TC-API05-010-S01` in `backend/tests/security/test_contract_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 slice I, steps table |
| OWASP | A05 · AC-SEC-API-05-16 · {blue}In production `/docs` and the OpenAPI description are off or behind a key; no debug route{/blue} |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-05-16 passes, and `@owasp A05 AC-SEC-API-05-16` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-010-BE-01 | AC-API-05-14, AC-SEC-API-05-16 | TC-API05-010-C10, TC-API05-010-J01, TC-API05-010-P01, TC-API05-010-S01 | `backend/apps/recognition_api/utils/docs_page_util.py` | 6.9 slice I |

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
| 1 | FR-031.1 says every endpoint needs a key, but health is public and `/docs` is not covered (LLD point 4) | {blue}Reword: every call except the written public routes.{/blue} | Open: suggested answer applies |
| 2 | `/docs` in production (LLD point 5) | {blue}On in sandbox and staging; in production behind a key or off, with the OpenAPI file and the guide handed over. `docs_mode` in settings.{/blue} | Open: suggested answer applies |
| 3 | LLD names no P or C file for the cases of this story. | {blue}Suggested: use `backend/tests/api/test_contract_versions.py` (reserved by ST-API05-015-IN-04).{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
