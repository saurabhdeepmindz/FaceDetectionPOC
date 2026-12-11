# S247 test summary (11 December 2026)

| Suite | Result |
|---|---|
| Backend pytest (libs, apps, tests, scripts) | 4216 passed, 3 xfailed |
| Capture agent | 46 passed |
| Vitest | 1370 passed (182 files) |
| Playwright | Policy spec 10 passed |
| Structure checks | PASS (backend and front end); typecheck and lint clean |
| PostgreSQL gate | Not run (no migration) |

This release: 2 reader tests and 1 pipeline test for the group in the live check (TC-API04-003-P05 to P07, S03); 6 service and 6 panel tests, 1 route test (TC-API04-003-F10, F11, J10); 2 Playwright journeys (TC-API04-003-J31, TC-API04-004-J31).
