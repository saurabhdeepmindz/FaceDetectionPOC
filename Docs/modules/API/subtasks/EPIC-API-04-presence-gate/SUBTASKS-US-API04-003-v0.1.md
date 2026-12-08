# Sub-tasks US-API04-003 Gate limits per group, with standard values when none are set

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As a Tenant Admin I want each group to use its own gate limits and the standard values when I set none, so that a busy entrance and a quiet one can be tuned apart.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API04-003 Gate limits per group, with standard values when none are set |
| Epic | EPIC-API-04 Presence gate - user stories |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-04-presence-gate-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: C-API04-03; uses: none |
| Sub-tasks | 5 (`ST-API04-003-BE-01` to `ST-API04-003-BE-05`) |
| Test cases | 6 (C, J, P, S) |
| Test-pack card | `ST-API04-003-BE-05` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API04-003-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API04-003-01 | AC-API-04-08 | each check uses its own group's limit; the other group is unchanged. | `TC-API04-003-J01` unit (pytest); `TC-API04-003-P01` API (pytest + httpx) | `ST-API04-003-BE-01`, `ST-API04-003-BE-02`, `ST-API04-003-BE-05` |
| SC-API04-003-02 | AC-API-04-09 | the standard limits of the service are used (18%, 32%, 22/22/20 degrees, 1.8 times). | `TC-API04-003-J02` unit (pytest); `TC-API04-003-P02` API (pytest + httpx) | `ST-API04-003-BE-02`, `ST-API04-003-BE-03`, `ST-API04-003-BE-04` |
| SC-API04-003-03 | AC-SEC-API-04-02 | the tenant comes from the key only; the limits applied are those of the key's tenant and the foreign name is ignored or refused. | `TC-API04-003-S01` security (pytest) | `ST-API04-003-BE-05` |
| Contract of the story | C-API04-03 | Reply and errors match the OpenAPI file | `TC-API04-003-C03` contract (pytest) | `ST-API04-003-BE-05` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API04-001-BE-01` GateLimits value class | this epic, slice 6.1 (story US-API04-001) | Built first so the cards below can call it and the tests can run |
| Reuse AppSettings (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse TenantScopeService (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API04-003-BE-05` | all test cases of the story: TC-API04-003-C03, TC-API04-003-J01, TC-API04-003-J02, TC-API04-003-P01, TC-API04-003-P02, TC-API04-003-S01 | no production code yet: placeholders only |
| 2 | `ST-API04-003-BE-01` | `TC-API04-003-J01`, `TC-API04-003-P01` | `GateLimitsPort`: `read` |
| 3 | `ST-API04-003-BE-04` | `TC-API04-003-J02`, `TC-API04-003-P02` | `PresenceGateSettings` |
| 4 | `ST-API04-003-BE-02` | `TC-API04-003-J01`, `TC-API04-003-P01`, `TC-API04-003-J02`, `TC-API04-003-P02` | `PresenceLimitsPolicy`: `standard`, `resolve` |
| 5 | `ST-API04-003-BE-03` | `TC-API04-003-J02`, `TC-API04-003-P02` | `StandardLimitsService`: `read` |
| 6 | `ST-API04-003-BE-05` | `TC-API04-003-J01`, `TC-API04-003-P01`, `TC-API04-003-S01`, `TC-API04-003-C03` | `GateLimitsAdapterService`: `read`, `_to_overrides` |

## 5. The sub-tasks

