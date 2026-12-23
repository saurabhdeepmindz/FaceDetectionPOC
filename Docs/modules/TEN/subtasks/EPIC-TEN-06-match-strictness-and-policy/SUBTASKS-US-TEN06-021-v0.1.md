# Sub-tasks US-TEN06-021 One-click preset for photos from phones

FaceDetectAPI (FDAPI) - R133 addendum, v0.1, 23 December 2026, added for release R133. Change request CR-FDAPI-0003.

## 1. Purpose and status

As a tenant Administrator I want a button that fills the form with tested values for photos taken on phones, so that I do not have to find the numbers myself. This document breaks the story into sub-tasks. Each card names the file, what to do, the test written first and when it is done. Sub-task ids that appear in the code headers are kept.

| Item | Value |
|---|---|
| Story | US-TEN06-021 One-click preset for photos from phones |
| Epic | EPIC-TEN-06 Match strictness and policy |
| Story type and size | FE, size Low |
| Actor and trigger | Tenant Administrator. The Administrator opens Match Strictness and Policy and wants the values that suit phone photos. |
| Built from | `stories.json` (US-TEN06-021); `Docs/change-requests/CR-FDAPI-0003-customer-testing-photo-limits-v0.1.md`; `Docs/releases/R133/sprints/S258/PRD.md` and `S259/PRD.md` |
| FRD | FR-021.9 |
| Sub-tasks | 2 (021-FE-01, 021-FE-02) |
| Acceptance criteria | 2 |
| Release and sprint | R133, S259 |
| Version | v0.1, 23 December 2026, added for release R133 |

## 2. Acceptance criteria and tests

Test case ids follow the code (`@tc` tags). Results: see `Docs/releases/R133/RELEASE.md`.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| TEN06-021-AC01 | AC-TEN-13-17 | Given an Administrator on the page, when they press "Fill in the values for photos from phones", then all nine fields take the phone values and nothing is sent to the server. | TC-TEN06-021-H01, TC-TEN06-021-J21, TC-TEN06-021-J30 | ST-TEN06-021-FE-01, ST-TEN06-021-FE-02 |
| TEN06-021-AC02 | AC-TEN-13-18 | Given the form filled by the preset, when the Administrator presses Cancel, then every field goes back to the values in force; when they write one reason and ask for approval, then the five photo-quality limits are asked for with that one reason. | TC-TEN06-021-H01, TC-TEN06-021-J30 | ST-TEN06-021-FE-01, ST-TEN06-021-FE-02 |

## 3. Sub-task cards

### ST-TEN06-021-FE-01 Preset constants and the fill and cancel behaviour of the hook

| Item | Value |
|---|---|
| Files | `frontend/src/features/policy/constants/policy.constants.ts`, `hooks/usePolicy.ts` |
| What to do | Preset constants and the fill and cancel behaviour of the hook |
| Test first | TC-TEN06-021-H01 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

### ST-TEN06-021-FE-02 Preset button on the page and its Playwright journey

| Item | Value |
|---|---|
| Files | `frontend/src/features/policy/components/MatchPolicyPage/MatchPolicyPage.tsx`, `frontend/tests/e2e/policy.spec.ts` |
| What to do | Preset button on the page and its Playwright journey |
| Test first | TC-TEN06-021-J21, TC-TEN06-021-J30 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first |
|---|---|---|
| 1 | ST-TEN06-021-FE-01 | TC-TEN06-021-H01 |
| 2 | ST-TEN06-021-FE-02 | TC-TEN06-021-J21, TC-TEN06-021-J30 |
