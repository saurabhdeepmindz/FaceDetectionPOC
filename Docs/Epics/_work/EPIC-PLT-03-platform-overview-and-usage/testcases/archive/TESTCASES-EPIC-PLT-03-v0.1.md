# Test cases - EPIC-PLT-03 User Stories - EPIC-PLT-03 Platform overview and usage (v0.1)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 14 |
| Acceptance criteria | 65 |
| Criteria with at least one proposed case | 65 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 112 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 4 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-PLT03-001 - Platform administrator: every processed check is counted per tenant, day and month

Type BE | workflow W14 | screens PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-001-01 (AC-PLT-07-06) | Given a processed check, when it is stored, then it is counted for its tenant, its day and its month, so that any period can be summed. | TC-PLT03-001-J01 (unit), TC-PLT03-001-P01 (API) | Proposed |
| AC-US-PLT03-001-02 (AC-PLT-07-04) | Given a check of several photos, when it is counted, then it counts as one check and the number of photos received is also recorded. | TC-PLT03-001-J02 (unit), TC-PLT03-001-P02 (API) | Proposed |
| AC-US-PLT03-001-03 (AC-PLT-07-03) | Given a counted check, when it is stored, then it is counted under exactly one of matched, not matched, refused or spoof, so that the four figures add up to the checks. | TC-PLT03-001-J03 (unit), TC-PLT03-001-P03 (API) | Proposed |

## US-PLT03-002 - Platform administrator: usage counts are rolled up and can be rebuilt

Type BE | workflow W14 | screens PLT-02, PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-002-01 (AC-PLT-02-05) | Given the totals on the overview and the usage report for the same month, when they are compared, then they are equal. | TC-PLT03-002-J01 (unit), TC-PLT03-002-P01 (API) | Proposed |
| AC-US-PLT03-002-02 (AC-PLT-02-09) | Given a check that was just counted, when the overview is opened, then the figures include it within the refresh time. The refresh time is not stated. | TC-PLT03-002-J02 (unit), TC-PLT03-002-P02 (API) | Proposed |

## US-PLT03-003 - Platform administrator: usage per tenant for a period, by outcome

Type BE | workflow W14 | screens PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-003-01 (AC-PLT-07-01) | Given the report, when it opens, then it shows this month's figures for all tenants, and offers the period (this month, earlier months, chosen dates) and the tenant (all, or one). | TC-PLT03-003-J01 (unit), TC-PLT03-003-P01 (API) | Proposed |
| AC-US-PLT03-003-02 (AC-PLT-07-02) | Given a period and a tenant, when they are chosen, then the table shows, for each tenant, the checks made in that period and a total row for all tenants. | TC-PLT03-003-J02 (unit), TC-PLT03-003-P02 (API) | Proposed |
| AC-US-PLT03-003-03 (AC-PLT-07-03) | Given the table, when it is read, then each tenant shows separately the checks that matched, did not match, were refused by the quality or presence checks, and were stopped as spoof attempts, and for each tenant the four figures add up to its checks. | TC-PLT03-003-J03 (unit), TC-PLT03-003-P03 (API) | Proposed |
| AC-US-PLT03-003-04 (AC-PLT-07-04) | Given a check of several photos, when it is counted, then it counts as one check and the number of photos received is also recorded and shown in the last column. | TC-PLT03-003-J04 (unit), TC-PLT03-003-P04 (API) | Proposed |
| AC-US-PLT03-003-05 (AC-PLT-07-09) | Given a Suspended tenant with no checks, when the report is read, then it is listed with zeros; an Offboarded tenant is listed for the periods in which it made checks while its usage record is kept. | TC-PLT03-003-J05 (unit), TC-PLT03-003-P05 (API) | Proposed |
| AC-US-PLT03-003-06 (AC-PLT-07-10) | Given a View-only Support user, when they call the report, then they can read it (decision P-D7); whether they may export is not stated. | TC-PLT03-003-J06 (unit), TC-PLT03-003-P06 (API) | Proposed |
| AC-US-PLT03-003-07 (AC-PLT-07-11) | Given the report reply, when it is read, then it offers no invoice, price or payment field. | TC-PLT03-003-J07 (unit), TC-PLT03-003-P07 (API) | Proposed |
| AC-US-PLT03-003-08 (AC-SEC-PLT-07-01) | Given a tenant administrator or tenant viewer who calls the platform usage route, when it is sent, then nothing is returned on the platform route and the refusal is logged; the tenant comes from the credential, never from the request. | TC-PLT03-003-S01 (security) | Proposed |
| AC-US-PLT03-003-09 (AC-SEC-PLT-07-02) | Given a period or tenant filter with a wrong value (a date that is not a date, a start after the end, a tenant that is not on the list, text with quote characters), when it is sent, then the server refuses it with the standard error naming the field and no query is altered. | TC-PLT03-003-S02 (security) | Proposed |
| AC-US-PLT03-003-10 (AC-SEC-PLT-07-05) | Given a very long period, when the size limit is passed, then the request is refused with the standard error. | TC-PLT03-003-S03 (security) | Proposed |
| AC-US-PLT03-003-11 (AC-SEC-PLT-07-07) | Given the usage figures, when a View-only Support user tries to change any count or setting through the usage routes, then the routes accept reads only. | TC-PLT03-003-S04 (security) | Proposed |
| AC-US-PLT03-003-12 (AC-SEC-PLT-07-08) | Given any failure of the report, when the server answers, then the body is the standard failure body without stack, query or path. | TC-PLT03-003-S05 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT03-003-V01 | from / to: real dates, `from` <= `to`, not in the future, period <= 24 months -> 400 VALIDATION_FAILED naming the field | Proposed |
| TC-PLT03-003-V02 | tenant: a tenant code on the platform list -> 400 VALIDATION_FAILED naming `tenant` | Proposed |

