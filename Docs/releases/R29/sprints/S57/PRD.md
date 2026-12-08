# PRD R29 / S57 - Admin console: LGN01-002, LGN01-003, LGN01-004, LGN01-005, LGN01-006

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Planned**.

## 1. Overview
7 sub-task cards of the admin epics (LGN, PLT, TEN) (14 points), 9 tasks in all (limit 10). The cards are in dependency order; a card never depends on a later sprint. Cards whose file was already built by EPIC-SEC-01 are not repeated.

## 2. Goals
The acceptance criteria and test cases of each story are on its story page and in the sub-task page (sections 2 and 6). The sprint is done when the unit tests of its cards and the S-series cases of its stories pass, S01 to the previous sprint stay green and the results are saved in `test-results/`.

## 3. Stories in this sprint
| Story | Title | Cards |
|---|---|---|
| US-LGN01-002 | Administrator's six-digit code is checked and the session is issued (step 2) (v0.1) | 3 |
| US-LGN01-003 | Account is locked after five wrong attempts and unlocked only by an administrator (v0.1) | 1 |
| US-LGN01-004 | Session is refreshed, ended after idle time and ended at sign-out (v0.1) | 1 |
| US-LGN01-005 | Platform owner changes the lock limit and the idle limit without a code change (v0.1) | 1 |
| US-LGN01-006 | Sign-in, lock, reset and registration events are recorded and failed sign-ins raise an alert (v0.1) | 1 |

## 4. Architecture
LLDs: `docs/modules/<LGN|PLT|TEN>/lld/EPIC-<id>/LLD-EPIC-<id>-*-v0.1.md`. Sub-task pages: `docs/modules/<LGN|PLT|TEN>/subtasks/`. Pseudo-code is copied into `source-code/backend` by this cut where the file did not exist yet; files that exist are not overwritten.

## 5. Out of scope
Cards of other sprints; the device API epics (they continue after the admin console releases). Where a card needs a class of an unbuilt epic, a stand-in named in its LLD is used.

## 6. Tests carried forward
All tests of S01 to S56: backend 2431 passed, 3 expected xfail; PostgreSQL gate 23 passed; Vitest and Playwright counts as at the S24 closing (3 Playwright contract tests need a running console).
