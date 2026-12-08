# Release R1 - Security foundation

Draft v0.1 - 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed.

## Scope
| Story | Title | Sub-tasks (cards) | Sprint |
|---|---|---|---|
| US-SEC01-001 | Access control: guards on every route, public list and refuse when a check fails - v0.1 | 10 | S01 |
| US-SEC01-002 | Access control: tenant scope and record isolation - v0.1 | 10 | S01 |
| US-SEC01-003 | Access control: hidden buttons are refused on direct calls - v0.1 | 4 | S01 |
| US-SEC01-004 | Access control: a role change applies at once and is audited - v0.1 | 2 | S01 |
| US-SEC01-005 | Input handling: every field is checked by a request schema - v0.1 | 1 | S01, S02 |
| US-SEC01-006 | Input handling: hostile text, line breaks and operating-system commands - v0.1 | 2 | S01, S02 |
| US-SEC01-007 | Input handling: text from users is shown as text on every screen - v0.1 | 4 | S02 |
| US-SEC01-008 | Input handling: images are checked by content and not stored - v0.1 | 5 | S02 |
| US-SEC01-009 | Input handling: only allowed status changes - v0.1 | 1 | S01, S02 |
| US-SEC01-010 | Input handling: repeat has no second effect; failed multi-step actions are undone - v0.1 | 1 | S01, S02 |
| US-SEC01-011 | Input handling: size, page and rate limits - v0.1 | 1 | S01, S02 |
| US-SEC01-012 | Input handling: background jobs accept plain data only - v0.1 | 3 | S02 |
| US-SEC01-013 | Session and credentials: secrets stored as salted hashes and tokens from a secure random source - v0.1 | 2 | S01, S02 |
| US-SEC01-014 | Session and credentials: lock-out, password rules and password list - v0.1 | 2 | S01, S02 |
| US-SEC01-015 | Session and credentials: session life, refresh rotation and cookies - v0.1 | 3 | S01, S02 |
| US-SEC01-016 | Session and credentials: sign-in rate limit with one message, and second factor - v0.1 | 9 | S02 |
| US-SEC01-017 | Audit and logging: sensitive fields masked in replies and logs - v0.1 | 5 | S01 |
| US-SEC01-018 | Audit and logging: audit writer, events and tamper detection - v0.1 | 10 | S01 |
| US-SEC01-019 | Audit and logging: alerts, one log store and an incident plan - v0.1 | 6 | S01 |
| US-SEC01-020 | Configuration and delivery: encrypted transport and storage - v0.1 | 4 | S01 |
| US-SEC01-021 | Configuration and delivery: header set, cross-origin allow-list and no-store - v0.1 | 5 | S01 |
| US-SEC01-022 | Configuration and delivery: closed production profile, settings and container - v0.1 | 3 | S01 |
| US-SEC01-023 | Configuration and delivery: secrets scan, dependency audit, lock files and component list - v0.1 | 5 | S01 |
| US-SEC01-024 | Configuration and delivery: trusted build chain and checked model files - v0.1 | 6 | S01 |
| US-SEC01-025 | Configuration and delivery: threat notes for the risky flows - v0.1 | 1 | S01 |
| US-SEC01-026 | Error handling: one standard failure body - v0.1 | 6 | S01 |
| US-SEC01-027 | Error handling: outside calls time out, retry with back-off and stop on a breaker - v0.1 | 4 | S01 |
| US-SEC01-028 | Security test set run per release - v0.1 | 5 | S01 |

Stories 005 to 016 also continue in S02 (their remaining cards); stories 007, 008, 012 and 016 are built only in S02. S02 has 71 cards, 97 points and closes the release.

## Sprints
| Sprint | Content | Cards | Points | Status |
|---|---|---|---|---|
| S01 | Slices A, D, E, F, G of EPIC-SEC-01 | 99 | 136 | Built and tested 6 Dec 2026 (929 passed, 2 expected xfail); closed |
| S02 | Remainder of EPIC-SEC-01, with 4 carry-in tasks from S01 and the release gate | 71 | 97 | Planned (PRD and TASKS written 6 Dec 2026; nothing built) |

Foundation: the platform classes of S01 are built; the PostgreSQL 16 run and the front-end project are carry-in tasks of S02 (A1 to A3).

## Client UAT
After S02. Not planned yet.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | (blank until the release closes) |
| Regression of S01 and S02 | (blank) |
| Security (S) cases | (blank) |
| Go / no-go | (blank) |
