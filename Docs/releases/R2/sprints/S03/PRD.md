# PRD R2 / S03 - EPIC-SEC-01 security baseline: stories 009, 011, 013, 014, 015

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Built**.

## 1. Overview
7 sub-task cards of EPIC-SEC-01 (9 points), 9 tasks in all (limit 10). The cards are in dependency order; a card never depends on a later sprint. 

## 2. Goals
The acceptance criteria and test cases of each story are on its story page and in the sub-task page (sections 2 and 6). The sprint is done when the unit tests of its cards and the S-series cases of its stories pass, S01 to the previous sprint stay green and the results are saved in `test-results/`.

## 3. Stories in this sprint
| Story | Title | Cards | Points |
|---|---|---|---|
| US-SEC01-009 | Input handling: only allowed status changes - v0.1 | 1 | 1 |
| US-SEC01-011 | Input handling: size, page and rate limits - v0.1 | 1 | 2 |
| US-SEC01-013 | Session and credentials: secrets stored as salted hashes and tokens from a secure random source - v0.1 | 1 | 1 |
| US-SEC01-014 | Session and credentials: lock-out, password rules and password list - v0.1 | 2 | 2 |
| US-SEC01-015 | Session and credentials: session life, refresh rotation and cookies - v0.1 | 2 | 3 |

## 4. Architecture
LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 with the change list `LLD-CHANGE-LIST-R1-S01.md` (DR-18 and DR-20 bind). Sub-task pages: `modules/SEC/subtasks/EPIC-SEC-01-security-baseline/`. Pseudo-code is in `source-code/backend` and `source-code/frontend` (copied by `/prd`).

## 5. Out of scope
Cards of other sprints; the login screens (EPIC-LGN-01), platform and tenant admin (PLT, TEN) and the API epics.

## 6. Tests carried forward
All tests of S01 to S02: 929 passed, 2 expected xfail (owner actions), 275 security tests at the end of S14; every sprint after S14 raises that count.

## 7. How it was built
Built on 6 December 2026 together with the other sprints S01 to S14 (three waves of work packets and the lead). The sprint was not run on its own; the results are in `releases/R1/test-results/2026-12-06_combined-build/` and the walkthrough is there too. Three differences from the plan are in `LLD-CHANGE-LIST-R1-S01.md`.

