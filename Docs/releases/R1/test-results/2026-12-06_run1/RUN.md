# Test run R1-S01-RUN1 - EPIC-SEC-01 (security baseline), 6 December 2026

Run by `/test` (run-tests v1.1) on the S01 build. Plan: `TESTCASES-EPIC-SEC-01-v0.4` and `TRACE-EPIC-SEC-01-v0.4.csv` (87 cases).

## Environment and build
| Item | Value |
|---|---|
| Environment | Developer machine, test profile (`ENVIRONMENT=test`), Python 3.12.10, in-memory fakes and SQLite. **Not** the PostgreSQL 16 plus Redis test environment of the plan |
| Build | Sprint R1/S01 closing state of `source-code/backend` (not under git, so no commit id; 294 Python files, 929 tests) |
| PostgreSQL / Redis | Not started. The project compose file binds Redis to 6379, which another project's container on this machine already uses; that container was left untouched. PostgreSQL 5432 is free |
| API servers | Not running. Only `/health/live` and the middleware exist; no business route is built yet |
| Preflight script (`tests/preflight`) | Does not exist yet (the skill expects the project to write it) |
| Test data | `tests/data/seed_test_data.py` exists; the S01 tests build their own synthetic fixtures in memory, so nothing was seeded into a database |

`/test checkpoint: ENVIRONMENT CHECKED` (with the limits above), `RUN FINISHED`, `RESULTS APPLIED`, `DEFECTS FILED`.

## Result per layer
| Layer | Pass | Fail | Skipped | Not run |
|---|---|---|---|---|
| Security (`S`, 56 cases) | 38 | 0 | 2 | 16 |
| API (`P`, 31 cases) | 0 | 0 | 0 | 30 |
| Contract (`C`, 1 case) | 0 | 0 | 0 | 1 |
| **Total (87)** | **38** | **0** | **2** | **47** |

Whole test suite of the back end (all 931 tests, not only the plan cases): 929 passed, 2 xfailed, 0 failed. A repeat run of every test gave the same result for all of them (no flaky test).

- **Skipped (2):** `TC-SEC01-019-S03` (incident-plan walk-through not yet held) and `TC-SEC01-025-S01` review row (threat-note review not yet held). Owner: the project owner, who records a dated row with attendees; the test then passes.
- **Not run, security (16):** 5 belong to stories outside sprint S01 (S02); 11 belong to stories in S01 whose test card is in sprint S02 (`TC-SEC01-005-S01/S02`, `009-S01`, `010-S01`, `011-S01`, `013-S01`, `014-S01/S02/S03`, `015-S02`, `028-S03`).
- **Not run, API (30) and contract (1):** these cases call the running API. No API server or business route exists yet; the guards, the error body and the headers are proven at unit and test-client level by the security cases. `TC-SEC01-026-C01` (contract of the error body) waits for the first route.

## Defects raised
None: no case failed. Earlier S01 findings DEF-SEC-001 to 003 stay open (see `docs/defects/DEFECT-REGISTER.csv`). Nothing was fixed during this run.

## Gaps (criteria without an automated case that could run)
- Every S01 story has a `P01` case that needs a running API (30 cases): Not run, gap until the routes exist (EPIC-LGN-01 onward).
- No end-to-end (`E`) case belongs to EPIC-SEC-01; the front-end spec `standard-error.spec.ts` was not run (no Playwright).
- Real PostgreSQL behaviour (row-level security, REVOKE, retention trigger): not exercised (DEF-SEC-002).

## Go / no-go suggestion
- **For sprint S01 as a build: go** (no open S1 or S2 defect, no failed case, 38 of 40 runnable cases pass and the 2 skips are named owner actions).
- **For release R1: no-go yet.** The sprint S02 cases (16 security) are not built; 31 API cases cannot run before a server and routes exist; PostgreSQL, Redis and the front-end tooling are missing. This is expected at this stage, not a failure.

Files: `RESULTS-EPIC-SEC-01-R1-S01-RUN1.csv`, `junit/unit.xml`, `junit/security.xml`, `junit/repeat-all.xml`.