### ST-API04-003-BE-01 GateLimitsPort

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/presence_gate/ports/gate_limits_port.py` (New) |
| Classes and methods | `GateLimitsPort`: `read` |
| What to do | Write `GateLimitsPort.read(tenant_id, group_id)` as a `typing.Protocol`: it returns the override figures of a group, or none.<br>**Per DR-08:** the group id is the `site_id` as text; the Annex C `groups` table is not built in Phase 1; one group per employee. |
| Depends on | nothing in this story (platform stand-ins only) |
| Test first | `TC-API04-003-J01`, `TC-API04-003-P01` (SC-API04-003-01). A shape test with `StandardLimitsService`. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this method) |
| Done when | the cases TC-API04-003-J01, TC-API04-003-P01 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-003-BE-02 PresenceLimitsPolicy: standard and resolve

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/presence_gate/policies/presence_limits_policy.py` (New) |
| Classes and methods | `PresenceLimitsPolicy`: `standard`, `resolve` |
| What to do | Write `PresenceLimitsPolicy.standard` and `resolve`. An override can never switch a rule off; the range check on save (slice D) guards that.<br>Steps (from the LLD, plain words):<br>**PresenceLimitsPolicy.resolve**<br>1. Start from `standard` (values of `PresenceGateSettings`: 18, 32, 22, 22, 20, 1.8, 80, 0.72).<br>2. Apply the overrides of the group (only known field names).<br>3. For `mode` enroll raise the minimum face height to at least 20 % (the larger of the override and 20).<br>4. Return `GateLimits`. An override can never switch a rule off (range check is on save, slice D). |
| Depends on | `ST-API04-001-BE-01`; `ST-API04-003-BE-04` |
| Test first | `TC-API04-003-J01`, `TC-API04-003-P01`, `TC-API04-003-J02`, `TC-API04-003-P02` (SC-API04-003-01, SC-API04-003-02). Written in the files named by the test-pack card `ST-API04-003-BE-05` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3, table "Steps of the non-trivial methods" |
| Done when | the cases TC-API04-003-J01, TC-API04-003-P01, TC-API04-003-J02, TC-API04-003-P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-003-BE-03 StandardLimitsService stand-in

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/presence_gate/services/standard_limits_service.py` (New - stand-in) |
| Classes and methods | `StandardLimitsService`: `read` |
| What to do | Write `StandardLimitsService.read`: it returns an empty override set, so the standard values apply. It stands in for the adapter of EPIC-TEN-06.<br>**Register DR-17:** stand-ins are bound only when `PIPELINE_STAND_INS=true` and the production profile refuses them. |
| Depends on | `ST-API04-003-BE-01` |
| Test first | `TC-API04-003-J02`, `TC-API04-003-P02` (SC-API04-003-02). Written in the files named by the test-pack card `ST-API04-003-BE-05` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this method) |
| Done when | the cases TC-API04-003-J02, TC-API04-003-P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-003-BE-04 PresenceGateSettings

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/config/presence_gate.py` (New - folder holds .gitkeep only) |
| Classes and methods | `PresenceGateSettings` |
| What to do | Write `PresenceGateSettings` in `config/presence_gate.py`: the standard values 18, 32, 22, 22, 20, 1.8, 80 and 0.72, the platform ranges of open point 7 and the inspect-frame bucket and body cap. Values come from configuration; no request field changes one. |
| Depends on | Reuse AppSettings (EPIC-SEC-01) |
| Test first | `TC-API04-003-J02`, `TC-API04-003-P02` (SC-API04-003-02). A settings test: each value has its default and is read from configuration. Supporting test. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3 file table (no steps table for this method) |
| Done when | the cases TC-API04-003-J02, TC-API04-003-P02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-003-BE-05 GateLimitsAdapterService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/pipeline/services/gate_limits_adapter_service.py` (New - file in the pipeline lib) |
| Classes and methods | `GateLimitsAdapterService`: `read`, `_to_overrides` |
| What to do | Write `GateLimitsAdapterService.read` and `_to_overrides`.<br>Steps (from the LLD, plain words):<br>**GateLimitsAdapterService.read**<br>1. Take the tenant from the key context (`TenantScopeService.scope_for`); never from the request.<br>2. Control (A01, AC-SEC-API-04-02): ignore any tenant or group name in the body or query; a group not of the tenant gives no override.<br>3. Call `GateLimitsPort.read(tenant_id, group_id)`; convert `min_face_ratio` to percent in `_to_overrides`.<br>4. Return the overrides to `PresenceLimitsPolicy.resolve`.<br>**Per DR-08:** the group id is the `site_id` as text.<br>**Register DR-12:** the columns `centre_zone_pct`, `dominance_ratio` and `min_face_px` of `site_policies` are owned by EPIC-TEN-06 (migration 0010 site_policies, DR-11); `min_face_ratio` and the three angles already exist. |
| Depends on | `ST-API04-003-BE-01`; `ST-API04-003-BE-02`; Reuse TenantScopeService (EPIC-SEC-01) |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API04-003-C03`, `TC-API04-003-J01`, `TC-API04-003-J02`, `TC-API04-003-P01`, `TC-API04-003-P02`, `TC-API04-003-S01`. Files: J cases in `backend/libs/presence_gate/policies/test_presence_limits_policy.py` (ST-API04-007-IN-05); P cases in `backend/tests/api/test_gate_in_checks.py` (ST-API04-007-IN-02); S cases in `backend/tests/security/test_gate_security.py` (ST-API04-007-IN-08), saved under `test-results/security/`; C case: the reply and errors compared with the OpenAPI file, written in the P file of the story. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.3, table "Steps of the non-trivial methods" |
| OWASP | A01 · AC-SEC-API-04-02 · The tenant comes from the key only; a foreign tenant or group name is ignored |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S01 of AC-SEC-API-04-02 passes, and `@owasp A01 AC-SEC-API-04-02` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Company-scope check: a group that is not of the tenant gives no override; tenant and group names in the body or query are ignored (TC-API04-003-S01). Unit rule: `min_face_ratio` is a fraction and the gate works in percent, converted once in `_to_overrides`. Others: not applicable. |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API04-003-BE-01` | SC-API04-003-01 | TC-API04-003-J01, TC-API04-003-P01 | backend/libs/presence_gate/ports/gate_limits_port.py | LLD 6.3 |
| `ST-API04-003-BE-02` | SC-API04-003-01, SC-API04-003-02 | TC-API04-003-J01, TC-API04-003-P01, TC-API04-003-J02, TC-API04-003-P02 | backend/libs/presence_gate/policies/presence_limits_policy.py | LLD 6.3 |
| `ST-API04-003-BE-03` | SC-API04-003-02 | TC-API04-003-J02, TC-API04-003-P02 | backend/libs/presence_gate/services/standard_limits_service.py | LLD 6.3 |
| `ST-API04-003-BE-04` | SC-API04-003-02 | TC-API04-003-J02, TC-API04-003-P02 | backend/config/presence_gate.py | LLD 6.3 |
| `ST-API04-003-BE-05` | SC-API04-003-01, SC-API04-003-03, contract of the story | TC-API04-003-J01, TC-API04-003-P01, TC-API04-003-S01, TC-API04-003-C03 | backend/libs/pipeline/services/gate_limits_adapter_service.py | LLD 6.3 |

## 7. Rules for the developer

- Start from the pseudo-code once pass 2 exists: copy it into the class, then write the code. Until then use the numbered steps of the card (taken from the LLD).
- Test first: write the card's test cases from the test-pack card before the code. A test that cannot fail is not a test.
- Update the LLD with the code: if the real method differs from the LLD, change the LLD in the same pull request.
- Status values in the class block: `pseudo` -> `elaborated` -> `built`. Do not mark `built` before the card's Done when is true.
- No secrets in logs, replies or tests: no photo, key secret, token, threshold or model name. Images stay in memory.
- Reuse the platform classes of EPIC-SEC-01 and the classes of the other epics named in the cards. Do not write a second copy (DR-01).
- Stand-ins (fake gate, default policy reader) are bound only when `PIPELINE_STAND_INS=true`; the production profile refuses them (DR-17).
- Write "secure coding baseline" in comments and documents, and say only what the tests show.

## 8. Open points

| # | Open point | Suggested answer | Decision made |
|---|---|---|---|
| 1 | {blue}Register DR-17{/blue} on `ST-API04-003-BE-03`: the register says: stand-ins are bound only when `PIPELINE_STAND_INS=true` and the production profile refuses them. LLD says: `StandardLimitsService` is bound by default in `create_app`. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 2 | {blue}Register DR-12{/blue} on `ST-API04-003-BE-05`: the register says: the columns `centre_zone_pct`, `dominance_ratio` and `min_face_px` of `site_policies` are owned by EPIC-TEN-06 (migration 0010 site_policies, DR-11); `min_face_ratio` and the three angles already exist. LLD says: the three columns are added in the workspace migration of EPIC-TEN-06. | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 3 | Level of the limits: tenant, site or group (open point 3). | {blue}Per site with a group override; the port already takes both.{/blue} | - |
| 4 | Three columns missing in `site_policies` (open point 4; DR-12). | {blue}Owned by EPIC-TEN-06, migration 0010.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
