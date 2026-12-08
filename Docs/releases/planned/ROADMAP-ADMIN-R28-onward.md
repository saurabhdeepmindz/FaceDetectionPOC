# Roadmap R28 onward - the admin application (EPIC-LGN-01, EPIC-PLT-01 to 04, EPIC-TEN-01 to 10)

Written 7 December 2026. Version 0.1, for the owner's review. R28 (sprints S55 and S56) is cut in full; the rest is the planned order, re-cut when you change a priority. Dates are not guessed.

## What this plan is
The master to-do puts the admin application (item 2) before the remaining device API epics. The 15 admin epics already have stories, sub-task pages, LLDs, pseudo-code and test cases. They were never planned into sprints; this roadmap does it with the same rules as the API roadmap (at most 10 tasks a sprint, 2 sprints a release, baseline, closing run and release gate are tasks).

## Size
| Epic | Name | Cards | Already built by EPIC-SEC-01 | To do |
|---|---|---|---|---|
| EPIC-LGN-01 | Administrator sign in and recovery | 182 | 78 | 104 |
| EPIC-PLT-01 | Tenant onboarding and lifecycle | 107 | 10 | 97 |
| EPIC-PLT-02 | Tenant limits and features | 87 | 4 | 83 |
| EPIC-PLT-03 | Platform overview and usage | 74 | 4 | 70 |
| EPIC-PLT-04 | Platform administrators | 68 | 5 | 63 |
| EPIC-TEN-01 | Tenant dashboard | 87 | 2 | 85 |
| EPIC-TEN-02 | Employee list | 70 | 8 | 62 |
| EPIC-TEN-03 | Employee photo upload | 75 | 11 | 64 |
| EPIC-TEN-04 | Sites and groups | 73 | 2 | 71 |
| EPIC-TEN-05 | Api keys | 84 | 16 | 68 |
| EPIC-TEN-06 | Match strictness and policy | 53 | 2 | 51 |
| EPIC-TEN-07 | Audit log | 72 | 4 | 68 |
| EPIC-TEN-08 | Tenant usage | 61 | 3 | 58 |
| EPIC-TEN-09 | Tenant users and roles | 102 | 7 | 95 |
| EPIC-TEN-10 | Accuracy and speed dashboard | 118 | 4 | 114 |
| Total | | 1313 | 160 | 1153 |

Of the cards to do, 654 are server cards, 413 are screen cards and 86 are integration cards.

**At one card a task, the admin application is 154 sprints and 77 releases.** With the API epics still to come (42 releases) that is about 124 releases in all. If small cards were bundled three to a task (an owner decision, master to-do item 7), the admin application would be about 26 releases. This is the largest planning decision pending.

## When each flow works (all cards it needs, counted from the order below)
| Flow | Cards in its chain | Complete in |
|---|---|---|
| Sign in with password and six-digit code, session, sign-out | 24 | S64 (R32) |
| Platform administrator creates a tenant; first administrator is invited and sets up the account | 75 | S74 (R37) |
| Tenant administrator creates and revokes API keys | 45 | S80 (R40) |
| Tenant administrator reads and edits the employee list and uploads photos | 103 | S93 (R47) |

Order used: the four flows in the table first, each with everything it depends on; then the remaining cards by epic in this order: TEN-04, TEN-06, PLT-01, LGN-01, TEN-02, TEN-09, TEN-01, TEN-07, TEN-08, PLT-02, PLT-03, PLT-04, TEN-10, TEN-05, TEN-03.