## US-PLT03-004 - Platform administrator: usage figures downloaded as a CSV file

Type BE | workflow W14 | screens PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-004-01 (AC-PLT-07-07) | Given Export CSV, when the administrator presses it, then a CSV file that opens in Excel is downloaded with the same period, tenants and figures as the table, named for the period (decision P-D9). | TC-PLT03-004-J01 (unit), TC-PLT03-004-P01 (API) | Proposed |
| AC-US-PLT03-004-02 (AC-PLT-07-08) | Given a period in which no tenant made a check, when it is exported, then the file holds the header row only. | TC-PLT03-004-J02 (unit), TC-PLT03-004-P02 (API) | Proposed |
| AC-US-PLT03-004-03 (AC-SEC-PLT-07-03) | Given a tenant name or code in the exported file that starts with =, +, - or @, when the file is made, then the cell is made safe so that Excel does not run it as a formula. | TC-PLT03-004-S01 (security) | Proposed |
| AC-US-PLT03-004-04 (AC-SEC-PLT-07-04) | Given the exported file and the download response, when they are read, then they hold counts and tenant names and codes only, no personal data and no template, the file name holds no personal data, and the response tells the browser not to store it. | TC-PLT03-004-S02 (security) | Proposed |
| AC-US-PLT03-004-05 (AC-SEC-PLT-07-05) | Given repeated export requests, when the size or rate limit is passed, then the request is refused or limited with the standard error. | TC-PLT03-004-S03 (security) | Proposed |
| AC-US-PLT03-004-06 (AC-SEC-PLT-07-06) | Given an export, when it is made, then an entry with who, when, the period and the tenant filter is written to the audit log. | TC-PLT03-004-S04 (security) | Proposed |
| AC-US-PLT03-004-07 (AC-SEC-PLT-07-08) | Given any failure of the export, when the server answers, then the body is the standard failure body without stack, query or path. | TC-PLT03-004-S05 (security) | Proposed |

### Proposed validation cases (from the story text)

Each field rule becomes one case in S21 (functional); the tester removes a row an automated case already covers.

| Test case | Rule | State |
|---|---|---|
| TC-PLT03-004-V01 | from / to / tenant: as US-PLT03-003 -> 400 VALIDATION_FAILED naming the field | Proposed |
| TC-PLT03-004-V02 | format: only `csv` -> 400 VALIDATION_FAILED naming `format` | Proposed |

## US-PLT03-005 - Platform administrator: figures for the platform overview

