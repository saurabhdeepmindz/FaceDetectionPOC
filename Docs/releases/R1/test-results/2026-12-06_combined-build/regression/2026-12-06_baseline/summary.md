# Baseline R1 / S01, 6 December 2026 (Task 0)

Earlier tests: none (first sprint). Baseline = 0 passing, 0 failing, 0 skipped.

| Tool | State |
|---|---|
| Python 3.12.10, pytest 9.2.0, ruff 0.17.6, mypy 2.4.1, bandit 1.9.4, pip-audit 2.10.1, semgrep 1.187.0 | installed (back end in `backend/.venv`, not committed) |
| Vitest, Playwright | NOT available: `frontend/` has no `package.json` yet. Reported to the owner; the one front-end card of S01 (`security-headers.ts`) is built and unit-tested with the tools available once the front-end project is set up |
| Secret scan | no gitleaks installed; a regex scan script is used instead |
| Version control | `backend` and `frontend` are not git repositories yet, so no commit can be made per task; each task is closed with its result folder |

`pytest` collects the copied pseudo-code tests; they fail with NotImplementedError until built (the expected tests-first state).
