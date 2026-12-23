# Sub-tasks US-PLT05-030 Five photo-quality limits in the parameter catalogue

FaceDetectAPI (FDAPI) - R133 addendum, v0.1, 23 December 2026, added for release R133. Change request CR-FDAPI-0003.

## 1. Purpose and status

As a platform administrator I want the five photo-quality limits in the parameter catalogue, with names, standard values and ranges, so that I approve or set them like the other values. This document breaks the story into sub-tasks. Each card names the file, what to do, the test written first and when it is done. Sub-task ids that appear in the code headers are kept.

| Item | Value |
|---|---|
| Story | US-PLT05-030 Five photo-quality limits in the parameter catalogue |
| Epic | EPIC-PLT-05 Tenant parameters with approval |
| Story type and size | BE, size Medium |
| Actor and trigger | Platform administrator. A tenant asks for one of the five limits, or the administrator sets one directly. |
| Built from | `stories.json` (US-PLT05-030); `Docs/change-requests/CR-FDAPI-0003-customer-testing-photo-limits-v0.1.md`; `Docs/releases/R133/sprints/S258/PRD.md` and `S259/PRD.md` |
| FRD | FR-009.5 |
| Sub-tasks | 2 (030-BE-01, 030-FE-01) |
| Acceptance criteria | 3 |
| Release and sprint | R133, S258, S259 |
| Version | v0.1, 23 December 2026, added for release R133 |

## 2. Acceptance criteria and tests

Test case ids follow the code (`@tc` tags). Results: see `Docs/releases/R133/RELEASE.md`.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-PLT05-030.1 | AC-PLT05-030.1 | Given the catalogue, when it is read, then it holds the five keys with the platform standard as default, none of the keys ends in `_pct`, and the catalogue has twelve entries. | TC-PLT05-030-P01, TC-PLT05-030-P02, TC-PLT05-030-P05 | ST-PLT05-030-BE-01 |
| AC-PLT05-030.2 | AC-PLT05-030.2 | Given a value for one of the five keys, when it is checked, then a whole number inside the range (equal to the group-limit range) is accepted either way and a value outside or of the wrong kind is refused. | TC-PLT05-030-P03, TC-PLT05-030-P04 | ST-PLT05-030-BE-01 |
| AC-PLT05-030.3 | AC-PLT05-030.3 | Given the platform parameter pages, when they list names, then the five keys have their names and show as whole numbers. | TC-PLT05-030-C01 | ST-PLT05-030-FE-01 |

## 3. Sub-task cards

### ST-PLT05-030-BE-01 Catalogue entries and range checks

| Item | Value |
|---|---|
| Files | `libs/parameters/policies/parameter_catalogue_policy.py` |
| What to do | Catalogue entries and range checks |
| Test first | TC-PLT05-030-P01, TC-PLT05-030-P02, TC-PLT05-030-P03, TC-PLT05-030-P04, TC-PLT05-030-P05 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

### ST-PLT05-030-FE-01 Names of the five keys on the platform parameter pages

| Item | Value |
|---|---|
| Files | `frontend/src/features/parameters/constants/parameters.constants.ts`, `features/monitoring/constants/auditLog.constants.ts` |
| What to do | Names of the five keys on the platform parameter pages |
| Test first | TC-PLT05-030-C01 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first |
|---|---|---|
| 1 | ST-PLT05-030-BE-01 | TC-PLT05-030-P01, TC-PLT05-030-P02, TC-PLT05-030-P03, TC-PLT05-030-P04, TC-PLT05-030-P05 |
| 2 | ST-PLT05-030-FE-01 | TC-PLT05-030-C01 |