Type BE | workflow W14 | screens PLT-02, PLT-02-empty

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-005-01 (AC-PLT-02-01) | Given a signed-in platform administrator, when the overview opens, then it shows the number of Active, Suspended and Offboarded tenants, and the total checks this month for all tenants. | TC-PLT03-005-J01 (unit), TC-PLT03-005-P01 (API) | Proposed |
| AC-US-PLT03-005-02 (AC-PLT-02-02) | Given tenants have made checks this month, when the overview opens, then it lists the busiest tenants with their checks and their share of the total, and a check of several photos is counted once. | TC-PLT03-005-J02 (unit), TC-PLT03-005-P02 (API) | Proposed |
| AC-US-PLT03-005-03 (AC-PLT-02-03) | Given a tenant that has used 80% or more of its monthly allowance, when the overview opens, then it appears under Close to their allowance with used and allowance, the percentage and the data for a Limits link. | TC-PLT03-005-J03 (unit), TC-PLT03-005-P03 (API) | Proposed |
| AC-US-PLT03-005-04 (AC-PLT-02-06) | Given no tenant exists, when the overview opens, then all counts are zero. | TC-PLT03-005-J04 (unit), TC-PLT03-005-P04 (API) | Proposed |
| AC-US-PLT03-005-05 (AC-PLT-02-08) | Given the overview, when the busiest-tenant block is read, then it shows the three busiest tenants; the number of tenants listed is not stated. | TC-PLT03-005-J05 (unit), TC-PLT03-005-P05 (API) | Proposed |
| AC-US-PLT03-005-06 (AC-PLT-02-09) | Given a check that was just counted, when the overview is opened, then the figures include it within the refresh time. The refresh time is not stated. | TC-PLT03-005-J06 (unit), TC-PLT03-005-P06 (API) | Proposed |
| AC-US-PLT03-005-07 (AC-SEC-PLT-02-01) | Given a tenant administrator, a tenant viewer, or a person with no session, when they call the overview or platform usage routes directly, then the server refuses with the standard error and writes an audit entry; no tenant's figures are returned to them. | TC-PLT03-005-S01 (security) | Proposed |
| AC-US-PLT03-005-08 (AC-SEC-PLT-02-02) | Given the overview response, when it is read, then it holds tenant names, codes and counts only: no face template, no employee name or identifier, no key. | TC-PLT03-005-S02 (security) | Proposed |
| AC-US-PLT03-005-09 (AC-SEC-PLT-02-03) | Given a View-only Support user, when they call a Create tenant or Limits change from the overview directly, then the server refuses it (the hidden button is not the control). | TC-PLT03-005-S03 (security) | Proposed |

## US-PLT03-006 - Platform administrator reads the platform overview

Type FE | workflow W14 | screens PLT-02

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-006-01 (AC-PLT-02-01) | Given a signed-in platform administrator, when the overview opens, then it shows the number of Active, Suspended and Offboarded tenants, and the total checks this month for all tenants. | TC-PLT03-006-E01 (end-to-end), TC-PLT03-006-J01 (unit) | Proposed |
| AC-US-PLT03-006-02 (AC-PLT-02-02) | Given tenants have made checks this month, when the overview opens, then it lists the busiest tenants with their checks and their share of the total, and a check of several photos is counted once. | TC-PLT03-006-E02 (end-to-end), TC-PLT03-006-J02 (unit) | Proposed |
| AC-US-PLT03-006-03 (AC-PLT-02-03) | Given a tenant that has used 80% or more of its monthly allowance, when the overview opens, then it appears under Close to their allowance with used and allowance, the percentage and a Limits link. | TC-PLT03-006-E03 (end-to-end), TC-PLT03-006-J03 (unit) | Proposed |
| AC-US-PLT03-006-04 (AC-PLT-02-04) | Given the busiest-tenants block, when the administrator chooses Usage report, then the usage report opens. | TC-PLT03-006-E04 (end-to-end), TC-PLT03-006-J04 (unit) | Proposed |
| AC-US-PLT03-006-05 (AC-PLT-02-08) | Given the overview, when the busiest-tenant block is read, then it shows the three busiest tenants; the number of tenants listed is not stated. | TC-PLT03-006-E05 (end-to-end), TC-PLT03-006-J05 (unit) | Proposed |
| AC-US-PLT03-006-06 (AC-SEC-PLT-02-04) | Given a tenant name or code with markup or script text, when it is shown on the overview, then it is shown as text and does not run. | TC-PLT03-006-S01 (security) | Proposed |

