# Master requirements traceability matrix (v0.1)

Version 0.1 | 6 December 2026 | made with maintain-rtm v1.1 from the 25 epic RTMs | generated, do not edit by hand

[TOC]

## 1. Summary

**616 rows (one per requirement and story): 616 Not started.** "Not started" means nothing is built; the design columns (LLD, sub-task, test case, security test, workflow test) are all filled. Sprint, release and result stay empty until the sprint plan (S27) and the first test run.

| Item | Count |
|---|---|
| Requirements in the FRD master | 155 |
| Requirements covered by at least one story | 150 |
| of which only through a story that cites the whole feature | 0 |
| Phase 2 requirements (FR-035 to FR-038), out of scope | 5 |
| Requirements with no story | 0 |
| Stories | 367 |
| Epics | 25 |

## 2. Requirements with no story

None.

## 3. Requirements covered only at feature level

These stories name the feature (for example FR-042) and not the single requirement. The requirement is counted as covered; a story that names it exactly makes the trace sharper.

| FRD ID | Requirement | Stories |
|---|---|---|

## 4. Phase 2 requirements (out of scope)

| FRD ID | Requirement |
|---|---|
| FR-035.1 | The web application shall let an authorised user enroll an employee by capturing a photo with the device camer |
| FR-035.2 | The enrollment shall use the same quality and live-person checks as FR-011. |
| FR-036.1 | The web application shall provide a check-in screen that uses the live frame guide (FR-022), runs the check an |
| FR-037.1 | The web application shall show live check-ins, refusals with reasons and gate status for the tenant. |
| FR-038.1 | The web application shall let an employee view their enrollment status and raise a request to re-register or r |

## 5. Where the per-epic matrices are

One RTM per epic under `modules/<MOD>/rtm/` (md, csv, html), with its own gaps and the CR-baseline items. The master csv is `RTM-MASTER-v0.1.csv`.

## 6. Rows added for release R133

Release R133 (CR-FDAPI-0003, 23 December 2026) adds 6 rows to `RTM-MASTER-v0.1.csv` (one per requirement and story). The csv is the full record; the counts in section 1 are as built on 6 December 2026 and are not recomputed here.

| FRD ID | Epic | Story | Sub-tasks | Test cases | Release | Sprint |
|---|---|---|---|---|---|---|
| FR-021.7 | EPIC-TEN-06 | US-TEN06-020 | ST-TEN06-020-BE-01, ST-TEN06-020-BE-02, ST-TEN06-020-FE-01, ST-TEN06-020-FE-02, ST-TEN06-020-FE-03 | TC-TEN06-020-P01, TC-TEN06-020-P02, TC-TEN06-020-P03, TC-TEN06-020-P04, TC-TEN06-020-P05, TC-TEN06-020-P06, TC-TEN06-020-P07, TC-TEN06-020-S01, TC-TEN06-020-C01, TC-TEN06-020-C02, TC-TEN06-020-C03, TC-TEN06-020-F01, TC-TEN06-020-F02, TC-TEN06-020-H01, TC-TEN06-020-J21, TC-TEN06-020-J30 | R133 | S258, S259 |
| FR-021.9 | EPIC-TEN-06 | US-TEN06-021 | ST-TEN06-021-FE-01, ST-TEN06-021-FE-02 | TC-TEN06-021-H01, TC-TEN06-021-J21, TC-TEN06-021-J30 | R133 | S259 |
| FR-021.8 | EPIC-API-04 | US-API04-020 | ST-API04-020-BE-01, ST-API04-020-BE-02, ST-API04-020-BE-03 | TC-API04-020-P01, TC-API04-020-P02, TC-API04-020-P03, TC-API04-020-P04, TC-API04-020-P05, TC-API04-020-S01 | R133 | S258, S259 |
| FR-017.12 | EPIC-API-03 | US-API03-030 | ST-API03-030-BE-01, ST-API03-030-BE-02 | TC-API03-030-P01, TC-API03-030-P02, TC-API03-030-S01, TC-API03-030-P03, TC-API03-030-P04 | R133 | S258, S259 |
| FR-009.5 | EPIC-PLT-05 | US-PLT05-030 | ST-PLT05-030-BE-01, ST-PLT05-030-FE-01 | TC-PLT05-030-P01, TC-PLT05-030-P02, TC-PLT05-030-P03, TC-PLT05-030-P04, TC-PLT05-030-P05, TC-PLT05-030-C01 | R133 | S258, S259 |
| FR-045.4 | EPIC-SEC-01 | US-SEC01-030 | ST-SEC01-030-DOC-01, ST-SEC01-030-DOC-02 | none automated | R133 | S259 |
