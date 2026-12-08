# S60 test results (2026-12-07)

| Item | Baseline (copy of S59 closing) | Closing |
|---|---|---|
| Backend pytest | 2657 passed, 2 skipped, 3 xfailed | 2657 passed, 2 skipped, 3 xfailed (no backend change) |
| Front-end unit tests (Vitest) | 127 passed | **149 passed** |
| Playwright | 13 passed, 3 failed (need a running console) | 13 passed, 3 failed (same three) |
| Security and static gates | pass | pass (backend gates, front-end lint, structure and type check) |
| PostgreSQL 16 (release gate) | - | 23 passed in 78 s |

Built: `hf-tokens.css` and `hf-ui.css` (byte-for-byte copies of the high-fidelity source; a test compares them and looks for demo accounts and codes), Button, Input, Card, Alert, PublicShell (22 new unit tests).
Not run this sprint: the UX state tests of the sign-in page (the page arrives in R31); no screen is complete yet.
