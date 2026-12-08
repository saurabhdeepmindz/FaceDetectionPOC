# PRD R1 / S01 - Security foundation, first bundle (EPIC-SEC-01)

Draft v0.1 - written by `/prd` (S28), 6 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: planned, nothing built.

## 1. Overview
Sprint S01 builds the first part of the platform security baseline (EPIC-SEC-01): who may call what (access guards and the public-route list), tenant scope, the request limits, the standard error body, security headers, audit and logging helpers, and the security test helpers. Every later module (LGN, PLT, TEN, API) stands on these classes, so they are built first.

The bundle is the **closure of slices A, D, E, F and G** of the LLD: every card in it has all its dependencies inside the bundle or the skeleton, so the sprint is self-contained. It has **99 cards, 136 points (Small = 1, Medium = 2), 24 stories, 5 dependency layers**.

## 2. Goals (acceptance criteria)
The acceptance criteria and test cases of each story are on its story page and in the sub-task page (section 2 and 6). The sprint is done when the S-series security cases of the stories below pass, the unit tests beside each class pass, the OWASP control check passes for the S01 classes, and the closing regression is green.

## 3. Stories in this sprint
| Story | Title | Cards in S01 | Points |
|---|---|---|---|
| US-SEC01-001 | Access control: guards on every route, public list and refuse when a check fails - v0.1 | 10 of 10 | 15 |
| US-SEC01-002 | Access control: tenant scope and record isolation - v0.1 | 10 of 10 | 12 |
| US-SEC01-003 | Access control: hidden buttons are refused on direct calls - v0.1 | 4 of 4 | 5 |
| US-SEC01-004 | Access control: a role change applies at once and is audited - v0.1 | 2 of 2 | 3 |
| US-SEC01-005 | Input handling: every field is checked by a request schema - v0.1 | 1 of 8 | 1 |
| US-SEC01-006 | Input handling: hostile text, line breaks and operating-system commands - v0.1 | 2 of 5 | 2 |
| US-SEC01-009 | Input handling: only allowed status changes - v0.1 | 1 of 6 | 1 |
| US-SEC01-010 | Input handling: repeat has no second effect; failed multi-step actions are undone - v0.1 | 1 of 8 | 2 |
| US-SEC01-011 | Input handling: size, page and rate limits - v0.1 | 1 of 8 | 2 |
| US-SEC01-013 | Session and credentials: secrets stored as salted hashes and tokens from a secure random source - v0.1 | 2 of 9 | 2 |
| US-SEC01-014 | Session and credentials: lock-out, password rules and password list - v0.1 | 2 of 12 | 2 |
| US-SEC01-015 | Session and credentials: session life, refresh rotation and cookies - v0.1 | 3 of 7 | 5 |
| US-SEC01-017 | Audit and logging: sensitive fields masked in replies and logs - v0.1 | 5 of 5 | 6 |
| US-SEC01-018 | Audit and logging: audit writer, events and tamper detection - v0.1 | 10 of 10 | 15 |
| US-SEC01-019 | Audit and logging: alerts, one log store and an incident plan - v0.1 | 6 of 6 | 8 |
| US-SEC01-020 | Configuration and delivery: encrypted transport and storage - v0.1 | 4 of 4 | 7 |
| US-SEC01-021 | Configuration and delivery: header set, cross-origin allow-list and no-store - v0.1 | 5 of 5 | 7 |
| US-SEC01-022 | Configuration and delivery: closed production profile, settings and container - v0.1 | 3 of 3 | 5 |
| US-SEC01-023 | Configuration and delivery: secrets scan, dependency audit, lock files and component list - v0.1 | 5 of 5 | 6 |
| US-SEC01-024 | Configuration and delivery: trusted build chain and checked model files - v0.1 | 6 of 6 | 8 |
| US-SEC01-025 | Configuration and delivery: threat notes for the risky flows - v0.1 | 1 of 1 | 1 |
| US-SEC01-026 | Error handling: one standard failure body - v0.1 | 6 of 6 | 8 |
| US-SEC01-027 | Error handling: outside calls time out, retry with back-off and stop on a breaker - v0.1 | 4 of 4 | 6 |
| US-SEC01-028 | Security test set run per release - v0.1 | 5 of 5 | 7 |

## 4. Architecture
LLD: `modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` (diagram in its section 3 and the class tables in 6.x). Sub-task pages: `modules/SEC/subtasks/EPIC-SEC-01-security-baseline/`. Pseudo-code (copied by this step): `source-code/backend` and `source-code/frontend`, same paths as in `modules/SEC/lld/EPIC-SEC-01/pseudo-code/`; the copy log is `docs/pseudo-copy-log.csv` in each repository.

## 5. Out of scope (S02, the remainder of EPIC-SEC-01)
71 cards, 97 points: slices B, C and H (the controls whose classes the check lists as not yet in this sprint: ListQueryModel, RequestLimitService, StatusTransitionPolicy, IdempotencyService, RateLimitService, AccountLockPolicy, PasswordPolicy, InvitationLinkService, SignInService, SessionCookieService, CommonPasswordPolicy, MfaService, ImageCheckService, JobNamesService and the rest of that group). They are planned as sprint S02, which closes release R1 (Suggested; the owner confirms at sprint planning).

## 6. Dependencies
- Foundation: skeleton files from the project-structure step exist in both repositories (kept as they are).
- Classes owned by other epics but named in S01 cards (for example PublicRoutePolicy, owned by EPIC-LGN-01, DR-04): built here as the platform class; the owning epic reuses it.
- No external service is needed. Tests use the test database and fixtures only.

## 7. Skeleton files to be replaced by /dev
The copy step never overwrites. These files already exist as empty skeletons (`@status skeleton`) and were left as they are; the pseudo-code version is in the LLD folder. **Decision (6 December 2026, owner):** `/dev` replaces each skeleton with the pseudo-code version (from the LLD folder) at the card's task, then builds it:
- libs/access/__init__.py (ST-SEC01-001-BE-07)
- libs/audit/__init__.py and libs/observability/__init__.py (ST-SEC01-018-BE-08)
- apps/admin_api/main.py and apps/recognition_api/main.py (ST-SEC01-026-BE-05)
Stories US-SEC01-023 and US-SEC01-025 have no pseudo-code files in the code folders (their cards are documents or scripts); their tasks are built from the sub-task page.

## 8. Tests carried forward
None. This is the first sprint: there are no earlier tests. Task 0 records an empty baseline and the tooling check.
