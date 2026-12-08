# Test cases - EPIC-PLT-03 User Stories - EPIC-PLT-03 Platform overview and usage (v0.4)

Built by `build_tc_core.py` from `stories.json` and the test cases already named in the sub-task documents (section 2 of each). No test file exists yet, so every case is Proposed. Do not edit by hand: change the story or the sub-task and run again.

## Summary

| Item | Count |
|---|---|
| Stories | 14 |
| Acceptance criteria | 65 |
| Criteria with at least one proposed case | 65 |
| Criteria without one (gap) | 0 |
| Automated test cases found | 0 |
| Proposed cases | 185 |
| of which not tied to one criterion | 0 |
| of which proposed validation cases | 4 |
| Functional cases added by S21: error and edge | 59 |
| Functional cases added by S21: contract | 3 |
| Functional cases added by S21: keyboard | 0 |
| Journeys added by S22 (one per workflow) | 0 |
| Security cases added by S23: control 4, abuse 7, sweep 0, status matrix 0 | 11 |

Letters in this project: J unit test, P API test, E end-to-end test, S security test, C contract test, V validation case (S21), K keyboard case. A case id is never renamed or reused for another meaning.

## US-PLT03-001 - Platform administrator: every processed check is counted per tenant, day and month

Type BE | workflow W14 | screens PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-001-01 (AC-PLT-07-06) | Given a processed check, when it is stored, then it is counted for its tenant, its day and its month, so that any period can be summed. | TC-PLT03-001-J01 (unit), TC-PLT03-001-P01 (API) | Proposed |
| AC-US-PLT03-001-02 (AC-PLT-07-04) | Given a check of several photos, when it is counted, then it counts as one check and the number of photos received is also recorded. | TC-PLT03-001-J02 (unit), TC-PLT03-001-P02 (API) | Proposed |
| AC-US-PLT03-001-03 (AC-PLT-07-03) | Given a counted check, when it is stored, then it is counted under exactly one of matched, not matched, refused or spoof, so that the four figures add up to the checks. | TC-PLT03-001-J03 (unit), TC-PLT03-001-P03 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-001-P04 | alternative flow | API | A refused or spoof check is counted under its own outcome; whether it is billable is open (Q-001, Q-014). |
| TC-PLT03-001-P05 | alternative flow | API | A tenant that makes no check has no row for the day; reports show zeros. |
| TC-PLT03-001-P06 | alternative flow | API | The day boundary is an IST day through the shared day helper; the API time stays UTC. |
| TC-PLT03-001-P07 | alternative flow | API | The outcome columns always add up to the checks (a check has exactly one outcome). |

## US-PLT03-002 - Platform administrator: usage counts are rolled up and can be rebuilt

