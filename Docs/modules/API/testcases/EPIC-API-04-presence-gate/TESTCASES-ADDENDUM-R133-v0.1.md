# Test cases addendum R133 - EPIC-API-04 Presence gate (v0.1, 23 December 2026)

Change request CR-FDAPI-0003. The generated file of this epic (`TESTCASES-EPIC-API-04-v0.4`) is not edited by hand; this addendum lists the cases of release R133. Every case below is an automated test whose `@tc` tag is in the code. Results: see `Docs/releases/R133/RELEASE.md`.

Letters: J unit or journey, P API test, E end-to-end test, S security test, C contract test, F front-end service or type test, H hook test.

## US-API04-020 - Photo gate and frame guide use the tenant's saved limits

FRD FR-021.8, FR-021.5, FR-021.6 | release R133

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| SC-API04-020-01 (AC-API-04-18) | Given a tenant that saved a limit for one axis, when a check (enrol, verify or identify) or an inspect-frame call runs the gate, then that limit replaces the platform standard for that axis and the other limits keep the standard. | TC-API04-020-P01, TC-API04-020-P04 | Automated |
| SC-API04-020-02 (AC-API-04-19) | Given a saved yaw, pitch or roll limit and the single head angle, when the gate profile is built, then the per-axis limit overrides the single head angle and may loosen it. | TC-API04-020-P02 | Automated |
| SC-API04-020-03 (AC-API-04-20) | Given a limit of the calling group, when the tenant also saved a limit for the same axis, then the group's limit still wins. | TC-API04-020-P05 | Automated |
| SC-API04-020-04 (AC-API-04-21) | Given a tenant with no saved limit, when a check runs, then the gate behaves exactly as in release R132. | TC-API04-020-P03 | Automated |
| SC-API04-020-05 (AC-SEC-API-04-12) | Given two tenants, when one saves limits, then the other tenant's checks never use them. | TC-API04-020-S01 | Automated |

### Test cases

| Test case | What it checks | Test file |
|---|---|---|
| TC-API04-020-P01 | pytest API: a saved limit loosens the gate profile and the rest keeps the standard | `backend/apps/recognition_api/runtime/test_saved_policy_reader.py` |
| TC-API04-020-P02 | pytest API: a per-axis limit overrides the single head angle and may loosen it | `backend/apps/recognition_api/runtime/test_saved_policy_reader.py` |
| TC-API04-020-P03 | pytest API: no saved limit gives the behaviour of before | `backend/apps/recognition_api/runtime/test_saved_policy_reader.py` |
| TC-API04-020-P04 | pytest API: the reader gives the gate the saved limits and the frame guide too | `backend/apps/recognition_api/runtime/test_saved_policy_reader.py` |
| TC-API04-020-P05 | pytest API: a group limit still wins over the tenant limit | `backend/apps/recognition_api/runtime/test_saved_policy_reader.py` |
| TC-API04-020-S01 | security: the limits set by one tenant never reach another | `backend/apps/recognition_api/runtime/test_saved_policy_reader.py` |

Count: 6 test cases in this addendum.
