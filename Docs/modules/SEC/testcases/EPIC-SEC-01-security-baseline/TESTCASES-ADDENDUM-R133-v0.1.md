# Test cases addendum R133 - EPIC-SEC-01 Security baseline (v0.1, 23 December 2026)

Change request CR-FDAPI-0003. The generated file of this epic (`TESTCASES-EPIC-SEC-01-v0.4`) is not edited by hand; this addendum lists the cases of release R133. Every case below is an automated test whose `@tc` tag is in the code. Results: see `Docs/releases/R133/RELEASE.md`.

Letters: J unit or journey, P API test, E end-to-end test, S security test, C contract test, F front-end service or type test, H hook test.

## US-SEC01-030 - Customer release note and testing pack for a release that changes values

FRD FR-045.4 | release R133

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-SEC01-030-01 (AC-SEC-PLT-54) | Given release R133, when the customer release note is read, then it names every value set for the customer's tenant with the old value, the new value and the allowed range. | none (document review) | Review at the release gate |
| AC-SEC01-030-02 (AC-SEC-PLT-55) | Given the same note, when it is read, then it says when the values are applied (after the customer's stranger and fake-photo test) and what is not changed (other tenants, the device API request and reply). | none (document review) | Review at the release gate |
| AC-SEC01-030-03 (AC-SEC-PLT-56) | Given the customer testing pack, when it is read, then it covers the new limits and the stranger and fake-photo test. | none (document review) | Review at the release gate |

Count: 0 test cases in this addendum.
