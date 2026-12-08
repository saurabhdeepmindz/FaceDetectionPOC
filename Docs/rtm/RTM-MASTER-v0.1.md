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

