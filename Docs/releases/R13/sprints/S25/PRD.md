# PRD R13 / S25 - EPIC-SEC-01 security baseline: stories 005, 006, 010, 011, 014, 015

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Planned**.

## 1. Overview
8 sub-task cards of EPIC-SEC-01 (12 points), 10 tasks in all (limit 10). The cards are in dependency order; a card never depends on a later sprint. 

## 2. Goals
The acceptance criteria and test cases of each story are on its story page and in the sub-task page (sections 2 and 6). The sprint is done when the unit tests of its cards and the S-series cases of its stories pass, S01 to the previous sprint stay green and the results are saved in `test-results/`.

## 3. Stories in this sprint
| Story | Title | Cards | Points |
|---|---|---|---|
| US-SEC01-005 | Input handling: every field is checked by a request schema - v0.1 | 2 | 2 |
| US-SEC01-006 | Input handling: hostile text, line breaks and operating-system commands - v0.1 | 1 | 2 |
| US-SEC01-010 | Input handling: repeat has no second effect; failed multi-step actions are undone - v0.1 | 1 | 2 |
| US-SEC01-011 | Input handling: size, page and rate limits - v0.1 | 1 | 1 |
| US-SEC01-014 | Session and credentials: lock-out, password rules and password list - v0.1 | 2 | 4 |
| US-SEC01-015 | Session and credentials: session life, refresh rotation and cookies - v0.1 | 1 | 1 |

## 4. Architecture
LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 with the change list `LLD-CHANGE-LIST-R1-S01.md` (DR-18 and DR-20 bind). Sub-task pages: `modules/SEC/subtasks/EPIC-SEC-01-security-baseline/`. Pseudo-code is in `source-code/backend` and `source-code/frontend` (copied by `/prd`).

## 5. Out of scope
Cards of other sprints; the login screens (EPIC-LGN-01), platform and tenant admin (PLT, TEN) and the API epics.

## 6. Tests carried forward
All tests of S01 to S24: 929 passed, 2 expected xfail (owner actions), 275 security tests at the end of S14; every sprint after S14 raises that count.

