# Summary R8 / S15 (6 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | 929 passed, 2 xfailed; conftest skips pseudo-status test files |
| 2 Front-end project | Vitest 14 passed; Playwright runs; 3 e2e cases wait for the first screen; structure PASS |
| 3 PostgreSQL 16 | 8 new tests pass; full migration chain not runnable yet (0000 to 0002 are pseudo-code); defects stay Open |
| 4 Build tools and locks | uv.lock and npm lock; dependency audit PASS; SBOM PASS; DEF-SEC-003 Fixed |
| 5 Owner rows | Blocked: owner action |
| 6 Closing regression | 929 passed, 2 xfailed, 0 failed; none lost |

Files in this folder: `regression/` (baseline, closing), `frontend/`, `postgres/`, `gates/` (with both component lists).
Findings: see `LLD-CHANGE-LIST-R1-S01.md`, addendum S15.