Type BE | workflow W14 | screens PLT-02, PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-002-01 (AC-PLT-02-05) | Given the totals on the overview and the usage report for the same month, when they are compared, then they are equal. | TC-PLT03-002-J01 (unit), TC-PLT03-002-P01 (API) | Proposed |
| AC-US-PLT03-002-02 (AC-PLT-02-09) | Given a check that was just counted, when the overview is opened, then the figures include it within the refresh time. The refresh time is not stated. | TC-PLT03-002-J02 (unit), TC-PLT03-002-P02 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-002-P03 | alternative flow | API | The job fails part-way: the earlier totals stay as they were and the next run starts again from the last good time. |
| TC-PLT03-002-P04 | alternative flow | API | A rebuild runs while counts are written: the counts written meanwhile are not lost. |
| TC-PLT03-002-P05 | alternative flow | API | Counts older than the 3 months of check log are kept from the daily counters; they are not rebuilt from the log. |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-003-P08 | alternative flow | API | No check in the period for any tenant: `rows` hold zeros and the page shows the empty state (US-PLT03-010). |
| TC-PLT03-003-P09 | alternative flow | API | A Suspended tenant with no checks is listed with zeros; an Offboarded tenant is listed for the periods in which it made checks, while its usage record is kept (suggested). |
| TC-PLT03-003-P10 | alternative flow | API | A period that crosses the 3 months of check log is answered from the counters. |
| TC-PLT03-003-P11 | alternative flow | API | A View-only Support user reads the report; a request that tries to change a count is refused because the route accepts reads only. |
| TC-PLT03-003-P12 | alternative flow | API | The reply never carries a price, an invoice or a payment field. |
| TC-PLT03-003-P13 | named error | API | ForbiddenError: A tenant credential or a missing platform role -> 403 FORBIDDEN, refusal audited, no figures |
| TC-PLT03-003-P14 | named error | API | PeriodTooLongError: Period over 24 months -> 400 VALIDATION_FAILED |
| TC-PLT03-003-P15 | named error | API | Any other failure: Database or internal error -> Standard failure body, no stack, query or path |
| TC-PLT03-003-C01 | contract | contract | C-PLT03-01: request and response shape (fields, types, status codes); extra fields refused |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-004-P03 | alternative flow | API | Empty period: a file with the header row only (suggested; Appendix B item 11 leaves it open). |
| TC-PLT03-004-P04 | alternative flow | API | Export requests repeat quickly: the rate limit answers 429 with `Retry-After`. |
| TC-PLT03-004-P05 | alternative flow | API | A tenant name that starts with = is exported with the safe prefix and is not run as a formula. |
| TC-PLT03-004-P06 | named error | API | ForbiddenError: Tenant credential or missing platform role -> 403 FORBIDDEN, audited |
| TC-PLT03-004-P07 | named error | API | RateLimitedError: Too many export requests -> 429 with Retry-After |
| TC-PLT03-004-P08 | named error | API | Any other failure: Internal error -> Standard failure body |
| TC-PLT03-004-C01 | contract | contract | C-PLT03-02: request and response shape (fields, types, status codes); extra fields refused |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-005-P07 | alternative flow | API | No tenant exists: all counts are zero and the lists are empty. |
| TC-PLT03-005-P08 | alternative flow | API | A tenant with no checks is not among the busiest tenants. |
| TC-PLT03-005-P09 | alternative flow | API | A tenant with no allowance set is left out of the near-allowance list. |
| TC-PLT03-005-P10 | alternative flow | API | A View-only Support user reads the reply; any Create tenant or Limits change sent to the overview route, or to the routes of EPIC-PLT-01 and EPIC-PLT-02, is refused for that role. |
| TC-PLT03-005-P11 | alternative flow | API | Tenant names with markup are returned as plain text. |
| TC-PLT03-005-P12 | named error | API | ForbiddenError: Tenant credential, no session or a role that may not call the route -> 403 or 401, audited, no figures |
| TC-PLT03-005-P13 | named error | API | Any other failure: Internal error -> Standard failure body |
| TC-PLT03-005-C01 | contract | contract | C-PLT03-03: request and response shape (fields, types, status codes); extra fields refused |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-006-E06 | alternative flow | end-to-end | The call fails: the standard message is shown and the figures are not drawn. |
| TC-PLT03-006-E07 | alternative flow | end-to-end | No tenant is close to its allowance: the block says so in plain words (wording to confirm). |
| TC-PLT03-006-E08 | alternative flow | end-to-end | The session has ended: the page goes to sign-in and shows no figures. |
| TC-PLT03-006-E09 | alternative flow | end-to-end | A tenant name that holds markup is shown as text and does not run. |
| TC-PLT03-006-E10 | named error | end-to-end | 401 UNAUTHORIZED: Session ended -> Go to sign-in |
| TC-PLT03-006-E11 | named error | end-to-end | Any failure: Call fails -> Standard message, no figures |

## US-PLT03-007 - Platform administrator sees 'No tenants yet' and can create the first tenant

Type FE | workflow W14 | screens PLT-02-empty

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-007-01 (AC-PLT-02-06) | Given no tenant exists, when the overview opens, then all counts are zero, the page says 'No tenants yet' and offers Create tenant. | TC-PLT03-007-E01 (end-to-end), TC-PLT03-007-J01 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-007-E02 | alternative flow | end-to-end | The call fails: the standard message is shown instead of the card. |
| TC-PLT03-007-E03 | alternative flow | end-to-end | A View-only Support user sees the card without the Create tenant button (US-PLT03-008). |

## US-PLT03-008 - Platform View-only Support reads the overview without management actions

