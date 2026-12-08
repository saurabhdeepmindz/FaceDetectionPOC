# Module checklist - FaceDetectAPI (FDAPI) (v0.1)

Version 0.1 | 6 December 2026 | made with plan-module-completion v1.3. A living file: archive the old copy, then edit in place after every release gate.

[TOC]

## 1. How this works

A module is complete only when the modules it hands work to or takes work from are built and the hand-overs are tested. The Suggested build order is SEC, LGN, PLT, TEN, API: platform classes first, then sign-in (nothing opens without it), then tenants, then keys and tenant data, then the device API that reads them. The owner and the sprint plan (`prd-from-lld`) decide the real order; the order changes the dates, not the rows.

Every row is Mapped: the epics, stories, LLDs, sub-tasks and test cases exist; nothing is built.

## 2. Modules

| Code | Module | State | Built | Completion tested | Complete | Open re-tests | Open S1/S2 | Coming soon lines |
|---|---|---|---|---|---|---|---|---|
| SEC | Platform security (28 stories in 1 epics) | Mapped | - | - | - | none | 0 | 0 open (none registered yet) |
| LGN | Administrator sign-in (23 stories in 1 epics) | Mapped | - | - | - | none | 0 | 0 open (none registered yet) |
| PLT | Platform administration (56 stories in 4 epics) | Mapped | - | - | - | none | 0 | 0 open (none registered yet) |
| TEN | Tenant administration (132 stories in 10 epics) | Mapped | - | - | - | none | 0 | 0 open (none registered yet) |
| API | Device and integration interface (128 stories in 9 epics) | Mapped | - | - | - | none | 0 | 0 open (none registered yet) |

## 3. Dependencies

| ID | Needs | Gives | Hand-overs | IT journeys | Standby sprint | Status |
|---|---|---|---|---|---|---|
| DEP-01 | PLT | LGN | C-LGN01-06 | IT-LGN-PLT: W13 TC-LGN01-022-E03, W14 TC-PLT02-011-E04 | STANDBY-DEP-01-LGN-PLT.md | waiting |
| DEP-02 | TEN | LGN | C-LGN01-06 | IT-LGN-TEN: W13 TC-LGN01-022-E03, W16 TC-TEN09-008-E03 | STANDBY-DEP-02-LGN-TEN.md | waiting |
| DEP-03 | TEN | PLT | C-PLT03-01, C-TEN08-01 | IT-PLT-TEN: IBW1 TC-PLT01-013-E04, IBW4 TC-PLT01-012-E05, W2 TC-PLT01-012-E04 | STANDBY-DEP-03-PLT-TEN.md | waiting |
| DEP-04 | API | TEN | C-API05-07, C-API05-08, C-API07-02, C-TEN02-04, C-TEN05-05, C-TEN06-05 ... | IT-TEN-API: IBW2 TC-API02-015-E05, IBW3 TC-API05-014-E03, W3 TC-TEN04-012-E03, W4 TC-TEN03-011-E03, W10 TC-TEN07-014-E04, W11 TC-TEN06-013-E04 | STANDBY-DEP-04-TEN-API.md | waiting |
| DEP-05 | API | PLT | tenant status and limits read by every device call (stories US-PLT01-012, US-PLT02-005 to 007) | IT-PLT-API: W2 TC-PLT01-012-E04, W14 TC-PLT02-011-E04, IBW1 TC-PLT01-013-E04, IBW4 TC-PLT01-012-E05 | STANDBY-DEP-05-PLT-API.md | waiting |
| DEP-06 | LGN | SEC | platform classes of EPIC-SEC-01 (Reuse rows of table 7a) | S23 security cases of both modules and the route sweep (TC-SEC01-028-S03) | STANDBY-DEP-06-SEC-LGN.md | waiting |
| DEP-07 | PLT | SEC | platform classes of EPIC-SEC-01 (Reuse rows of table 7a) | S23 security cases of both modules and the route sweep (TC-SEC01-028-S03) | STANDBY-DEP-07-SEC-PLT.md | waiting |
| DEP-08 | TEN | SEC | C-SEC01-01 | S23 security cases of both modules and the route sweep (TC-SEC01-028-S03) | STANDBY-DEP-08-SEC-TEN.md | waiting |
| DEP-09 | API | SEC | platform classes of EPIC-SEC-01 (Reuse rows of table 7a) | S23 security cases of both modules and the route sweep (TC-SEC01-028-S03) | STANDBY-DEP-09-SEC-API.md | waiting |

## 4. Regression releases

| ID | After module | Scope | Standby file | Status |
|---|---|---|---|---|
| REG-01 | LGN | whole suites of SEC | STANDBY-REG-01.md | standby |
| REG-02 | PLT | whole suites of SEC, LGN | STANDBY-REG-02.md | standby |
| REG-03 | TEN | whole suites of SEC, LGN, PLT | STANDBY-REG-03.md | standby |
| REG-04 | API | whole suites of SEC, LGN, PLT, TEN | STANDBY-REG-04.md | standby |

## 5. Standby files

Written now in `docs/releases/planned/`: 9 dependency files, 5 module completion files (`STANDBY-MCT-<module>.md`), 4 regression files and `STANDBY-FINAL.md`. They are plans: no release or sprint number is given until `/prd` makes it.

## 6. Open points for the owner

- Suggested build order (section 1).
- `IT-<from>-<to>` is the group of S22 journeys named in the IT column; they are not separate new journeys.
- Defect register: `docs/defects/DEFECT-REGISTER.csv` exists with its header only.

