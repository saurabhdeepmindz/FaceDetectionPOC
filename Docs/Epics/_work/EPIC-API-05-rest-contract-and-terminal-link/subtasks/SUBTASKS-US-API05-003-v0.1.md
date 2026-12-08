# Sub-tasks US-API05-003 Photo inputs: frames, single image, infrared image and the tier that ran (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As an Integrator developer I want one request shape for the burst, single-photo and infrared options, so that a terminal that sends one photo and one that sends three use the same call.

| Item | Value |
|---|---|
| Story | US-API05-003 Photo inputs: frames, single image, infrared image and the tier that ran |
| Epic | EPIC-API-05 REST contract and terminal link |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-05 v0.1 (slices C), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API05-03 |
| Sub-tasks | 2 (ST-API05-003-BE-01 to ST-API05-003-BE-02) |
| Criteria | 6 (5 functional, 1 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API05-003-BE-02**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API05-003-01 | AC-API-05-03 | Given a request with `frames` (2 to 5 images), when it is sent to verify, identify, liveness or enrol, then the burst check runs and the reply states the tier that ran (Tier 2). | `TC-API05-003-J01`, `TC-API05-003-P01` | ST-API05-003-BE-02 |
| SC-API05-003-02 | AC-API-05-04 | Given a request with `image` only, when it is sent, then the single-photo check runs and the reply states Tier 1 (weaker). | `TC-API05-003-J02`, `TC-API05-003-P02` | ST-API05-003-BE-02 |
| SC-API05-003-03 | AC-API-05-05 | Given a request with `ir_image` as well, when it is sent, then the infrared check is added and the reply states Tier 3; the same call and the same reply shape serve all three. | `TC-API05-003-J03`, `TC-API05-003-P03` | ST-API05-003-BE-02 |
| SC-API05-003-04 | AC-API-05-09 | Given a request that holds an image inline (base64 in JSON; binary if the OpenAPI file allows it), when it is sent, then it is accepted; a request that holds a link instead of an image is refused with `INVALID_IMAGE` and nothing is fetched. | `TC-API05-003-J04`, `TC-API05-003-P04` | ST-API05-003-BE-02 |
| SC-API05-003-05 | AC-API-05-21 | Given a terminal that sends 2 to 5 frames, when the check runs, then all counts in that range are accepted; 3 is recommended; another count is refused with the standard error. | `TC-API05-003-J05`, `TC-API05-003-P05` | ST-API05-003-BE-02 |
| SC-API05-003-06 | AC-SEC-API-05-08 (security) | Given an image given as a link, including an internal address, when the call is made, then it is refused and the server opens no connection to the address. | `TC-API05-003-S01` | ST-API05-003-BE-02 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API05-03 | `TC-API05-003-C03` | `backend/tests/api/test_contract_codes.py` | ST-API05-003-BE-02 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-05 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse image check (EPIC-SEC-01) | ST-API05-003-BE-02 | build it in its own epic first, or use the stand-in below |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Key guard, tenant filter, rate limit, body cap, request id, exception handler, validator, image check, repeat protection, log filter, audit, outside-call client, pipeline gates | EPIC-SEC-01 | fakes in `tests/api/support` |
| Check pipeline, verify and identify routers, usage counter | EPIC-API-01, -02, -03, -04 | fake routers that return the envelope in the contract tests |
| TBD-Future: Q-002, Q-008, Q-009 answered by ABC; terminal make, model, photos per check (Appendix B 10) | ABC (INT-01) | `TerminalSimulator` for burst and single-photo terminals |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API05-003-BE-02 | `TC-API05-003-C03`, `TC-API05-003-J01`, `TC-API05-003-J02`, `TC-API05-003-J03`, `TC-API05-003-J04`, `TC-API05-003-J05`, `TC-API05-003-P01`, `TC-API05-003-P02`, `TC-API05-003-P03`, `TC-API05-003-P04`, `TC-API05-003-P05`, `TC-API05-003-S01` (the full list of the story) | schema `photo_inputs_schema.py` (PhotoInputsSchema) |
| 2 | ST-API05-003-BE-01 | supporting test (no case id) | enum `liveness_tier_enum.py` (LivenessTier) |

## 5. The sub-tasks

### ST-API05-003-BE-01 LivenessTier (enum, new)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/common/enums/liveness_tier_enum.py` (New) |
| Classes and methods | `LivenessTier` |
| What to do | 1. Write the enum `LivenessTier` with three members: tier 1 (single image, weaker), tier 2 (burst of frames), tier 3 (infrared image added).<br>2. Values are stable text; the owner epics add the tier to the reply (AC-API-05-03 to -05). |
| Depends on | ST-API05-003-BE-02 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/libs/common/enums/test_liveness_tier_enum.py` (no case id of its own; carries US-API05-003). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 slice C |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API05-003-BE-02 PhotoInputsSchema (schema, new)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/apps/recognition_api/schemas/faces/photo_inputs_schema.py` (New) |
| Classes and methods | `PhotoInputsSchema`: `check_counts`, `reject_links`, `select_tier` |
| What to do | **`PhotoInputsSchema.check_counts`**<br>1. Count `frames`: 2 to 5 images; 1 or 6 or more is refused with 400 naming the field. Control (A03, AC-SEC-API-05-07, AC-API-05-21).<br>2. Each image must be base64 text; the type (JPEG, PNG, WebP) is read from the content by the platform image check, not from a name.<br>**`PhotoInputsSchema.reject_links`**<br>1. Control (A10, AC-SEC-API-05-08): a value that starts with a scheme (`http`, `https`, `ftp`, `file`, `data:` with a host) or is not base64 is refused with `INVALID_IMAGE`. The class imports no HTTP client; a static test proves it. No connection is ever opened for an image.<br>**`PhotoInputsSchema.select_tier`**<br>1. `frames` present: tier 2 (burst). `image` only: tier 1 (single, weaker). `ir_image` present as well: tier 3 is added. All three present: the strongest tier the input allows runs (edge case 9d).<br>2. Return the tier as `LivenessTier`; the owner epic adds it to the reply (AC-API-05-03 to -05). |
| Depends on | Reuse image check (EPIC-SEC-01); ST-API05-003-BE-01 `LivenessTier`; this card writes the story's tests first |
| Test first | `TC-API05-003-C03` in `backend/tests/api/test_contract_codes.py`; `TC-API05-003-J01` in `backend/apps/recognition_api/schemas/faces/test_photo_inputs_schema.py`; `TC-API05-003-J02` in `backend/apps/recognition_api/schemas/faces/test_photo_inputs_schema.py`; `TC-API05-003-J03` in `backend/apps/recognition_api/schemas/faces/test_photo_inputs_schema.py`; `TC-API05-003-J04` in `backend/apps/recognition_api/schemas/faces/test_photo_inputs_schema.py`; `TC-API05-003-J05` in `backend/apps/recognition_api/schemas/faces/test_photo_inputs_schema.py`; `TC-API05-003-P01` in `backend/tests/api/test_contract_codes.py`; `TC-API05-003-P02` in `backend/tests/api/test_contract_codes.py`; `TC-API05-003-P03` in `backend/tests/api/test_contract_codes.py`; `TC-API05-003-P04` in `backend/tests/api/test_contract_codes.py`; `TC-API05-003-P05` in `backend/tests/api/test_contract_codes.py`; `TC-API05-003-S01` in `backend/tests/security/test_contract_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 slice C, steps table |
| OWASP | A03 · AC-SEC-API-05-07 · Wrong type, length, format or range, or an image of the wrong type by content, gives 400 naming the field; A10 · AC-SEC-API-05-08 · An image given as a link, including an internal address, is refused and no connection is opened |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01 of AC-SEC-API-05-07, AC-SEC-API-05-08 passes, and `@owasp A03 AC-SEC-API-05-07` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API05-003-BE-01 | - | supporting | `backend/libs/common/enums/liveness_tier_enum.py` | 6.3 slice C |
| ST-API05-003-BE-02 | AC-API-05-03, AC-API-05-04, AC-API-05-05, AC-API-05-09, AC-API-05-21, AC-SEC-API-05-08 | TC-API05-003-C03, TC-API05-003-J01, TC-API05-003-J02, TC-API05-003-J03, TC-API05-003-J04, TC-API05-003-J05, TC-API05-003-P01, TC-API05-003-P02, TC-API05-003-P03, TC-API05-003-P04, TC-API05-003-P05, TC-API05-003-S01 | `backend/apps/recognition_api/schemas/faces/photo_inputs_schema.py` | 6.3 slice C |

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
| 1 | Terminal unknowns (make, photos per check, fields, wording) (LLD point 10) | {blue}Ask ABC; keep tiers 1 and 2; fields as in `CheckResultSchema`.{/blue} | Open: suggested answer applies |
| 2 | Reason-code exceptions and the enum in `libs/common` (LLD point 21) | {blue}This epic owns the enum and policy; each business epic owns the exception files of its own codes (rule B7).{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