Type FE | workflow W14 | screens PLT-02

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-008-01 (AC-PLT-02-07) | Given a View-only Support user, when they open the overview, then they read the page, the page says that creating, suspending, offboarding, limits and administrators are not available to their role, and Create tenant is not shown (decision P-D7). | TC-PLT03-008-E01 (end-to-end), TC-PLT03-008-J01 (unit) | Proposed |
| AC-US-PLT03-008-02 (AC-SEC-PLT-02-03) | Given a View-only Support user, when a Create tenant or Limits change is called directly, then the server refuses it (the hidden button is not the control) and the page shows the standard refusal message. | TC-PLT03-008-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-008-E02 | alternative flow | end-to-end | The Limits buttons in the near-allowance list stay as links; the Limits page applies the role rule (EPIC-PLT-02). |
| TC-PLT03-008-E03 | alternative flow | end-to-end | A direct call that the hidden button would have made is refused by the server and the page shows the standard refusal message. |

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

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-009-E09 | alternative flow | end-to-end | Chosen dates are wrong: the server's field message is shown next to the field and the table is not changed. |
| TC-PLT03-009-E10 | alternative flow | end-to-end | A Suspended tenant is shown with zeros. |
| TC-PLT03-009-E11 | alternative flow | end-to-end | The call fails: the standard message is shown without technical detail. |
| TC-PLT03-009-E12 | alternative flow | end-to-end | A tenant name that holds markup is shown as text. |
| TC-PLT03-009-E13 | alternative flow | end-to-end | A View-only Support user reads the report like the Super Administrator. |
| TC-PLT03-009-E14 | named error | end-to-end | 400 VALIDATION_FAILED: Wrong period or tenant -> Field message next to the field |
| TC-PLT03-009-E15 | named error | end-to-end | 401 UNAUTHORIZED: Session ended -> Go to sign-in |
| TC-PLT03-009-E16 | named error | end-to-end | Any failure: Call fails -> Standard message |

## US-PLT03-010 - Platform administrator sees 'No checks in this period'

Type FE | workflow W14 | screens PLT-07-empty

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-010-01 (AC-PLT-07-08) | Given a period in which no tenant made a check, when it is chosen, then the page says 'No checks in this period' and asks for another period. | TC-PLT03-010-E01 (end-to-end), TC-PLT03-010-J01 (unit) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-010-E02 | alternative flow | end-to-end | The administrator changes the period: the table returns if checks exist. |
| TC-PLT03-010-E03 | alternative flow | end-to-end | Export on an empty period: the server's answer decides (a header-only file, suggested; Appendix B item 11). |

## US-PLT03-011 - Platform administrator exports the usage table as a CSV file

Type FE | workflow W14 | screens PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-011-01 (AC-PLT-07-07) | Given Export CSV, when the administrator presses it, then a CSV file that opens in Excel is downloaded with the same period, tenants and figures as the table, named for the period (decision P-D9). | TC-PLT03-011-E01 (end-to-end), TC-PLT03-011-J01 (unit) | Proposed |
| AC-US-PLT03-011-02 (AC-SEC-PLT-07-05) | Given repeated export requests, when the size or rate limit is passed, then the page shows the standard error and the administrator can try again later. | TC-PLT03-011-S01 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-011-E02 | alternative flow | end-to-end | Too many exports: the page shows the 'try again later' message from the server. |
| TC-PLT03-011-E03 | alternative flow | end-to-end | A View-only Support user presses Export: allowed as read-only data (suggested; Appendix B item 4). |
| TC-PLT03-011-E04 | alternative flow | end-to-end | An empty period: a header-only file is downloaded (suggested). |
| TC-PLT03-011-E05 | named error | end-to-end | 429 RATE_LIMITED: Too many exports -> Message with the retry time |
| TC-PLT03-011-E06 | named error | end-to-end | 403 FORBIDDEN: Role may not export -> Standard refusal message |
| TC-PLT03-011-E07 | named error | end-to-end | 401 UNAUTHORIZED: Session ended -> Go to sign-in |

## US-PLT03-012 - Checks of the device API are counted with the right outcome and photos

