# Sub-tasks US-API05-009 Versioned paths and the OpenAPI file generated from code (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As an Integrator developer I want the OpenAPI file to equal the live contract and old versions to keep working, so that my integration does not break.

| Item | Value |
|---|---|
| Story | US-API05-009 Versioned paths and the OpenAPI file generated from code |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices I), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-09 |
| Sub-tasks | 3 (ST-API05-009-BE-01 to ST-API05-009-BE-03) |
| Criteria | 3 (2 functional, 1 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-009-BE-03**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-009-01 | AC-API-05-11 | {blue}Given the interface, when a breaking change is released, then it is published under a new version path, and `/v1` keeps working for a notice period (the length is open, Appendix B 9). | `TC-API05-009-J01`, `TC-API05-009-P01` | ST-API05-009-BE-03 |
| SC-API05-009-02 | AC-API-05-15 | Given a release build, when the pipeline runs, then the OpenAPI 3 file is generated from the code, committed in `docs/openapi/` and equals the live description; a difference fails the build. | `TC-API05-009-J02`, `TC-API05-009-P02` | ST-API05-009-BE-01 |
| SC-API05-009-03 | AC-SEC-API-05-17 (security) | Given the reference page libraries, when the build runs, then they come from the lock file and the dependency audit passes (critical and high findings with a fix stop the build). | `TC-API05-009-S01` | ST-API05-009-BE-03 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-09 | `TC-API05-009-C09` | `backend/tests/api/test_contract_versions.py` | ST-API05-009-BE-03 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse PipelineGates.dependency_audit (EPIC-SEC-01) | ST-API05-009-BE-03 | build it in its own epic first, or use the stand-in below |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |
| Object of the reference page decision (Appendix B 5), notice period (Appendix B 9), reply compression (Appendix B 8) | ABC and Deepmindz | defaults suggested in section 11 |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-009-BE-03 | `TC-API05-009-C09`, `TC-API05-009-J01`, `TC-API05-009-J02`, `TC-API05-009-P01`, `TC-API05-009-P02`, `TC-API05-009-S01` (the full list of the story) | script `check.sh` |
| 2 | ST-API05-009-BE-01 | `TC-API05-009-J02`, `TC-API05-009-P02` | code `export_openapi.py` (OpenApiExporter) |
| 3 | ST-API05-009-BE-02 | supporting test (no case id) | json `openapi.json` |

## 5. The sub-tasks

### ST-API05-009-BE-01 OpenApiExporter (code, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/scripts/export_openapi.py` (New) |
| Classes and methods | `OpenApiExporter`: `export`, `compare` |
| What to do | **`OpenApiExporter.export`**<br>1. Build the app with `create_app` (test profile) and dump `app.openapi()` as sorted JSON.<br>2. Write to `docs/openapi/openapi.json`.<br>**`OpenApiExporter.compare`**<br>1. Export to a temporary file and compare with the committed file.<br>2. Any difference fails `make check` with the changed paths listed (AC-API-05-15). Also checks that every path of FR-031.1 and Annex D.3 is present under `/v1` (AC-API-05-01). |
| Depends on | ST-API05-009-BE-03 (the story's tests are written first) |
| Test first | `TC-API05-009-J02` in `backend/scripts/test_export_openapi.py`; `TC-API05-009-P02` in `backend/tests/api/test_contract_versions.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 slice I, steps table |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-009-BE-02 openapi.json (json, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `docs/openapi/openapi.json` (New) |
| Classes and methods | generated file, committed |
| What to do | 1. Generate `docs/openapi/openapi.json` with `OpenApiExporter.export`; commit the file.<br>2. Never edit it by hand: `make check` compares it with a fresh export and fails on any difference.<br>3. It must show every path of FR-031.1 and Annex D.3 under `/v1`. |
| Depends on | ST-API05-009-BE-03 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/tests/api/test_contract_versions.py` (no case id of its own; carries US-API05-009). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 slice I |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-009-BE-03 check.sh (script, extend)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `scripts/check.sh` (Extend) |
| Classes and methods | shell gate: adds export, compare and the dependency audit steps |
| What to do | **`scripts/check.sh (new steps)`**<br>1. Run the export compare.<br>2. Control (A06, AC-SEC-API-05-17): run the dependency audit of the platform gate; critical and high findings with a fix stop the build; install from the lock file only. |
| Depends on | Reuse PipelineGates.dependency_audit (EPIC-SEC-01); this card writes the story's tests first |
| Test first | `TC-API05-009-C09` in `backend/tests/api/test_contract_versions.py`; `TC-API05-009-J01` in `backend/tests/api/test_contract_versions.py`; `TC-API05-009-J02` in `backend/tests/api/test_contract_versions.py`; `TC-API05-009-P01` in `backend/tests/api/test_contract_versions.py`; `TC-API05-009-P02` in `backend/tests/api/test_contract_versions.py`; `TC-API05-009-S01` in `backend/tests/security/test_contract_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.9 slice I, steps table |
| OWASP | A06 · AC-SEC-API-05-17 · Reference-page libraries come from the lock file and the dependency audit stops the build on critical and high findings |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-05-17 passes, and `@owasp A06 AC-SEC-API-05-17` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-009-BE-01 | AC-API-05-15 | TC-API05-009-J02, TC-API05-009-P02 | `backend/scripts/export_openapi.py` | 6.9 slice I |
| ST-API05-009-BE-02 | - | supporting | `docs/openapi/openapi.json` | 6.9 slice I |
| ST-API05-009-BE-03 | AC-API-05-11, AC-SEC-API-05-17 | TC-API05-009-C09, TC-API05-009-J01, TC-API05-009-J02, TC-API05-009-P01, TC-API05-009-P02, TC-API05-009-S01 | `scripts/check.sh` | 6.9 slice I |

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
| 1 | Endpoint list of FR-031.1 differs from Annex D.3 (challenge, series, parameters, evaluations; `{external_user_id}`) (LLD point 1) | {blue}Annex D.3 is the list; update FR-031.1 in the next FRD version.{/blue} | Open: suggested answer applies |
| 2 | Notice period for an old version (LLD point 9) | {blue}6 months, stated in the guide; ABC to confirm.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
