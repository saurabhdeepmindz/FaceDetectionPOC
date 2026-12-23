# LLD change list EPIC-API-04 R133 v0.1 (23 December 2026)

Change request CR-FDAPI-0003. Stories US-API04-020. The base design is LLD-EPIC-API-04-presence-gate-v0.1.md; it is not rewritten. This file is the change list for release R133 (sprints S258 and S259) and the code headers of the new files point to it.

### R133 - US-API04-020

#### What changed, file by file

| File | Change |
|---|---|
| `libs/pipeline/policies/gate_profile_policy.py` | `GateProfilePolicy.with_saved` takes a third argument, the tenant's limits. Order: platform standard, then the saved face size and single head angle (which can only tighten pitch and roll), then the tenant's own limits, which replace one value each and may loosen it (`TENANT_LIMITS` maps catalogue key to profile field). |
| `apps/recognition_api/runtime/saved_policy_reader.py` | `gate_profile_for` passes the tenant's limits to the profile; the frame-guide limits (`FRAME_NAMES`) replace the one angle where a tenant limit is set; the group's own limits (R125) are applied last and still win. Values are kept 30 seconds. |
| `apps/admin_api/composition/enrolment_composition.py` | the console enrolment reader passes the same limits to the gate, so a photo uploaded in the console is judged like a device photo. |

#### Contract change

None. The request and reply of enrol, verify, identify and inspect-frame are unchanged; only the numbers behind the gate change.

#### Data change

None of its own; reads the five columns added by migration 0039 (see LLD-CHANGES-EPIC-TEN-06-R133).

#### Sequence of a check with the tenant limits

1. A device sends a photo (enrol, verify, identify or inspect-frame) with its key.
2. The tenant comes from the key only.
3. The reader gives the gate profile the tenant's saved face size, head angle and five limits.
4. The profile is built: standard, tenant, group (the group wins).
5. The gate runs. A photo that fails answers with the usual refusal code and figures; inspect-frame returns the same figures for the same photo.

#### Tests

Test case ids: TC-API04-020-P01, TC-API04-020-P02, TC-API04-020-P03, TC-API04-020-P04, TC-API04-020-P05, TC-API04-020-S01. Results: see `Docs/releases/R133/RELEASE.md`.
