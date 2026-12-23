# LLD change list EPIC-SEC-01 R133 v0.1 (23 December 2026)

Change request CR-FDAPI-0003. Stories US-SEC01-030. The base design is LLD-EPIC-SEC-01-security-baseline-v0.1.md; it is not rewritten. This file is the change list for release R133 (sprints S258 and S259) and the code headers of the new files point to it.

### R133 - US-SEC01-030

#### What changed, file by file

| File | Change |
|---|---|
| `Docs/releases/R133/CUSTOMER-RELEASE-NOTE-R133.md` (and html) | the customer release note: reported results, findings, what changed, the values for the customer's tenant with old value, new value and range, when they are applied and what is not changed. |
| `Docs/customer-testing/README.md`, `TESTING-STEPS-AZURE.md` | the testing pack covers the new limits and the stranger and fake-photo test. |

#### Contract change

None.

#### Data change

None. No code of this story.

#### Sequence of a check with the tenant limits

1. The customer reads the note and runs the stranger and fake-photo test.
2. Only after that test are the phone values applied to the customer's tenant.
3. The values that can raise false accepts (the lower live-person pass mark and the lower match line) stay per tenant.

#### Tests

No automated test (documents). See `Docs/releases/R133/RELEASE.md`.
