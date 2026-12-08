# Roadmap R14 onward - the API epics (EPIC-API-01 to 09)

Written 7 December 2026 by the planner kept with the S26 papers. Version 0.1, for the owner's review. R14 is cut in full (`releases/R14/`); the rest is the planned order, re-cut when you change a priority. Dates are not given: they are filled at sprint planning.

## Why the API epics were not planned before
R1 to R13 were cut from EPIC-SEC-01 only. `/prd` cuts one epic at a time and the security epic went first, because every other epic reuses its classes (the hand-over contracts in `releases/planned/STANDBY-DEP-*.md`). The cut of the API epics was never asked for and I did not propose it when the security cut was finished: that was a gap in the plan, not a decision. The standby papers in `releases/planned/` only cover the hand-overs once modules are built.

## Size
| Epic | Name | Cards | Already built by EPIC-SEC-01 | To do |
|---|---|---|---|---|
| EPIC-API-01 | Enrolment API | 89 | 13 | 76 |
| EPIC-API-02 | Recognition API | 69 | 6 | 63 |
| EPIC-API-03 | Live-person check | 72 | 1 | 71 |
| EPIC-API-04 | Presence gate | 46 | 1 | 45 |
| EPIC-API-05 | REST contract and terminal link | 71 | 11 | 60 |
| EPIC-API-06 | Operations and reports | 70 | 7 | 63 |
| EPIC-API-07 | Privacy and data protection | 72 | 3 | 69 |
| EPIC-API-08 | Deployment and tenancy | 100 | 6 | 94 |
| EPIC-API-09 | NFR and acceptance | 85 | 5 | 80 |
| Total | | 674 | 53 | 621 |

At one card a task and 10 tasks a sprint (8 cards in the first sprint of a release, 7 in the second: the baseline, the closing run and the release gate are tasks too), the 9 API epics are **83 sprints and 42 releases (R14 to R55)**. That is much larger than the security cut and it is the honest size at this grain. 404 of the cards are rated Small; bundling the small cards of one story into one task would cut the count a lot, but that changes the 10-tasks-a-sprint rule, so it is your decision.

## When each device endpoint works (all cards it needs, counted from the order below)
| Endpoint | Story | Cards in its chain | Complete in |
|---|---|---|---|
| `POST /v1/faces/enroll` | US-API01-001 | 22 | S29 (R15) |
| `POST /v1/faces/verify` | US-API02-001 | 28 | S32 (R16) |
| `POST /v1/faces/identify` | US-API02-003 | 23 | S32 (R16) |
| `POST /v1/faces/liveness` | US-API03-001 | 36 | S37 (R19) |
| `POST /v1/sessions/challenge` | US-API03-006 | 7 | S37 (R19) |
| `POST /v1/faces/inspect-frame` | US-API04-005 | 26 | S41 (R21) |

Order used: the six endpoints first, in the order of the table (enrol, verify, identify, liveness, challenge, inspect-frame), each with everything it depends on; then the remaining cards by epic. Cards whose work an earlier sprint of EPIC-SEC-01 already built (53 cards, for example the idempotency dependency and the image schema) are left out.