## US-PLT03-007 - Platform administrator sees 'No tenants yet' and can create the first tenant

Type FE | workflow W14 | screens PLT-02-empty

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-007-01 (AC-PLT-02-06) | Given no tenant exists, when the overview opens, then all counts are zero, the page says 'No tenants yet' and offers Create tenant. | TC-PLT03-007-E01 (end-to-end), TC-PLT03-007-J01 (unit) | Proposed |

## US-PLT03-008 - Platform View-only Support reads the overview without management actions

Type FE | workflow W14 | screens PLT-02

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-008-01 (AC-PLT-02-07) | Given a View-only Support user, when they open the overview, then they read the page, the page says that creating, suspending, offboarding, limits and administrators are not available to their role, and Create tenant is not shown (decision P-D7). | TC-PLT03-008-E01 (end-to-end), TC-PLT03-008-J01 (unit) | Proposed |
| AC-US-PLT03-008-02 (AC-SEC-PLT-02-03) | Given a View-only Support user, when a Create tenant or Limits change is called directly, then the server refuses it (the hidden button is not the control) and the page shows the standard refusal message. | TC-PLT03-008-S01 (security) | Proposed |

## US-PLT03-009 - Platform administrator reads the usage report for a period and tenant

Type FE | workflow W14 | screens PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-009-01 (AC-PLT-07-01) | Given the report, when it opens, then it shows this month's figures for all tenants, and offers the period (this month, earlier months, chosen dates) and the tenant (all, or one). | TC-PLT03-009-E01 (end-to-end), TC-PLT03-009-J01 (unit) | Proposed |
| AC-US-PLT03-009-02 (AC-PLT-07-02) | Given a period and a tenant, when they are chosen, then the table shows, for each tenant, the checks made in that period and a total row for all tenants. | TC-PLT03-009-E02 (end-to-end), TC-PLT03-009-J02 (unit) | Proposed |
| AC-US-PLT03-009-03 (AC-PLT-07-03) | Given the table, when it is read, then each tenant shows separately the checks that matched, did not match, were refused by the quality or presence checks, and were stopped as spoof attempts, and for each tenant the four figures add up to its checks. | TC-PLT03-009-E03 (end-to-end), TC-PLT03-009-J03 (unit) | Proposed |
| AC-US-PLT03-009-04 (AC-PLT-07-04) | Given a check of several photos, when it is counted, then it counts as one check and the number of photos received is also recorded and shown in the last column. | TC-PLT03-009-E04 (end-to-end), TC-PLT03-009-J04 (unit) | Proposed |
| AC-US-PLT03-009-05 (AC-PLT-07-05) | Given the explanation box, when it is read, then it states how checks are counted and that invoicing happens outside the product. | TC-PLT03-009-E05 (end-to-end), TC-PLT03-009-J05 (unit) | Proposed |
| AC-US-PLT03-009-06 (AC-PLT-07-09) | Given a Suspended tenant with no checks, when the report is read, then it is listed with zeros; an Offboarded tenant is listed for the periods in which it made checks while its usage record is kept. | TC-PLT03-009-E06 (end-to-end), TC-PLT03-009-J06 (unit) | Proposed |
| AC-US-PLT03-009-07 (AC-PLT-07-10) | Given a View-only Support user, when they open the report, then they can read it (decision P-D7); whether they may export is not stated. | TC-PLT03-009-E07 (end-to-end), TC-PLT03-009-J07 (unit) | Proposed |
| AC-US-PLT03-009-08 (AC-PLT-07-11) | Given the report, when it is read, then it offers no invoice, price or payment action (FR-004.2). | TC-PLT03-009-E08 (end-to-end), TC-PLT03-009-J08 (unit) | Proposed |
| AC-US-PLT03-009-09 (AC-SEC-PLT-07-02) | Given a period or tenant filter with a wrong value, when the server refuses it, then the page shows the standard error naming the field and the table is not changed. | TC-PLT03-009-S01 (security) | Proposed |
| AC-US-PLT03-009-10 (AC-SEC-PLT-07-08) | Given any failure of the report, when the server answers, then the page shows the standard failure message and no stack, query or path. | TC-PLT03-009-S02 (security) | Proposed |

