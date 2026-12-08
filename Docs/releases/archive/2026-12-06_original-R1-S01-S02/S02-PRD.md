# PRD R1 / S02 - Security foundation, remainder (EPIC-SEC-01)

Draft v0.1 - 6 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: planned, nothing built. This is the second sprint of release R1 and it closes the release.

## 1. Overview
Sprint S02 builds the rest of the platform security baseline (EPIC-SEC-01): list and image input checks, safe text and links, status-change rules, repeat protection and rollback, size and rate limits, secret storage, lock-out and password rules, reset links, sessions and cookies, and sign-in with a second factor. It stands on the S01 classes (built and tested: 929 tests pass).

It has **71 cards, 97 points (Small = 1, Medium = 2), 12 stories, 7 dependency layers**. Four carry-in tasks (A1 to A4) come from the S01 closing report: the front-end project, a PostgreSQL 16 run, the build tools and lock files, and the two owner rows. The sprint ends with the closing regression, the defect reports and the **release gate of R1**.

## 2. Goals (acceptance criteria)
The acceptance criteria and test cases of each story are on the story page and in the sub-task page (sections 2 and 6). The sprint is done when the S-series security cases of the stories below pass, the unit tests beside each class pass, the OWASP control check passes for every class of EPIC-SEC-01, S01 stays green and the release gate of R1 is written.

## 3. Stories in this sprint
| Story | Title | Cards in S02 | Points |
|---|---|---|---|
| US-SEC01-005 | Input handling: every field is checked by a request schema - v0.1 | 7 of 8 | 8 |
| US-SEC01-006 | Input handling: hostile text, line breaks and operating-system commands - v0.1 | 3 of 5 | 5 |
| US-SEC01-007 | Input handling: text from users is shown as text on every screen - v0.1 | 4 of 4 | 5 |
| US-SEC01-008 | Input handling: images are checked by content and not stored - v0.1 | 5 of 5 | 6 |
| US-SEC01-009 | Input handling: only allowed status changes - v0.1 | 5 of 6 | 5 |
| US-SEC01-010 | Input handling: repeat has no second effect; failed multi-step actions are undone - v0.1 | 7 of 8 | 11 |
| US-SEC01-011 | Input handling: size, page and rate limits - v0.1 | 7 of 8 | 9 |
| US-SEC01-012 | Input handling: background jobs accept plain data only - v0.1 | 3 of 3 | 4 |
| US-SEC01-013 | Session and credentials: secrets stored as salted hashes and tokens from a secure random source - v0.1 | 7 of 9 | 10 |
| US-SEC01-014 | Session and credentials: lock-out, password rules and password list - v0.1 | 10 of 12 | 16 |
| US-SEC01-015 | Session and credentials: session life, refresh rotation and cookies - v0.1 | 4 of 7 | 5 |
| US-SEC01-016 | Session and credentials: sign-in rate limit with one message, and second factor - v0.1 | 9 of 9 | 13 |

Stories built only in S02: US-SEC01-007, US-SEC01-008, US-SEC01-012, US-SEC01-016.

## 4. Architecture
LLD: `modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` with the change list `LLD-CHANGE-LIST-R1-S01.md` (13 differences found in S01; the LLD is updated to v0.2 by the owner decision, and the decisions DR-18 (row MAC plus daily seal) and DR-20 bind this sprint). Sub-task pages: `modules/SEC/subtasks/EPIC-SEC-01-security-baseline/`. Pseudo-code was copied by this step (new files only; existing S01 files were never overwritten): `source-code/backend` and `source-code/frontend`.

## 5. Out of scope
Everything outside EPIC-SEC-01: the login screens (EPIC-LGN-01), platform and tenant admin (PLT, TEN) and the API epics. The first screen and the HF stylesheet port (`check-hf-fidelity`) belong to the first sprint of the next release.

## 6. Dependencies
- S01 classes: exceptions, Principal and scope, PublicRoutePolicy, token and clock services, cache port, repositories, audit writer, SecuritySettings, test kit and `create_app` in both apps.
- Open owner decisions that touch this sprint: the LLD v0.2 review (change list), the role `fdapi_platform` for sign-in under RLS (DEF-SEC-001) and a container runtime for PostgreSQL 16 (Task A2).
- The front-end cards need Task A1 first. Without it they stay unrun and are reported.
- No external service is needed. Tests use the test database, fakes and fixtures only.

## 7. Held for review (not copied)
The copy step never overwrites. Existing files that differ from the pseudo-code (built in S01, so they are expected to differ) were left as they are. Two empty `.gitkeep` files in `apps/*/schemas` were removed because the folders now hold files (structure rule G5).

## 8. Tests carried forward
| Earlier sprint | Stories | Where they run | Must stay green |
|---|---|---|---|
| S01 | 24 stories of EPIC-SEC-01 | `backend/` pytest (`libs apps tests`), `tests/security` | 929 passed, 2 expected xfail (owner actions, may turn into passes), 275 security tests |
| S01 | front end | `security-headers.ts` and `standard-error.spec.ts` | run for the first time in Task A1 |

## 9. Known open defects entering the sprint
DEF-SEC-001 (S3), DEF-SEC-002 (S3), DEF-SEC-003 (S4): planned in Tasks A2 and A3. S1 and S2 cannot be carried past the release gate.
