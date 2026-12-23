# Sub-tasks US-SEC01-030 Customer release note and testing pack for a release that changes values

FaceDetectAPI (FDAPI) - R133 addendum, v0.1, 23 December 2026, added for release R133. Change request CR-FDAPI-0003.

## 1. Purpose and status

As the customer's project and operations team I want a dedicated release note that names every value set for our tenant, when it is applied and what it does not change, and an updated testing pack, so that we can repeat the tests and decide before the values go live. This document breaks the story into sub-tasks. Each card names the file, what to do, the test written first and when it is done. Sub-task ids that appear in the code headers are kept.

| Item | Value |
|---|---|
| Story | US-SEC01-030 Customer release note and testing pack for a release that changes values |
| Epic | EPIC-SEC-01 Security baseline |
| Story type and size | INT, size Low |
| Actor and trigger | Deepmindz release manager; customer test lead. A release changes values for a customer (R133 after the customer's testing of 22 December 2026). |
| Built from | `stories.json` (US-SEC01-030); `Docs/change-requests/CR-FDAPI-0003-customer-testing-photo-limits-v0.1.md`; `Docs/releases/R133/sprints/S258/PRD.md` and `S259/PRD.md` |
| FRD | FR-045.4 |
| Sub-tasks | 2 (030-DOC-01, 030-DOC-02) |
| Acceptance criteria | 3 |
| Release and sprint | R133, S259 |
| Version | v0.1, 23 December 2026, added for release R133 |

## 2. Acceptance criteria and tests

Test case ids follow the code (`@tc` tags). Results: see `Docs/releases/R133/RELEASE.md`.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-SEC01-030-01 | AC-SEC-PLT-54 | Given release R133, when the customer release note is read, then it names every value set for the customer's tenant with the old value, the new value and the allowed range. | none automated (document review at the release gate) | ST-SEC01-030-DOC-01, ST-SEC01-030-DOC-02 |
| AC-SEC01-030-02 | AC-SEC-PLT-55 | Given the same note, when it is read, then it says when the values are applied (after the customer's stranger and fake-photo test) and what is not changed (other tenants, the device API request and reply). | none automated (document review at the release gate) | ST-SEC01-030-DOC-01, ST-SEC01-030-DOC-02 |
| AC-SEC01-030-03 | AC-SEC-PLT-56 | Given the customer testing pack, when it is read, then it covers the new limits and the stranger and fake-photo test. | none automated (document review at the release gate) | ST-SEC01-030-DOC-01, ST-SEC01-030-DOC-02 |

## 3. Sub-task cards

### ST-SEC01-030-DOC-01 Customer release note R133 (md and html)

| Item | Value |
|---|---|
| Files | `Docs/releases/R133/CUSTOMER-RELEASE-NOTE-R133.md`, `.html` |
| What to do | Customer release note R133 (md and html) |
| Test first | none automated; the document is reviewed at the release gate |
| Done when | the document is reviewed and agreed at the release gate |

### ST-SEC01-030-DOC-02 Customer testing pack updated

| Item | Value |
|---|---|
| Files | `Docs/customer-testing/README.md`, `TESTING-STEPS-AZURE.md` |
| What to do | Customer testing pack updated |
| Test first | none automated; the document is reviewed at the release gate |
| Done when | the document is reviewed and agreed at the release gate |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first |
|---|---|---|
| 1 | ST-SEC01-030-DOC-01 | none |
| 2 | ST-SEC01-030-DOC-02 | none |
