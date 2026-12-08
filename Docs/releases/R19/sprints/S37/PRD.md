# PRD R19 / S37 - EPIC-API: API03-001, API03-006, API03-008, API03-010, API04-001

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Planned**.

## 1. Overview
8 sub-task cards of the API epics (12 points), 10 tasks in all (limit 10). The cards are in dependency order; a card never depends on a later sprint. Cards whose file was already built by EPIC-SEC-01 are not repeated.

## 2. Goals
The acceptance criteria and test cases of each story are on its story page and in the sub-task page (sections 2 and 6). The sprint is done when the unit tests of its cards and the S-series cases of its stories pass, S01 to the previous sprint stay green and the results are saved in `test-results/`.

## 3. Stories in this sprint
| Story | Title | Cards |
|---|---|---|
| US-API03-008 | Tenant Admin sees every live-person call and repeated spoof attempts in the log | 1 |
| US-API03-010 | Integrator developer gets clean validation of every field and image | 2 |
| US-API03-001 | Integrator developer asks only whether a real person is in front of the camera | 2 |
| US-API03-006 | Integrator developer asks for a single-use challenge before a capture | 1 |
| US-API04-001 | Gate rules: face size, one foreground face, centre zone and head angles | 2 |

## 4. Architecture
LLDs: `docs/modules/API/lld/EPIC-API-0n/LLD-EPIC-API-0n-*-v0.1.md`. Sub-task pages: `docs/modules/API/subtasks/`. Pseudo-code is copied into `source-code/backend` by this cut where the file did not exist yet; files that exist are not overwritten.

## 5. Out of scope
Cards of other sprints; the admin and tenant screens (LGN, PLT, TEN). Where a card needs a class of an unbuilt epic, a stand-in named in its LLD is used.

## 6. Tests carried forward
All tests of S01 to S36: 1804 passed, 0 skipped, 3 expected xfail (R13 closing), Vitest 120, Playwright 13 (3 contract tests that need a running console fail since S24).
