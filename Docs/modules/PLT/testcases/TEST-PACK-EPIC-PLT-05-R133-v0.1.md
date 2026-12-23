# Test cases addendum R133 - EPIC-PLT-05 Tenant parameters with approval (v0.1, 23 December 2026)

Change request CR-FDAPI-0003. The generated file of this epic (`TESTCASES-EPIC-PLT-05-v0.4`) is not edited by hand; this addendum lists the cases of release R133. Every case below is an automated test whose `@tc` tag is in the code. Results: see `Docs/releases/R133/RELEASE.md`.

Letters: J unit or journey, P API test, E end-to-end test, S security test, C contract test, F front-end service or type test, H hook test.

## US-PLT05-030 - Five photo-quality limits in the parameter catalogue

FRD FR-009.5 | release R133

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-PLT05-030.1 (AC-PLT05-030.1) | Given the catalogue, when it is read, then it holds the five keys with the platform standard as default, none of the keys ends in `_pct`, and the catalogue has twelve entries. | TC-PLT05-030-P01, TC-PLT05-030-P02, TC-PLT05-030-P05 | Automated |
| AC-PLT05-030.2 (AC-PLT05-030.2) | Given a value for one of the five keys, when it is checked, then a whole number inside the range (equal to the group-limit range) is accepted either way and a value outside or of the wrong kind is refused. | TC-PLT05-030-P03, TC-PLT05-030-P04 | Automated |
| AC-PLT05-030.3 (AC-PLT05-030.3) | Given the platform parameter pages, when they list names, then the five keys have their names and show as whole numbers. | TC-PLT05-030-C01 | Automated |

### Test cases

| Test case | What it checks | Test file |
|---|---|---|
| TC-PLT05-030-P01 | pytest: the five entries exist with the standard value as default | `backend/libs/parameters/policies/test_tenant_gate_parameters.py` |
| TC-PLT05-030-P02 | pytest: no key ends in _pct so the console never divides it | `backend/libs/parameters/policies/test_tenant_gate_parameters.py` |
| TC-PLT05-030-P03 | pytest: the ranges equal the group-limit ranges | `backend/libs/parameters/policies/test_tenant_gate_parameters.py` |
| TC-PLT05-030-P04 | pytest: a tenant may go either way inside the range and not outside | `backend/libs/parameters/policies/test_tenant_gate_parameters.py` |
| TC-PLT05-030-P05 | pytest: the catalogue has twelve entries | `backend/libs/parameters/policies/test_tenant_gate_parameters.py` |
| TC-PLT05-030-C01 | front-end constants: the five limits are listed with the strictness keys and shown as whole numbers | `frontend/src/features/parameters/constants/parameters.constants.test.ts` |

Count: 6 test cases in this addendum.
