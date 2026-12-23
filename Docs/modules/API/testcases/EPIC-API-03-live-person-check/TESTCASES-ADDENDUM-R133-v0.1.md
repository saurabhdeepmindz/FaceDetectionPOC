# Test cases addendum R133 - EPIC-API-03 Live-person check (v0.1, 23 December 2026)

Change request CR-FDAPI-0003. The generated file of this epic (`TESTCASES-EPIC-API-03-v0.4`) is not edited by hand; this addendum lists the cases of release R133. Every case below is an automated test whose `@tc` tag is in the code. Results: see `Docs/releases/R133/RELEASE.md`.

Letters: J unit or journey, P API test, E end-to-end test, S security test, C contract test, F front-end service or type test, H hook test.

## US-API03-030 - Live-person pass mark floor is a platform setting (0.45)

FRD FR-017.12 | release R133

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-API03-030-01 (AC-API-03-21) | Given no setting, when the platform starts, then the floor is 45 hundredths (0.45). | TC-API03-030-P01 | Automated |
| AC-US-API03-030-02 (AC-API-03-22) | Given `FDAPI_POLICY_LIVENESS_FLOOR_PCT` set by the platform, when it starts, then the floor takes that value. | TC-API03-030-P02 | Automated |
| AC-US-API03-030-03 (AC-API-03-23) | Given a floor outside 30 to 58, when the platform starts, then the setting is refused. | TC-API03-030-S01 | Automated |
| AC-US-API03-030-04 (AC-API-03-24) | Given the catalogue and the policy save, when a pass mark is asked for, then 0.45 is accepted, anything below the floor is refused, the standard stays 0.58 and the highest is 0.95. | TC-API03-030-P03, TC-API03-030-P04 | Automated |

### Test cases

| Test case | What it checks | Test file |
|---|---|---|
| TC-API03-030-P01 | pytest: the floor is 45 hundredths by default | `backend/config/test_policy_settings.py` |
| TC-API03-030-P02 | pytest: the platform sets the floor from the environment | `backend/config/test_policy_settings.py` |
| TC-API03-030-S01 | security: a floor outside 30 to 58 is refused | `backend/config/test_policy_settings.py` |
| TC-API03-030-P03 | pytest: the catalogue allows the live-person pass mark down to the floor (low 45, default 58, high 95) | `backend/libs/parameters/policies/test_tenant_gate_parameters.py` |
| TC-API03-030-P04 | pytest API: the pass mark floor is 0.45 and not below | `backend/libs/policy/services/test_policy_gate_limits.py` |

Count: 5 test cases in this addendum.
