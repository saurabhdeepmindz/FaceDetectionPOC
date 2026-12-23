# Sub-tasks US-TEN06-020 Tenant asks for, and sees, five photo-quality limits

FaceDetectAPI (FDAPI) - R133 addendum, v0.1, 23 December 2026, added for release R133. Change request CR-FDAPI-0003.

## 1. Purpose and status

As a tenant Administrator I want to see and ask for my own limits for face height, distance from the centre and head turn, nod and roll, so that photos taken on phones and at gates are not refused for small differences. This document breaks the story into sub-tasks. Each card names the file, what to do, the test written first and when it is done. Sub-task ids that appear in the code headers are kept.

| Item | Value |
|---|---|
| Story | US-TEN06-020 Tenant asks for, and sees, five photo-quality limits |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | BE, size Medium |
| Actor and trigger | Tenant Administrator. Many genuine people are refused at the photo gate (head tilt, face too far, face off centre) and the Administrator opens Match Strictness and Policy. |
| Built from | `stories.json` (US-TEN06-020); `Docs/change-requests/CR-FDAPI-0003-customer-testing-photo-limits-v0.1.md`; `Docs/releases/R133/sprints/S258/PRD.md` and `S259/PRD.md` |
| FRD | FR-021.7, FR-009.3 |
| Sub-tasks | 5 (020-BE-01, 020-BE-02, 020-FE-01, 020-FE-02, 020-FE-03) |
| Acceptance criteria | 4 |
| Release and sprint | R133, S258, S259 |
| Version | v0.1, 23 December 2026, added for release R133 |

## 2. Acceptance criteria and tests

Test case ids follow the code (`@tc` tags). Results: see `Docs/releases/R133/RELEASE.md`.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-020-AC01 | AC-TEN-13-13 | Given a tenant Administrator, when the policy is read, then the reply holds nine values with nine standard values and nine ranges, and a limit that nobody set shows the platform standard; the page shows the five photo-quality limits with their ranges after the four older values. | TC-TEN06-020-P01, TC-TEN06-020-P02, TC-TEN06-020-P03, TC-TEN06-020-P04, TC-TEN06-020-P07, TC-TEN06-020-F01, TC-TEN06-020-J21 | ST-TEN06-020-BE-01, ST-TEN06-020-FE-01, ST-TEN06-020-FE-02 |
| TEN06-020-AC02 | AC-TEN-13-14 | Given an Administrator who changes any of the five limits and writes a reason, when they ask for approval, then each changed value goes into the approval flow under its own key in whole numbers, shows as waiting under its field, and every step is recorded with the old and the new value; a limit left out keeps its value and null goes back to the standard. | TC-TEN06-020-P05, TC-TEN06-020-P06, TC-TEN06-020-F02, TC-TEN06-020-H01 | ST-TEN06-020-BE-01, ST-TEN06-020-FE-01 |
| TEN06-020-AC03 | AC-TEN-13-15 | Given a limit outside its range or of the wrong kind, when the request is made, then the whole request is stopped, nothing changes, the refusal is recorded and the page says it in words. | TC-TEN06-020-S01, TC-TEN06-020-H01, TC-TEN06-020-J30 | ST-TEN06-020-BE-01, ST-TEN06-020-FE-01, ST-TEN06-020-FE-03 |
| TEN06-020-AC04 | AC-TEN-13-16 | Given migration 0039, when it runs up, down and up again, then five nullable columns appear on `tenant_policy` and go; an existing row stays valid and means the platform standard. | TC-TEN06-020-C01, TC-TEN06-020-C02, TC-TEN06-020-C03 | ST-TEN06-020-BE-02 |

## 3. Sub-task cards

### ST-TEN06-020-BE-01 Policy values, repository, service and view with nine fields

| Item | Value |
|---|---|
| Files | `libs/policy/models/policy_values_model.py`, `libs/policy/policies/platform_limits_policy.py`, `libs/policy/repositories/policy_value/database.py`, `libs/policy/services/policy_service.py` |
| What to do | Policy values, repository, service and view with nine fields |
| Test first | TC-TEN06-020-P01, TC-TEN06-020-P02, TC-TEN06-020-P03, TC-TEN06-020-P04, TC-TEN06-020-P05, TC-TEN06-020-P06, TC-TEN06-020-P07, TC-TEN06-020-S01 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

### ST-TEN06-020-BE-02 Migration 0039 and the parameter store mirror

| Item | Value |
|---|---|
| Files | `migrations/versions/0039_tenant_gate_limits.py`, `libs/parameters/repositories/parameter_store/database.py` |
| What to do | Migration 0039 and the parameter store mirror |
| Test first | TC-TEN06-020-C01, TC-TEN06-020-C02, TC-TEN06-020-C03 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

### ST-TEN06-020-FE-01 Policy types, service mapping to the catalogue keys, hook and constants

| Item | Value |
|---|---|
| Files | `frontend/src/features/policy/types/policy.types.ts`, `services/policy.service.ts`, `hooks/usePolicy.ts`, `constants/policy.constants.ts` |
| What to do | Policy types, service mapping to the catalogue keys, hook and constants |
| Test first | TC-TEN06-020-F01, TC-TEN06-020-F02, TC-TEN06-020-H01 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

### ST-TEN06-020-FE-02 Nine-field form in two sections on the page

| Item | Value |
|---|---|
| Files | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx`, `MatchPolicyRoute.tsx` |
| What to do | Nine-field form in two sections on the page |
| Test first | TC-TEN06-020-J21 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

### ST-TEN06-020-FE-03 Playwright journey: a limit outside its range is said in words

| Item | Value |
|---|---|
| Files | `frontend/tests/e2e/policy.spec.ts` |
| What to do | Playwright journey: a limit outside its range is said in words |
| Test first | TC-TEN06-020-J30 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first |
|---|---|---|
| 1 | ST-TEN06-020-BE-01 | TC-TEN06-020-P01, TC-TEN06-020-P02, TC-TEN06-020-P03, TC-TEN06-020-P04, TC-TEN06-020-P05, TC-TEN06-020-P06, TC-TEN06-020-P07, TC-TEN06-020-S01 |
| 2 | ST-TEN06-020-BE-02 | TC-TEN06-020-C01, TC-TEN06-020-C02, TC-TEN06-020-C03 |
| 3 | ST-TEN06-020-FE-01 | TC-TEN06-020-F01, TC-TEN06-020-F02, TC-TEN06-020-H01 |
| 4 | ST-TEN06-020-FE-02 | TC-TEN06-020-J21 |
| 5 | ST-TEN06-020-FE-03 | TC-TEN06-020-J30 |