Type INT | workflow W14 | screens PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-012-01 (AC-PLT-07-06) | Given a processed check, when it is stored, then it is counted for its tenant, its day and its month, so that any period can be summed. | TC-PLT03-012-E01 (end-to-end), TC-PLT03-012-P01 (API) | Proposed |
| AC-US-PLT03-012-02 (AC-PLT-07-04) | Given a check of several photos, when it is counted, then it counts as one check and the number of photos received is also recorded and shown in the last column. | TC-PLT03-012-E02 (end-to-end), TC-PLT03-012-P02 (API) | Proposed |
| AC-US-PLT03-012-03 (AC-PLT-07-03) | Given one check of each outcome, when the report is read, then each is under its own column and the four figures add up to the checks. | TC-PLT03-012-E03 (end-to-end), TC-PLT03-012-P03 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-012-P04 | alternative flow | API | The device API stores the check but the count fails: both are undone (rollback test). |
| TC-PLT03-012-P05 | alternative flow | API | The outcome names of EPIC-API-02 and EPIC-API-03 change: the mapping is updated and tested. |

## US-PLT03-013 - Overview and usage report agree for the same month

Type INT | workflow W14 | screens PLT-02, PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-013-01 (AC-PLT-02-05) | Given the totals on the overview and the usage report for the same month, when they are compared, then they are equal. | TC-PLT03-013-E01 (end-to-end), TC-PLT03-013-P01 (API) | Proposed |
| AC-US-PLT03-013-02 (AC-PLT-02-04) | Given the busiest-tenants block, when the administrator chooses Usage report, then the usage report opens. | TC-PLT03-013-E02 (end-to-end), TC-PLT03-013-P02 (API) | Proposed |
| AC-US-PLT03-013-03 (AC-PLT-07-03) | Given the usage report, when the figures of a tenant are read, then the four outcome figures add up to its checks. | TC-PLT03-013-E03 (end-to-end), TC-PLT03-013-P03 (API) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-013-P04 | alternative flow | API | A check is counted while the pages are open: the difference must be within the refresh time and disappear after it. |
| TC-PLT03-013-P05 | alternative flow | API | Tenants with zero checks appear on the report and not among the busiest tenants. |

## US-PLT03-014 - Test pack: platform routes refuse the wrong roles and the wrong tenants

Type INT | workflow W14 | screens PLT-02, PLT-07

### Acceptance criteria to test cases

| AC | Criterion | Test cases | State |
|---|---|---|---|
| AC-US-PLT03-014-01 (AC-SEC-PLT-02-01) | Given a tenant administrator, a tenant viewer, or a person with no session, when they call the overview or platform usage routes directly, then the server refuses with the standard error and writes an audit entry; no tenant's figures are returned to them. | TC-PLT03-014-S01 (security) | Proposed |
| AC-US-PLT03-014-02 (AC-SEC-PLT-02-03) | Given a View-only Support user, when they call a Create tenant or Limits change from the overview directly, then the server refuses it (the hidden button is not the control). | TC-PLT03-014-S02 (security) | Proposed |
| AC-US-PLT03-014-03 (AC-SEC-PLT-07-01) | Given a tenant administrator or tenant viewer who calls the platform usage route, or the own-tenant usage route with another tenant's identifier, when it is sent, then only their own tenant's figures are returned on the tenant route, nothing on the platform route, and the refusal is logged; the tenant comes from the credential, never from the request. | TC-PLT03-014-S03 (security) | Proposed |
| AC-US-PLT03-014-04 (AC-SEC-PLT-07-07) | Given the usage figures, when a View-only Support user tries to change any count or setting through the usage routes, then the routes accept reads only. | TC-PLT03-014-S04 (security) | Proposed |

### Functional cases added by S21 (error, edge, contract, keyboard)

Letters name the test layer; the Kind column says what the case proves. A tester removes a row an automated case already covers.

| Test case | Kind | Layer | Case |
|---|---|---|---|
| TC-PLT03-014-P01 | alternative flow | API | The audit log is down: the call is refused, not allowed (shared rule AC-SEC-PLT-23). |

### Security cases added by S23 (letter S, with the @owasp tag)

