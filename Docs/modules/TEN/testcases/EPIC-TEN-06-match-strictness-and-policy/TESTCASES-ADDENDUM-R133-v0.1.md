# Test cases addendum R133 - EPIC-TEN-06 Match strictness and policy (v0.1, 23 December 2026)

Change request CR-FDAPI-0003. The generated file of this epic (`TESTCASES-EPIC-TEN-06-v0.4`) is not edited by hand; this addendum lists the cases of release R133. Every case below is an automated test whose `@tc` tag is in the code. Results: see `Docs/releases/R133/RELEASE.md`.

Letters: J unit or journey, P API test, E end-to-end test, S security test, C contract test, F front-end service or type test, H hook test.

## US-TEN06-020 - Tenant asks for, and sees, five photo-quality limits

FRD FR-021.7, FR-009.3 | release R133

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-020-AC01 (AC-TEN-13-13) | Given a tenant Administrator, when the policy is read, then the reply holds nine values with nine standard values and nine ranges, and a limit that nobody set shows the platform standard; the page shows the five photo-quality limits with their ranges after the four older values. | TC-TEN06-020-P01, TC-TEN06-020-P02, TC-TEN06-020-P03, TC-TEN06-020-P04, TC-TEN06-020-P07, TC-TEN06-020-F01, TC-TEN06-020-J21 | Automated |
| TEN06-020-AC02 (AC-TEN-13-14) | Given an Administrator who changes any of the five limits and writes a reason, when they ask for approval, then each changed value goes into the approval flow under its own key in whole numbers, shows as waiting under its field, and every step is recorded with the old and the new value; a limit left out keeps its value and null goes back to the standard. | TC-TEN06-020-P05, TC-TEN06-020-P06, TC-TEN06-020-F02, TC-TEN06-020-H01 | Automated |
| TEN06-020-AC03 (AC-TEN-13-15) | Given a limit outside its range or of the wrong kind, when the request is made, then the whole request is stopped, nothing changes, the refusal is recorded and the page says it in words. | TC-TEN06-020-S01, TC-TEN06-020-H01, TC-TEN06-020-J30 | Automated |
| TEN06-020-AC04 (AC-TEN-13-16) | Given migration 0039, when it runs up, down and up again, then five nullable columns appear on `tenant_policy` and go; an existing row stays valid and means the platform standard. | TC-TEN06-020-C01, TC-TEN06-020-C02, TC-TEN06-020-C03 | Automated |

### Test cases

| Test case | What it checks | Test file |
|---|---|---|
| TC-TEN06-020-P01 | pytest API: a tenant that saved nothing sees the standard for all nine values | `backend/libs/policy/services/test_policy_gate_limits.py` |
| TC-TEN06-020-P02 | pytest API: ranges cover nine values and the pass mark may go to the floor | `backend/libs/policy/services/test_policy_gate_limits.py` |
| TC-TEN06-020-P03 | pytest API: a saved limit is shown and an unset one shows the standard | `backend/libs/policy/services/test_policy_gate_limits.py` |
| TC-TEN06-020-P04 | pytest API: the checks read none for a limit nobody set | `backend/libs/policy/services/test_policy_gate_limits.py` |
| TC-TEN06-020-P05 | pytest API: the five limits are saved and each change is audited with old and new value | `backend/libs/policy/services/test_policy_gate_limits.py` |
| TC-TEN06-020-P06 | pytest API: a limit left out keeps its value, null goes back to the standard | `backend/libs/policy/services/test_policy_gate_limits.py` |
| TC-TEN06-020-P07 | pytest API: the default ranges keep the old upper bounds | `backend/libs/policy/services/test_policy_gate_limits.py` |
| TC-TEN06-020-S01 | security: a limit outside its range or of the wrong kind stops the whole save and is recorded | `backend/libs/policy/services/test_policy_gate_limits.py` |
| TC-TEN06-020-C01 | contract: migration chain links 0038 to 0039 | `backend/tests/migrations/test_tenant_gate_limits_migration.py` |
| TC-TEN06-020-C02 | contract: up, down, up adds and removes the five columns | `backend/tests/migrations/test_tenant_gate_limits_migration.py` |
| TC-TEN06-020-C03 | contract: columns are nullable and an old row stays valid | `backend/tests/migrations/test_tenant_gate_limits_migration.py` |
| TC-TEN06-020-F01 | front-end unit: readPolicy reads nine values, defaults and ranges | `frontend/src/features/policy/types/policy.types.test.ts` |
| TC-TEN06-020-F02 | front-end unit: service maps each limit to its catalogue key in whole numbers and shows waiting changes | `frontend/src/features/policy/services/policy.service.test.ts` |
| TC-TEN06-020-H01 | front-end hook: gate limits must be whole numbers inside the range | `frontend/src/features/policy/hooks/usePolicy.test.tsx` |
| TC-TEN06-020-J21 | front-end component: page shows the five limits with their ranges after the four older values | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.test.tsx` |
| TC-TEN06-020-J30 | Playwright: a limit outside its range is said in words and cannot be asked for | `frontend/tests/e2e/policy.spec.ts` |

## US-TEN06-021 - One-click preset for photos from phones

FRD FR-021.9 | release R133

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| TEN06-021-AC01 (AC-TEN-13-17) | Given an Administrator on the page, when they press "Fill in the values for photos from phones", then all nine fields take the phone values and nothing is sent to the server. | TC-TEN06-021-H01, TC-TEN06-021-J21, TC-TEN06-021-J30 | Automated |
| TEN06-021-AC02 (AC-TEN-13-18) | Given the form filled by the preset, when the Administrator presses Cancel, then every field goes back to the values in force; when they write one reason and ask for approval, then the five photo-quality limits are asked for with that one reason. | TC-TEN06-021-H01, TC-TEN06-021-J30 | Automated |

### Test cases

| Test case | What it checks | Test file |
|---|---|---|
| TC-TEN06-021-H01 | front-end hook: the preset fills the whole form, changes nothing on the server, every value is good; cancel goes back | `frontend/src/features/policy/hooks/usePolicy.test.tsx` |
| TC-TEN06-021-J21 | front-end component: the preset button asks the page to fill the form | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.test.tsx` |
| TC-TEN06-021-J30 | Playwright: the preset fills the whole form, sends nothing, then the five limits are asked for with one reason | `frontend/tests/e2e/policy.spec.ts` |

Count: 19 test cases in this addendum.
