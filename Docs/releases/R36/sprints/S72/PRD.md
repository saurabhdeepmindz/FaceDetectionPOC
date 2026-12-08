# PRD R36 / S72 - Admin console: LGN01-009, LGN01-018

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Planned**.

## 1. Overview
7 sub-task cards of the admin epics (LGN, PLT, TEN) (10 points), 10 tasks in all (limit 10). The cards are in dependency order; a card never depends on a later sprint. Cards whose file was already built by EPIC-SEC-01 are not repeated.

## 2. Goals
The acceptance criteria and test cases of each story are on its story page and in the sub-task page (sections 2 and 6). The sprint is done when the unit tests of its cards and the S-series cases of its stories pass, S01 to the previous sprint stay green and the results are saved in `test-results/`.

## 3. Stories in this sprint
| Story | Title | Cards |
|---|---|---|
| US-LGN01-009 | Person registers the authenticator app and the first code signs them in (v0.1) | 1 |
| US-LGN01-018 | Invited person sets a password from the one-time link (v0.1) | 6 |

## 4. Architecture
LLDs: `docs/modules/<LGN|PLT|TEN>/lld/EPIC-<id>/LLD-EPIC-<id>-*-v0.1.md`. Sub-task pages: `docs/modules/<LGN|PLT|TEN>/subtasks/`. Pseudo-code is copied into `source-code/backend` by this cut where the file did not exist yet; files that exist are not overwritten.

## 5. Out of scope
Cards of other sprints; the device API epics (they continue after the admin console releases). Where a card needs a class of an unbuilt epic, a stand-in named in its LLD is used.

## 6. Tests carried forward
All tests of S01 to S71: backend 2431 passed, 3 expected xfail; PostgreSQL gate 23 passed; Vitest and Playwright counts as at the S24 closing (3 Playwright contract tests need a running console).