## Releases
| Release | Sprints | Cards | Epics (cards) |
|---|---|---|---|
| R14 | S27, S28 | 15 | API-01 (15) |
| R15 | S29, S30 | 15 | API-02 (8), API-01 (7) |
| R16 | S31, S32 | 15 | API-02 (14), API-03 (1) |
| R17 | S33, S34 | 15 | API-03 (15) |
| R18 | S35, S36 | 15 | API-03 (15) |
| R19 | S37, S38 | 15 | API-04 (9), API-03 (6) |
| R20 | S39, S40 | 15 | API-04 (15) |
| R21 | S41, S42 | 15 | API-01 (13), API-04 (2) |
| R22 | S43, S44 | 15 | API-01 (15) |
| R23 | S45, S46 | 15 | API-01 (15) |
| R24 | S47, S48 | 15 | API-01 (11), API-02 (4) |
| R25 | S49, S50 | 15 | API-02 (15) |
| R26 | S51, S52 | 15 | API-02 (15) |
| R27 | S53, S54 | 15 | API-03 (8), API-02 (7) |
| R28 | S55, S56 | 15 | API-03 (15) |
| R29 | S57, S58 | 15 | API-03 (11), API-04 (4) |
| R30 | S59, S60 | 15 | API-04 (15) |
| R31 | S61, S62 | 15 | API-05 (15) |
| R32 | S63, S64 | 15 | API-05 (15) |
| R33 | S65, S66 | 15 | API-05 (15) |
| R34 | S67, S68 | 15 | API-05 (15) |
| R35 | S69, S70 | 15 | API-06 (15) |
| R36 | S71, S72 | 15 | API-06 (15) |
| R37 | S73, S74 | 15 | API-06 (15) |
| R38 | S75, S76 | 15 | API-06 (15) |
| R39 | S77, S78 | 15 | API-07 (12), API-06 (3) |
| R40 | S79, S80 | 15 | API-07 (15) |
| R41 | S81, S82 | 15 | API-07 (15) |
| R42 | S83, S84 | 15 | API-07 (15) |
| R43 | S85, S86 | 15 | API-07 (12), API-08 (3) |
| R44 | S87, S88 | 15 | API-08 (15) |
| R45 | S89, S90 | 15 | API-08 (15) |
| R46 | S91, S92 | 15 | API-08 (15) |
| R47 | S93, S94 | 15 | API-08 (15) |
| R48 | S95, S96 | 15 | API-08 (15) |
| R49 | S97, S98 | 15 | API-08 (15) |
| R50 | S99, S100 | 15 | API-09 (14), API-08 (1) |
| R51 | S101, S102 | 15 | API-09 (15) |
| R52 | S103, S104 | 15 | API-09 (15) |
| R53 | S105, S106 | 15 | API-09 (15) |
| R54 | S107, S108 | 15 | API-09 (15) |
| R55 | S109 | 6 | API-09 (6) |

The card-by-card list is `ROADMAP-API-CARDS.csv`.

## Cards that need each other
13 groups of cards name each other as a dependency (for example a route and its folder door). They are placed in the same or adjacent sprints, lowest card number first, and the later one is built against the earlier one; the groups are: ST-API01-002-BE-06, ST-API01-002-BE-12; ST-API02-001-BE-07, ST-API02-002-BE-01, ST-API02-003-BE-04; ST-API03-001-BE-06, ST-API03-008-BE-01; ST-API03-006-BE-02, ST-API03-006-BE-08; ST-API04-005-BE-01, ST-API04-005-BE-02; ST-API05-001-BE-01, ST-API05-001-BE-02, ST-API05-001-BE-05, ST-API05-001-BE-06; ST-API05-003-BE-01, ST-API05-003-BE-02; ST-API05-012-BE-01, ST-API05-012-BE-02; ST-API05-013-BE-03, ST-API05-013-BE-04, ST-API05-013-BE-08, ST-API05-013-BE-11, ST-API05-013-BE-12, ST-API05-013-BE-13, ST-API05-013-BE-16, ST-API05-013-BE-17; ST-API06-002-BE-02, ST-API06-002-BE-03; ST-API06-005-BE-02, ST-API06-005-BE-03; ST-API06-006-BE-05, ST-API06-006-BE-06, ST-API06-006-BE-09, ST-API06-006-BE-10; ST-API06-009-BE-01, ST-API06-009-BE-02, ST-API06-009-BE-05, ST-API06-009-BE-06.

## Pseudo-code
Every API epic has its pseudo-code under `docs/modules/API/lld/EPIC-API-0n/pseudo-code/` (45 to 77 files each). This cut copied the files of S27 and S28 into `source-code/backend` where the target did not exist (0 copied, 15 already there and left alone). Later sprints are copied when they are cut.

## Epics pending to be written
**EPIC-PLT-05 Decision parameters as settings** (raised 7 Dec 2026; see `BACKLOG-EPIC-PLT-05-decision-parameters.md`; HLD v0.10 Appendix E lists the values). Besides it, none: all 25 epics of the set (LGN 1, PLT 4, TEN 10, API 9, SEC 1) have stories, sub-task pages, an LLD and pseudo-code. What is pending is the build: SEC is built; LGN, PLT, TEN and API are not.