| Test case | Control | Criterion | Tag for the test |
|---|---|---|---|
| TC-PLT03-014-S05 | A06: No new library; a CSV library, if chosen, falls under the dependency audit of EPIC-SEC-01 |  | `@owasp A06   (No new library; a CSV library, if chosen, falls under the dependency a)` |
| TC-PLT03-014-S06 | A07: Sign-in and session rules are built in EPIC-LGN-01 and EPIC-SEC-01; this epic adds no sign-in or session code |  | `@owasp A07   (Sign-in and session rules are built in EPIC-LGN-01 and EPIC-SEC-01; th)` |
| TC-PLT03-014-S07 | A08: No upload and no software update; the export is a download of counts |  | `@owasp A08   (No upload and no software update; the export is a download of counts)` |
| TC-PLT03-014-S08 | A10: No call to another address is made from this epic; invoicing takes the CSV file outside the product |  | `@owasp A10   (No call to another address is made from this epic; invoicing takes the)` |

#### Abuse cases for the routes of this epic

Routes: C-PLT03-01 GET /admin/v1/usage; C-PLT03-02 GET /admin/v1/usage?format=csv; C-PLT03-03 GET /admin/v1/overview

| Test case | Abuse case | Expected result on every route above |
|---|---|---|
| TC-PLT03-014-S09 | No credential | no session cookie, an expired one, or one ended by sign-out -> 401, one standard body, no data, a security-log entry (A01, A07). |
| TC-PLT03-014-S10 | Wrong role or scope | ACC-T2 Sunil Kapoor (Tenant Viewer) on every write route; ACC-T1 Meena Iyer (Tenant Administrator) on the platform routes; ACC-P2 Vikram Shah (Platform View-only Support) on every write route; ACC-P1 only where the epic says Super Administrator -> 403 and nothing is changed (A01). |
| TC-PLT03-014-S11 | Wrong company | ACC-T3 Rahul Nair (DMO02) calls with ids that belong to ABC01 -> the same answer as an id that does not exist; nothing read or changed; a tenant name or id in the body or query is ignored or refused (A01, SC-A01-02). |
| TC-PLT03-014-S12 | Forged id in the path | These routes carry no id in the path; the case then checks the ids and filters in the query and the body the same way (A01). |
| TC-PLT03-014-S13 | Repeated attempts | Calls past the limit of the route -> 429 with Retry-After and the standard body; the limit is per key or per session as the story says; a route without a limit is named here with the reason (A04, SC-A04-03). |
| TC-PLT03-014-S14 | Oversized and malformed input | Body over the cap -> 413 before it is read; wrong type, length or range, unknown fields, broken JSON -> 422 naming the field, nothing saved (A03, SC-A03-01). |
| TC-PLT03-014-S15 | Injected control characters | NUL and control characters, header break (CR LF), markup, SQL quote, very long text and template syntax in the path, the query and the body -> never 5xx, no stack, query or library name, stored and shown as plain text, no extra header or log line (A03, SC-A03-02, SC-A03-06). |


## Security control trace (S23)

One row per control of the LLD table 7a. The cases are the security cases already named in the sub-task documents; a control without one got a new case above. Put the tag line on the test, so check_owasp.py can trace it.

