# Sub-tasks US-API03-030 Live-person pass mark floor is a platform setting (0.45)

FaceDetectAPI (FDAPI) - R133 addendum, v0.1, 23 December 2026, added for release R133. Change request CR-FDAPI-0003.

## 1. Purpose and status

As an operator I want the lowest live-person pass mark a tenant may hold to be a platform setting, so that it can be tightened or loosened without a code change. This document breaks the story into sub-tasks. Each card names the file, what to do, the test written first and when it is done. Sub-task ids that appear in the code headers are kept.

| Item | Value |
|---|---|
| Story | US-API03-030 Live-person pass mark floor is a platform setting (0.45) |
| Epic | EPIC-API-03 Live-person check |
| Story type and size | BE, size Low |
| Actor and trigger | Operator (platform owner). A tenant's real faces score between 0.40 and 0.58 and the owner agrees a lower floor. |
| Built from | `stories.json` (US-API03-030); `Docs/change-requests/CR-FDAPI-0003-customer-testing-photo-limits-v0.1.md`; `Docs/releases/R133/sprints/S258/PRD.md` and `S259/PRD.md` |
| FRD | FR-017.12 |
| Sub-tasks | 2 (030-BE-01, 030-BE-02) |
| Acceptance criteria | 4 |
| Release and sprint | R133, S258, S259 |
| Version | v0.1, 23 December 2026, added for release R133 |

## 2. Acceptance criteria and tests

Test case ids follow the code (`@tc` tags). Results: see `Docs/releases/R133/RELEASE.md`.

| Story criterion | Epic criterion | Meaning (Given / When / Then) | Test cases | Made to pass by |
|---|---|---|---|---|
| AC-US-API03-030-01 | AC-API-03-21 | Given no setting, when the platform starts, then the floor is 45 hundredths (0.45). | TC-API03-030-P01 | ST-API03-030-BE-01 |
| AC-US-API03-030-02 | AC-API-03-22 | Given `FDAPI_POLICY_LIVENESS_FLOOR_PCT` set by the platform, when it starts, then the floor takes that value. | TC-API03-030-P02 | ST-API03-030-BE-01 |
| AC-US-API03-030-03 | AC-API-03-23 | Given a floor outside 30 to 58, when the platform starts, then the setting is refused. | TC-API03-030-S01 | ST-API03-030-BE-01 |
| AC-US-API03-030-04 | AC-API-03-24 | Given the catalogue and the policy save, when a pass mark is asked for, then 0.45 is accepted, anything below the floor is refused, the standard stays 0.58 and the highest is 0.95. | TC-API03-030-P03, TC-API03-030-P04 | ST-API03-030-BE-02 |

## 3. Sub-task cards

### ST-API03-030-BE-01 Floor setting read at start

| Item | Value |
|---|---|
| Files | `config/policy.py` |
| What to do | Floor setting read at start |
| Test first | TC-API03-030-P01, TC-API03-030-P02, TC-API03-030-S01 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

### ST-API03-030-BE-02 Catalogue entry and policy ranges use the floor

| Item | Value |
|---|---|
| Files | `libs/parameters/policies/parameter_catalogue_policy.py`, `libs/policy/policies/platform_limits_policy.py` |
| What to do | Catalogue entry and policy ranges use the floor |
| Test first | TC-API03-030-P03, TC-API03-030-P04 |
| Done when | the listed tests pass and the lint, type and structure checks are clean |

## 4. Work order (test first)

| Order | Sub-task | Tests to write first |
|---|---|---|
| 1 | ST-API03-030-BE-01 | TC-API03-030-P01, TC-API03-030-P02, TC-API03-030-S01 |
| 2 | ST-API03-030-BE-02 | TC-API03-030-P03, TC-API03-030-P04 |