## US-PLT03-010 - Platform administrator sees 'No checks in this period'

Type FE | workflow W14 | screens PLT-07-empty

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-010-01 (AC-PLT-07-08) | Given a period in which no tenant made a check, when it is chosen, then the page says 'No checks in this period' and asks for another period. | TC-PLT03-010-E01 (end-to-end), TC-PLT03-010-J01 (unit) | Proposed |

## US-PLT03-011 - Platform administrator exports the usage table as a CSV file

Type FE | workflow W14 | screens PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-011-01 (AC-PLT-07-07) | Given Export CSV, when the administrator presses it, then a CSV file that opens in Excel is downloaded with the same period, tenants and figures as the table, named for the period (decision P-D9). | TC-PLT03-011-E01 (end-to-end), TC-PLT03-011-J01 (unit) | Proposed |
| AC-US-PLT03-011-02 (AC-SEC-PLT-07-05) | Given repeated export requests, when the size or rate limit is passed, then the page shows the standard error and the administrator can try again later. | TC-PLT03-011-S01 (security) | Proposed |

## US-PLT03-012 - Checks of the device API are counted with the right outcome and photos

Type INT | workflow W14 | screens PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-012-01 (AC-PLT-07-06) | Given a processed check, when it is stored, then it is counted for its tenant, its day and its month, so that any period can be summed. | TC-PLT03-012-E01 (end-to-end), TC-PLT03-012-P01 (API) | Proposed |
| AC-US-PLT03-012-02 (AC-PLT-07-04) | Given a check of several photos, when it is counted, then it counts as one check and the number of photos received is also recorded and shown in the last column. | TC-PLT03-012-E02 (end-to-end), TC-PLT03-012-P02 (API) | Proposed |
| AC-US-PLT03-012-03 (AC-PLT-07-03) | Given one check of each outcome, when the report is read, then each is under its own column and the four figures add up to the checks. | TC-PLT03-012-E03 (end-to-end), TC-PLT03-012-P03 (API) | Proposed |

## US-PLT03-013 - Overview and usage report agree for the same month

Type INT | workflow W14 | screens PLT-02, PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-013-01 (AC-PLT-02-05) | Given the totals on the overview and the usage report for the same month, when they are compared, then they are equal. | TC-PLT03-013-E01 (end-to-end), TC-PLT03-013-P01 (API) | Proposed |
| AC-US-PLT03-013-02 (AC-PLT-02-04) | Given the busiest-tenants block, when the administrator chooses Usage report, then the usage report opens. | TC-PLT03-013-E02 (end-to-end), TC-PLT03-013-P02 (API) | Proposed |
| AC-US-PLT03-013-03 (AC-PLT-07-03) | Given the usage report, when the figures of a tenant are read, then the four outcome figures add up to its checks. | TC-PLT03-013-E03 (end-to-end), TC-PLT03-013-P03 (API) | Proposed |

## US-PLT03-014 - Test pack: platform routes refuse the wrong roles and the wrong tenants

Type INT | workflow W14 | screens PLT-02, PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-014-01 (AC-SEC-PLT-02-01) | Given a tenant administrator, a tenant viewer, or a person with no session, when they call the overview or platform usage routes directly, then the server refuses with the standard error and writes an audit entry; no tenant's figures are returned to them. | TC-PLT03-014-S01 (security) | Proposed |
| AC-US-PLT03-014-02 (AC-SEC-PLT-02-03) | Given a View-only Support user, when they call a Create tenant or Limits change from the overview directly, then the server refuses it (the hidden button is not the control). | TC-PLT03-014-S02 (security) | Proposed |
| AC-US-PLT03-014-03 (AC-SEC-PLT-07-01) | Given a tenant administrator or tenant viewer who calls the platform usage route, or the own-tenant usage route with another tenant's identifier, when it is sent, then only their own tenant's figures are returned on the tenant route, nothing on the platform route, and the refusal is logged; the tenant comes from the credential, never from the request. | TC-PLT03-014-S03 (security) | Proposed |
| AC-US-PLT03-014-04 (AC-SEC-PLT-07-07) | Given the usage figures, when a View-only Support user tries to change any count or setting through the usage routes, then the routes accept reads only. | TC-PLT03-014-S04 (security) | Proposed |