| Code | Control | Criterion | Cases | Tag |
|---|---|---|---|---|
| A01 | Platform routes refuse tenant roles, tenant viewers and no session; tenant never taken from the request | AC-SEC-PLT-02-01 | TC-PLT03-005-S01, TC-PLT03-014-S01 | `@owasp A01 AC-SEC-PLT-02-01  (Platform routes refuse tenant roles, tenant viewer)` |
| A01 | Same refusal on the platform usage route and the CSV; tenant credentials get nothing | AC-SEC-PLT-07-01 | TC-PLT03-003-S01, TC-PLT03-014-S03 | `@owasp A01 AC-SEC-PLT-07-01  (Same refusal on the platform usage route and the C)` |
| A01 | View-only Support cannot call Create tenant or Limits change; the hidden button is not the control | AC-SEC-PLT-02-03 | TC-PLT03-005-S03, TC-PLT03-008-S01, TC-PLT03-014-S02 | `@owasp A01 AC-SEC-PLT-02-03  (View-only Support cannot call Create tenant or Lim)` |
| A01 | Usage routes accept reads only; no write handler exists | AC-SEC-PLT-07-07 | TC-PLT03-003-S04, TC-PLT03-014-S04 | `@owasp A01 AC-SEC-PLT-07-07  (Usage routes accept reads only; no write handler e)` |
| A02 | Overview reply holds tenant names, codes and counts only (presenter whitelist) | AC-SEC-PLT-02-02 | TC-PLT03-005-S02 | `@owasp A02 AC-SEC-PLT-02-02  (Overview reply holds tenant names, codes and count)` |
| A02 | CSV holds counts and tenant names and codes only; file name without personal data; no-store header | AC-SEC-PLT-07-04 | TC-PLT03-004-S02 | `@owasp A02 AC-SEC-PLT-07-04  (CSV holds counts and tenant names and codes only; )` |
| A03 | Tenant name or code with markup is shown as text on the overview (also NearAllowanceCard.render) | AC-SEC-PLT-02-04 | TC-PLT03-006-S01 | `@owasp A03 AC-SEC-PLT-02-04  (Tenant name or code with markup is shown as text o)` |
| A03 | Wrong date, start after end, tenant not on the list, quote characters: refused naming the field; no query altered | AC-SEC-PLT-07-02 | TC-PLT03-003-S02, TC-PLT03-009-S01 | `@owasp A03 AC-SEC-PLT-07-02  (Wrong date, start after end, tenant not on the lis)` |
| A03 | A cell starting with = + - or @ is made text in the CSV | AC-SEC-PLT-07-03 | TC-PLT03-004-S01 | `@owasp A03 AC-SEC-PLT-07-03  (A cell starting with = + - or @ is made text in th)` |
| A04 | Period over 24 months refused; repeated exports limited with 429 and Retry-After | AC-SEC-PLT-07-05 | TC-PLT03-003-S03, TC-PLT03-004-S03, TC-PLT03-011-S01 | `@owasp A04 AC-SEC-PLT-07-05  (Period over 24 months refused; repeated exports li)` |
| A05 | Any failure answers with the standard failure body: no stack, query or path | AC-SEC-PLT-07-08 | TC-PLT03-003-S05, TC-PLT03-004-S05, TC-PLT03-009-S02 | `@owasp A05 AC-SEC-PLT-07-08  (Any failure answers with the standard failure body)` |
| A06 | No new library; a CSV library, if chosen, falls under the dependency audit of EPIC-SEC-01 |  | TC-PLT03-014-S05 | `@owasp A06   (No new library; a CSV library, if chosen, falls un)` |
| A07 | Sign-in and session rules are built in EPIC-LGN-01 and EPIC-SEC-01; this epic adds no sign-in or session code |  | TC-PLT03-014-S06 | `@owasp A07   (Sign-in and session rules are built in EPIC-LGN-01)` |
| A08 | No upload and no software update; the export is a download of counts |  | TC-PLT03-014-S07 | `@owasp A08   (No upload and no software update; the export is a )` |
| A09 | Refused calls to the overview and usage routes write an audit entry (who, when, route) | AC-SEC-PLT-02-01 | TC-PLT03-005-S01, TC-PLT03-014-S01 | `@owasp A09 AC-SEC-PLT-02-01  (Refused calls to the overview and usage routes wri)` |
| A09 | Every export writes who, when, period and tenant filter in the same unit of work; export refused if the entry cannot be written | AC-SEC-PLT-07-06 | TC-PLT03-004-S04 | `@owasp A09 AC-SEC-PLT-07-06  (Every export writes who, when, period and tenant f)` |
| A10 | No call to another address is made from this epic; invoicing takes the CSV file outside the product |  | TC-PLT03-014-S08 | `@owasp A10   (No call to another address is made from this epic;)` |

## Dialog keyboard matrix

One row per dialog, drawer or pop-up found in the story text. Rules: (1) first focus inside; (2) Tab and Shift+Tab never leave; (3) Escape does what the screen says; (4) on close the focus returns to the opener. The tester confirms the list against the high-fidelity page. Test the shared dialog component once with a parametrised unit test over its variants and open one dialog of each kind in a real browser.

| Story | Dialog (from the story text) | Case |
|---|---|---|
| - | no dialog in this epic | - |