## Releases
| Release | Sprints | Cards | Epics (cards) |
|---|---|---|---|
| R31 | S61, S62 | 15 | LGN-01 (15) |
| R32 | S63, S64 | 15 | LGN-01 (9), PLT-01 (6) |
| R33 | S65, S66 | 15 | PLT-01 (15) |
| R34 | S67, S68 | 15 | PLT-01 (15) |
| R35 | S69, S70 | 15 | LGN-01 (13), PLT-01 (2) |
| R36 | S71, S72 | 15 | LGN-01 (15) |
| R37 | S73, S74 | 15 | LGN-01 (9), TEN-05 (6) |
| R38 | S75, S76 | 15 | TEN-05 (15) |
| R39 | S77, S78 | 15 | TEN-05 (15) |
| R40 | S79, S80 | 15 | TEN-05 (9), TEN-02 (6) |
| R41 | S81, S82 | 15 | TEN-02 (15) |
| R42 | S83, S84 | 15 | TEN-02 (15) |
| R43 | S85, S86 | 15 | TEN-03 (12), TEN-02 (3) |
| R44 | S87, S88 | 15 | TEN-03 (15) |
| R45 | S89, S90 | 15 | TEN-03 (15) |
| R46 | S91, S92 | 15 | TEN-03 (15) |
| R47 | S93, S94 | 15 | TEN-04 (8), TEN-03 (7) |
| R48 | S95, S96 | 15 | TEN-04 (15) |
| R49 | S97, S98 | 15 | TEN-04 (15) |
| R50 | S99, S100 | 15 | TEN-04 (15) |
| R51 | S101, S102 | 15 | TEN-04 (15) |
| R52 | S103, S104 | 15 | TEN-06 (12), TEN-04 (3) |
| R53 | S105, S106 | 15 | TEN-06 (15) |
| R54 | S107, S108 | 15 | TEN-06 (15) |
| R55 | S109, S110 | 15 | TEN-06 (9), PLT-01 (6) |
| R56 | S111, S112 | 15 | PLT-01 (15) |
| R57 | S113, S114 | 15 | PLT-01 (15) |
| R58 | S115, S116 | 15 | PLT-01 (15) |
| R59 | S117, S118 | 15 | PLT-01 (8), LGN-01 (7) |
| R60 | S119, S120 | 15 | LGN-01 (15) |
| R61 | S121, S122 | 15 | LGN-01 (15) |
| R62 | S123, S124 | 15 | TEN-02 (9), LGN-01 (6) |
| R63 | S125, S126 | 15 | TEN-02 (14), TEN-09 (1) |
| R64 | S127, S128 | 15 | TEN-09 (15) |
| R65 | S129, S130 | 15 | TEN-09 (15) |
| R66 | S131, S132 | 15 | TEN-09 (15) |
| R67 | S133, S134 | 15 | TEN-09 (15) |
| R68 | S135, S136 | 15 | TEN-09 (15) |
| R69 | S137, S138 | 15 | TEN-09 (15) |
| R70 | S139, S140 | 15 | TEN-01 (11), TEN-09 (4) |
| R71 | S141, S142 | 15 | TEN-01 (15) |
| R72 | S143, S144 | 15 | TEN-01 (15) |
| R73 | S145, S146 | 15 | TEN-01 (15) |
| R74 | S147, S148 | 15 | TEN-01 (15) |
| R75 | S149, S150 | 15 | TEN-01 (14), TEN-07 (1) |
| R76 | S151, S152 | 15 | TEN-07 (15) |
| R77 | S153, S154 | 15 | TEN-07 (15) |
| R78 | S155, S156 | 15 | TEN-07 (15) |
| R79 | S157, S158 | 15 | TEN-07 (15) |
| R80 | S159, S160 | 15 | TEN-08 (8), TEN-07 (7) |
| R81 | S161, S162 | 15 | TEN-08 (15) |
| R82 | S163, S164 | 15 | TEN-08 (15) |
| R83 | S165, S166 | 15 | TEN-08 (15) |
| R84 | S167, S168 | 15 | PLT-02 (10), TEN-08 (5) |
| R85 | S169, S170 | 15 | PLT-02 (15) |
| R86 | S171, S172 | 15 | PLT-02 (15) |
| R87 | S173, S174 | 15 | PLT-02 (15) |
| R88 | S175, S176 | 15 | PLT-02 (15) |
| R89 | S177, S178 | 15 | PLT-02 (13), PLT-03 (2) |
| R90 | S179, S180 | 15 | PLT-03 (15) |
| R91 | S181, S182 | 15 | PLT-03 (15) |
| R92 | S183, S184 | 15 | PLT-03 (15) |
| R93 | S185, S186 | 15 | PLT-03 (15) |
| R94 | S187, S188 | 15 | PLT-03 (8), PLT-04 (7) |
| R95 | S189, S190 | 15 | PLT-04 (15) |
| R96 | S191, S192 | 15 | PLT-04 (15) |
| R97 | S193, S194 | 15 | PLT-04 (15) |
| R98 | S195, S196 | 15 | PLT-04 (11), TEN-10 (4) |
| R99 | S197, S198 | 15 | TEN-10 (15) |
| R100 | S199, S200 | 15 | TEN-10 (15) |
| R101 | S201, S202 | 15 | TEN-10 (15) |
| R102 | S203, S204 | 15 | TEN-10 (15) |
| R103 | S205, S206 | 15 | TEN-10 (15) |
| R104 | S207, S208 | 15 | TEN-10 (15) |
| R105 | S209, S210 | 15 | TEN-10 (15) |
| R106 | S211, S212 | 15 | TEN-05 (10), TEN-10 (5) |
| R107 | S213, S214 | 13 | TEN-05 (13) |

The card-by-card list is `ROADMAP-ADMIN-CARDS.csv`.

## Numbering
Admin releases take R28 onward. The device API roadmap (`ROADMAP-API-R14-onward.md`) numbered its next releases from R28; those rows move to follow the admin releases when you confirm this order.

## Cards that need each other
34 groups of cards name each other as a dependency (a route and its folder door, a screen and its test). They are placed in the same or adjacent sprints, lowest card number first.

## Screens need a running console
The screen cards (FE) need the Next.js console in `source-code/frontend` and the admin API routes in `apps/admin_api` (today only empty route files). The API side of each flow is built first in this order, then its screens, then the end-to-end test.
