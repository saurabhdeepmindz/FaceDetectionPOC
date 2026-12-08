# Sub-tasks US-API04-004 Protect gate-limit changes: platform range, roles and audit

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1 - 5 December 2026 - Deepmindz

Colours: black is stated or agreed. {blue}Blue is Suggested - to confirm.{/blue} Back end only: this story has no screen.

## 1. Purpose and status

As a Platform Super Admin I want gate limits that a Tenant Admin saves to stay inside a platform range and be audited, so that nobody can switch the gate off or change it from a terminal key.

This document breaks the story into sub-tasks. Each card names the file, class and method, what to do, what it needs, the test written first and when it is done. The ids come from the LLD and are never changed here. Sizes are relative; hours are shared out at sprint planning.

| Item | Value |
|---|---|
| Story | US-API04-004 Protect gate-limit changes: platform range, roles and audit |
| Epic | EPIC-API-04 Presence gate - user stories |
| Story type | BE (back end) |
| Built from | LLD-EPIC-API-04-presence-gate-v0.1.md (sections 6, 7a, 8, 10); stories.json v0.1; epic.json v0.1; decision register `docs/foundation/DECISIONS-LLD-v0.1.md` (DR-01..DR-22; the register wins where it differs) |
| Contracts | owns: C-API04-04; uses: none |
| Sub-tasks | 4 (`ST-API04-004-BE-01` to `ST-API04-004-IN-01`) |
| Test cases | 7 (C, J, P, S) |
| Test-pack card | `ST-API04-004-BE-02` closes the story's tests |
| Version | v0.1, 5 Dec 2026, draft (pass 1: pseudo-code does not exist yet; it comes in pass 2 of the LLD) |

## 2. Acceptance criteria and tests

Test case id form: `TC-API04-004-<letter><nn>`. Letters: J unit test (pytest, beside the code), P API test (pytest with httpx), E journey (pytest with httpx, DR-19: no Playwright in an API-only epic), C contract test, S security test. Security criteria are counted apart: S01, S02, ... The J, P and E numbers count only the other criteria.

| Criterion | Epic criterion | Meaning | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API04-004-01 | AC-API-04-10 | {blue}it is refused with the standard error naming the field and the old value stays.{/blue} | `TC-API04-004-J01` unit (pytest); `TC-API04-004-P01` API (pytest + httpx) | `ST-API04-004-BE-01`, `ST-API04-004-BE-02`, `ST-API04-004-IN-01` |
| SC-API04-004-02 | AC-SEC-API-04-03 | the call is refused (403 `FORBIDDEN`) and logged; the limits are unchanged, whatever the screen shows. | `TC-API04-004-S01` security (pytest) | `ST-API04-004-BE-03`, `ST-API04-004-IN-01` |
| SC-API04-004-03 | AC-SEC-API-04-04 | {blue}the call is refused and logged; Platform Super Admin (10001) may set limits only where EPIC-TEN-06 allows it.{/blue} | `TC-API04-004-S02` security (pytest) | `ST-API04-004-BE-03`, `ST-API04-004-IN-01` |
| SC-API04-004-04 | AC-SEC-API-04-10 | an entry shows who changed which limit from which value to which, and when. | `TC-API04-004-S03` security (pytest) | `ST-API04-004-BE-02` |
| SC-API04-004-05 | AC-SEC-API-04-11 | {blue}it is refused; the platform keeps a minimum range for every limit.{/blue} | `TC-API04-004-S04` security (pytest) | `ST-API04-004-BE-01`, `ST-API04-004-BE-02` |
| Contract of the story | C-API04-04 | Reply and errors match the OpenAPI file | `TC-API04-004-C04` contract (pytest) | `ST-API04-004-BE-02` |

Each security criterion is tested by one S case and is made true by the cards that carry an OWASP row.

## 3. What must exist first

The LLD reserves no foundation id with story number 000 for this epic. The thin foundation of slice 6.0 is reserved under story numbers (see the LLD file tables); the cards of this story need the items below. Platform classes are reused, never rebuilt.

