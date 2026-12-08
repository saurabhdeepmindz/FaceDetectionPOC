# PRD R32 / S64 - Admin console: LGN01-021, PLT01-001, PLT01-002

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Planned**.

## 1. Overview
7 sub-task cards of the admin epics (LGN, PLT, TEN) (12 points), 10 tasks in all (limit 10). The cards are in dependency order; a card never depends on a later sprint. Cards whose file was already built by EPIC-SEC-01 are not repeated.

## 2. Goals
The acceptance criteria and test cases of each story are on its story page and in the sub-task page (sections 2 and 6). The sprint is done when the unit tests of its cards and the S-series cases of its stories pass, S01 to the previous sprint stay green and the results are saved in `test-results/`.

## 3. Stories in this sprint
| Story | Title | Cards |
|---|---|---|
| US-LGN01-021 | Signed-out administrator sees the Session ended page and returns to the same page (v0.1) | 1 |
| US-PLT01-001 | Platform administrator reads the tenant list with search and status filter (v0.1) | 5 |
| US-PLT01-002 | Platform administrator creates a tenant with limits and a first administrator (v0.1) | 1 |

## 4. Architecture
LLDs: `docs/modules/<LGN|PLT|TEN>/lld/EPIC-<id>/LLD-EPIC-<id>-*-v0.1.md`. Sub-task pages: `docs/modules/<LGN|PLT|TEN>/subtasks/`. Pseudo-code is copied into `source-code/backend` by this cut where the file did not exist yet; files that exist are not overwritten.

## 5. Out of scope
Cards of other sprints; the device API epics (they continue after the admin console releases). Where a card needs a class of an unbuilt epic, a stand-in named in its LLD is used.

## 6. Tests carried forward
All tests of S01 to S63: backend 2431 passed, 3 expected xfail; PostgreSQL gate 23 passed; Vitest and Playwright counts as at the S24 closing (3 Playwright contract tests need a running console).
