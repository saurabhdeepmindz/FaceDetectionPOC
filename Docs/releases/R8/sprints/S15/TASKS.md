# Tasks R8 / S15 - Carry-in from the first build: front-end project, PostgreSQL 16 run, build tools, owner rows

Version 0.2 - re-cut 6 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLD: `docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md` v0.1 and the change list `LLD-CHANGE-LIST-R1-S01.md`. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S14 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Result (6 Dec 2026): 929 passed, 2 xfailed, 0 failed (same as the combined build). `test-results/regression/2026-12-06_baseline/`. Finding: the pseudo-code of later sprints is already copied into the tree and made the whole-repo run red (66 failures); `backend/conftest.py` now skips test files whose header says `@status pseudo` until their sprint starts.


- [x] Task 2: Front-end project set-up: `package.json`, TypeScript, Vitest, Playwright, ESLint and the structure check in `frontend/` (P0)  [DEF-SEC-003]
  - Why: S01 could run only a node shim for `security-headers.ts`; `standard-error.spec.ts` and the e2e specs were never run, and 9 front-end cards of later sprints need a real runner.
  - Acceptance: `npm test` (Vitest) and `npx playwright test` run; the S01 front-end tests run and pass or are reported; tool versions are saved in the baseline folder.
  - Result (6 Dec 2026): package.json, tsconfig, Vitest, Playwright 1.x (chromium installed) set up in `frontend/`; `npm test` runs the ready unit tests: 14 passed (security-headers); `npm run lint:structure` PASS (6 stray `.gitkeep` removed). Playwright runs; `standard-error.spec.ts` has 3 cases that FAIL because there is no screen client yet (it needs a screen that calls the API); they stay failing until the first screen sprint and are not counted as a regression. ESLint is not installed (its ajv version broke the SBOM list); add with its config in the first screen sprint. `test-results/frontend/`.

- [ ] Task 3: PostgreSQL 16 test run of the S01 data code (prevention action PA-01; defects DEF-SEC-001 and DEF-SEC-002) (P0)  [DEF-SEC-001, DEF-SEC-002]
  - Why: Start PostgreSQL 16 with pgvector (compose service on a free port; 6379 is used by another project here), create the role `fdapi_platform` before migration 0004, run all migrations, the RLS tests and the sign-in lookup test with the platform role; add the PostgreSQL step to the gate preflight.
  - Acceptance: RLS, REVOKE and the retention trigger are proven on PostgreSQL 16 and the sign-in lookup of platform users works under RLS; both defects are set to Fixed with the run folder, or reported with the output.
  - Result (6 Dec 2026): PARTLY DONE. PostgreSQL 16 (pgvector image, own container on a random port, removed afterwards; the other project's postgres on 5433 was not touched) ran 8 new tests in `backend/tests/postgres/` that PASS: tenant isolation, no tenant = no rows, no cross-tenant write, platform role sees platform users (DEF-SEC-001), app role cannot update or delete audit rows, retention role can only delete (DEF-SEC-002). A mutation check (the old uuid = text condition) made them fail. NOT DONE: `alembic upgrade head` cannot run yet, because migrations 0000, 0001, 0002 are still pseudo-code (they belong to later sprints: tenants base, accounts tables, API keys and idempotency). The defects stay Open until that chain runs on PostgreSQL; add that run to the sprint that builds migration 0002. `test-results/postgres/`.

- [x] Task 4: Build tools and lock files (prevention action PA-02; defect DEF-SEC-003) (P0)  [DEF-SEC-003]
  - Why: Install `cyclonedx-py`, npm and uv on the build host; create `backend/uv.lock` and the front-end lock file; run the `sbom` and `locked-install` gates.
  - Acceptance: Component list (SBOM) written, locked install reproduces, DEF-SEC-003 closed.
  - Result (6 Dec 2026): `uv lock` made `backend/uv.lock` (99 packages) and `frontend/package-lock.json` exists; pyproject lacked `prometheus-client`, `argon2-cffi`, `pyotp`, `pyyaml` (the locked install had removed prometheus-client from the venv and broke 11 test files, repaired and re-run: 929 passed). Gates: lock files PASS, dependency audit PASS (semgrep was left out of the lock: it pulled mcp and wcmatch with open CVEs), SBOM PASS for backend (99 components) and console. Two Windows faults fixed in the gate scripts (npm and npx are .cmd files; JSON output decoded as cp1252). Run the SBOM gate from `backend/`. `test-results/gates/`. DEF-SEC-003 can be set to Fixed.

- [ ] Task 5: Owner rows that make the 2 expected-failure tests pass: the dated incident-plan walk-through and the dated threat-note review (P0)  [ST-SEC01-019 and ST-SEC01-025 follow-up]
  - Why: Both rows are written by the owner, not by the tool.
  - Acceptance: The two xfail tests turn into passes in the closing run; if the owner has not done it, they stay xfail and are listed in the release gate as open owner actions.
  - Result (6 Dec 2026): BLOCKED, owner action. Nothing written; the two tests stay xfail (`tests/security/test_incident_plan.py`, `test_threat_notes.py`). Records: `docs/modules/SEC/incident-walkthrough-record.md` and the review row in `docs/modules/SEC/THREAT-NOTES-v0.1.md`.

- [x] Task 6: Regression and close of the sprint: re-run every test of S01 to S15, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Result (6 Dec 2026): 929 passed, 2 xfailed, 0 failed, 0 skipped (same counts as the baseline; none lost); with the PostgreSQL variables set, 937 passed (8 more). Front end: 14 Vitest passed. Ruff, mypy and bandit clean on the files changed; secrets scan PASS; structure PASS (back end and front end). `test-results/regression/2026-12-06_closing/`. Sprint status: 4 of 6 tasks done, Task 3 partly, Task 5 blocked on the owner.
