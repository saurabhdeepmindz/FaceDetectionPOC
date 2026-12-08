# Test summary R1 / S01 (SEC-01 security foundation), 6 December 2026

| Run | Result | Folder |
|---|---|---|
| Baseline (Task 0) | 0 earlier tests; tool versions recorded | `regression/2026-12-06_baseline/` |
| Closing, whole back end (`pytest libs apps tests config scripts`) | **929 passed, 2 xfailed, 0 failed, 0 skipped** | `regression/2026-12-06_closing/` |
| Security (`-m security`) | **275 passed**, 1 xfailed (owner action) | `security/2026-12-06_closing/` |
| Packet runs (10 packets, W1P1 to W3P2) | each with its own `report.txt` and `summary.md` | `pytest/`, `security/` |

Expected xfail (2): the incident-plan walk-through and the threat-note review. Each passes once the owner records a dated row with attendees (`docs/modules/SEC/incident-walkthrough-record.md`, `docs/modules/SEC/THREAT-NOTES-v0.1.md`). Until then story criteria AC-SEC-PLT-51 (S03) and AC-SEC-PLT-22 are **partly** closed.

## Security gate
| Check | Result |
|---|---|
| Security tests (`S`) | 275 passing; 40 distinct TC-SEC01-nnn-Snn ids referenced by the tests |
| `check_owasp.py --require` on the back end | the only missing control classes are the 20 owned by sprint S02 (same list as at planning); every S01 control class has its `@owasp` tag |
| Static analysis | semgrep (p/python, 151 rules, 233 files): 0 findings. bandit: no medium or high. ruff: clean. mypy: clean on libs, apps, config |
| Dependency audit | pip-audit: no known vulnerabilities (after upgrading pip in the venv) |
| Secrets | `gate_secrets_scan.py`: PASS; static rules gate: PASS |
| Structure check | PASS, 0 violations (after the fixes below) |
| Findings S1/S2 | one S2 found and fixed in the sprint: the RLS policy compared a uuid column with text (`rls_helper.py`, now `tenant_id::text = current_setting(...)`). Not yet run on a real PostgreSQL (DEF-SEC-002) |
| Findings S3/S4 | logged in `docs/defects/DEFECT-REGISTER.csv`: DEF-SEC-001, 002 (S3), 003 (S4) |

## What is not proven
- **Front end:** Vitest and Playwright are not installed (no `frontend/package.json`). `security-headers.ts` (14 cases) was checked with a node shim only; `standard-error.spec.ts` was not run.
- **PostgreSQL:** RLS, REVOKE and the retention trigger run on generated-SQL checks and SQLite only.
- **Fail-first:** packets W1P2 (after Task 12), W1P4 and parts of W2P3 and W3P2 wrote tests and code in one pass for some cards; they proved the checks with negative cases or deliberate breaks instead. Recorded in each packet's report.
- **Not a git repository:** no commit per task was possible (backend and frontend have no `.git`).