| Needed | From | Why this story needs it |
|---|---|---|
| `ST-API04-003-BE-04` PresenceGateSettings | this epic, slice 6.3 (story US-API04-003) | Built first so the cards below can call it and the tests can run |
| Reuse AuditService (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse PlatformLimitsPolicy (EPIC-TEN-06) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |
| Reuse RolePermissionPolicy (EPIC-SEC-01) | platform or another epic, as named | Reused, not rebuilt; a test double or stand-in is used until it exists (LLD section 8) |

## 4. Work order (test first)

Step 1 writes every test case of the story as a failing placeholder from the criteria (the test-pack card). Every later card starts by making its own tests real, then writes the code. The test-pack card is closed last, when all cases pass.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | `ST-API04-004-BE-02` | all test cases of the story: TC-API04-004-C04, TC-API04-004-J01, TC-API04-004-P01, TC-API04-004-S01, TC-API04-004-S02, TC-API04-004-S03, TC-API04-004-S04 | no production code yet: placeholders only |
| 2 | `ST-API04-004-BE-01` | `TC-API04-004-J01`, `TC-API04-004-P01`, `TC-API04-004-S04` | `PresenceRangesPolicy`: `ranges`, `validate`, `diff` |
| 3 | `ST-API04-004-BE-02` | `TC-API04-004-J01`, `TC-API04-004-P01`, `TC-API04-004-S03`, `TC-API04-004-S04`, `TC-API04-004-C04` | `GateRangesAdapterService`: `validate_for_save`, `audit_detail` |
| 4 | `ST-API04-004-BE-03` | `TC-API04-004-S01`, `TC-API04-004-S02` | `RolePermissionPolicy`: `allows` |
| 5 | `ST-API04-004-IN-01` | `TC-API04-004-J01`, `TC-API04-004-P01`, `TC-API04-004-S01`, `TC-API04-004-S02` | `GateLimitsRouteFake`: `put_limits` |

## 5. The sub-tasks

### ST-API04-004-BE-01 PresenceRangesPolicy: ranges, validate, diff

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/presence_gate/policies/presence_ranges_policy.py` (New) |
| Classes and methods | `PresenceRangesPolicy`: `ranges`, `validate`, `diff` |
| What to do | Write `PresenceRangesPolicy.ranges`, `validate` and `diff`. Ranges (Suggested, open point 7): face height 10 to 35 %, minimum pixels 40 to 200, centre zone 20 to 50 %, yaw and pitch 10 to 35 degrees, roll 10 to 30, dominance 1.2 to 3.0; held in `PresenceGateSettings`.<br>Steps (from the LLD, plain words):<br>**PresenceRangesPolicy.validate**<br>1. For each given field check type and the platform range of `ranges()`.<br>2. Control (A04, AC-SEC-API-04-11): a value outside the range, for example face height 0 %, becomes a violation that names the field and the range; nothing is saved.<br>3. Return the list of violations (empty when good).<br>**PresenceRangesPolicy.diff**<br>1. Compare the old and new values field by field.<br>2. Return one entry per changed field: field, old value, new value. |
| Depends on | `ST-API04-003-BE-04` |
| Test first | `TC-API04-004-J01`, `TC-API04-004-P01`, `TC-API04-004-S04` (SC-API04-004-01, SC-API04-004-05). Written in the files named by the test-pack card `ST-API04-004-BE-02` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4, table "Steps of the non-trivial methods" |
| OWASP | A04 · AC-SEC-API-04-11 · A gate limit outside the platform range is refused with the field named; the old value stays |
| Done when | the cases TC-API04-004-J01, TC-API04-004-P01, TC-API04-004-S04 pass; the security test S04 of AC-SEC-API-04-11 passes, and `@owasp A04 AC-SEC-API-04-11` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

### ST-API04-004-BE-02 GateRangesAdapterService

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/libs/pipeline/services/gate_ranges_adapter_service.py` (New - file in the pipeline lib) |
| Classes and methods | `GateRangesAdapterService`: `validate_for_save`, `audit_detail` |
| What to do | Write `GateRangesAdapterService.validate_for_save` and `audit_detail`. `policy_service.save` of EPIC-TEN-06 calls it through a port that EPIC-TEN-06 declares.<br>Steps (from the LLD, plain words):<br>**GateRangesAdapterService.validate_for_save**<br>1. Call `PresenceRangesPolicy.validate`.<br>2. Map each violation to the range error of EPIC-TEN-06 (`PlatformLimitsPolicy`), field named.<br>3. Raise nothing else; the old value stays because nothing is saved.<br>**GateRangesAdapterService.audit_detail**<br>1. Control (A09, AC-SEC-API-04-10): build the audit detail from `PresenceRangesPolicy.diff` (who, which limit, from which value to which).<br>2. `policy_service.save` passes it to `AuditService.record` in the same transaction. |
| Depends on | `ST-API04-004-BE-01`; Reuse AuditService (EPIC-SEC-01); Reuse PlatformLimitsPolicy (EPIC-TEN-06) |
| Test first | Write first, from the criteria, as failing placeholders: `TC-API04-004-C04`, `TC-API04-004-J01`, `TC-API04-004-P01`, `TC-API04-004-S01`, `TC-API04-004-S02`, `TC-API04-004-S03`, `TC-API04-004-S04`. Files: J cases in `backend/libs/presence_gate/policies/test_presence_ranges_policy.py` (ST-API04-007-IN-06); P cases in {blue}`backend/tests/api/test_gate_limits.py` (Suggested file, uses the route fake of ST-API04-004-IN-01; the LLD reserves no P file for this story){/blue}; S cases in `backend/tests/security/test_gate_security.py` (ST-API04-007-IN-08), saved under `test-results/security/`; C case: the reply and errors compared with the OpenAPI file, written in the P file of the story. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4, table "Steps of the non-trivial methods" |
| OWASP | A09 · AC-SEC-API-04-10 · A saved limit leaves an audit entry: who, which limit, from which value to which, when |
| Done when | every test case of the story is real and passes, and the results are saved under `test-results/` (security cases under `test-results/security/`); the security test S03 of AC-SEC-API-04-10 passes, and `@owasp A09 AC-SEC-API-04-10` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Rollback test: the saved limit and its audit entry are in one transaction (done by `policy_service.save`); make the audit write fail and show the limit is not saved (TC-API04-004-S03). Others: not applicable. |

### ST-API04-004-BE-03 Permission row gate_limits.write

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/libs/access/policies/role_permission_policy.py` (Extend - file built by EPIC-SEC-01; one permission row `gate_limits.write`) |
| Classes and methods | `RolePermissionPolicy`: `allows` |
| What to do | Extend `RolePermissionPolicy` (built by EPIC-SEC-01) with one permission row `gate_limits.write` and its `allows` check. A device-scope key, Viewer (20002) and Platform Support (10002) are refused with 403 FORBIDDEN and a security-log entry.<br>Steps (from the LLD, plain words):<br>**RolePermissionPolicy.allows**<br>1. Control (A01, AC-SEC-API-04-03 and -04): the permission `gate_limits.write` is granted to Tenant Admin (20001) only; a device-scope key, Viewer (20002) and Platform Support (10002) are refused with 403 `FORBIDDEN` and a security-log entry. Platform Super Admin (10001) only where EPIC-TEN-06 allows it.<br>**Register DR-20:** Platform Super Administrator and Platform Support are refused on tenant routes; only Tenant Admin (20001) may save a gate limit. |
| Depends on | Reuse RolePermissionPolicy (EPIC-SEC-01); Reuse AuditService (EPIC-SEC-01) |
| Test first | `TC-API04-004-S01`, `TC-API04-004-S02` (SC-API04-004-02, SC-API04-004-03). Written in the files named by the test-pack card `ST-API04-004-BE-02` (see section 2) |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4, table "Steps of the non-trivial methods" |
| OWASP | A01 · AC-SEC-API-04-03 · A device-scope key cannot change gate limits (403 and a log entry)<br>A01 · AC-SEC-API-04-04 · Only Tenant Admin (20001) may save a gate limit; Viewer and Platform Support are refused |
| Done when | the cases TC-API04-004-S01, TC-API04-004-S02 pass; the security test S01 of AC-SEC-API-04-03, S02 of AC-SEC-API-04-04 passes, and `@owasp A01 AC-SEC-API-04-03`; `@owasp A01 AC-SEC-API-04-04` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Branch table: device key (403), Viewer (403), Platform Support (403), Platform Super Administrator (403, DR-20), Tenant Admin (allowed). Each has a test (TC-API04-004-S01, TC-API04-004-S02). Others: not applicable. |

### ST-API04-004-IN-01 Route fake for gate-limit saves (tests only)

| Row | Detail |
|---|---|
| Relative size | Small |
| Files | `backend/tests/api/support/gate_limits_route_fake.py` (New - stand-in route for tests only) |
| Classes and methods | `GateLimitsRouteFake`: `put_limits` |
| What to do | Write `GateLimitsRouteFake.put_limits` in the test support folder: a stand-in route for tests only, never shipped. It calls the same adapter, role check and audit as the real route of EPIC-TEN-06, so the S tests can run now. |
| Depends on | `ST-API04-004-BE-01`; `ST-API04-004-BE-02`; `ST-API04-004-BE-03` |
| Test first | `TC-API04-004-J01`, `TC-API04-004-P01`, `TC-API04-004-S01`, `TC-API04-004-S02` (SC-API04-004-01, SC-API04-004-02, SC-API04-004-03). This card is a test file: write the test methods named in Classes and methods first, from the criteria. Test-pack card: `ST-API04-004-BE-02`. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.4 file table (no steps table for this method) |
| Done when | the cases TC-API04-004-J01, TC-API04-004-P01, TC-API04-004-S01, TC-API04-004-S02 pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; file under 250 lines and each method under 30 lines (LLD design limit). |
| Prevention checks | Not applicable (no shared guard branches, multi-row write, date rule, path identifier, form or late call in this card). |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| `ST-API04-004-BE-01` | SC-API04-004-01, SC-API04-004-05 | TC-API04-004-J01, TC-API04-004-P01, TC-API04-004-S04 | backend/libs/presence_gate/policies/presence_ranges_policy.py | LLD 6.4 |
| `ST-API04-004-BE-02` | SC-API04-004-01, SC-API04-004-04, SC-API04-004-05, contract of the story | TC-API04-004-J01, TC-API04-004-P01, TC-API04-004-S03, TC-API04-004-S04, TC-API04-004-C04 | backend/libs/pipeline/services/gate_ranges_adapter_service.py | LLD 6.4 |
| `ST-API04-004-BE-03` | SC-API04-004-02, SC-API04-004-03 | TC-API04-004-S01, TC-API04-004-S02 | backend/libs/access/policies/role_permission_policy.py | LLD 6.4 |
| `ST-API04-004-IN-01` | SC-API04-004-01, SC-API04-004-02, SC-API04-004-03 | TC-API04-004-J01, TC-API04-004-P01, TC-API04-004-S01, TC-API04-004-S02 | backend/tests/api/support/gate_limits_route_fake.py | LLD 6.4 |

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
| 1 | {blue}Register DR-20{/blue} on `ST-API04-004-BE-03`: the register says: Platform Super Administrator and Platform Support are refused on tenant routes; only Tenant Admin (20001) may save a gate limit. LLD says: Platform Super Admin (10001) only where EPIC-TEN-06 allows it (blue). | {blue}Follow the register; the LLD is corrected in v0.2.{/blue} | - |
| 2 | Platform ranges of the limits and who changes them (open point 7). | {blue}As in the card; held in `PresenceGateSettings`; ABC to confirm after calibration.{/blue} | - |
| 3 | Role for gate limits (open point 6; DR-20). | {blue}Tenant Admin only; one permission row `gate_limits.write`.{/blue} | - |

## 9. Version history

| Version | Date | Author | Change |
|---|---|---|---|
| v0.1 | 5 Dec 2026 | Deepmindz | First sub-task document from LLD v0.1 (pass 1, no pseudo-code yet) and the decision register v0.1. |
