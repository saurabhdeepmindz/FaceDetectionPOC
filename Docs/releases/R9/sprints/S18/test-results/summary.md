# Summary R9 / S18 - EPIC-SEC-01 security baseline: stories 010, 011, 012 (6 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | 991 passed, 2 xfailed; Vitest 58 (the closing run of S17) |
| 2 IdempotencyKeyModel and repository | done, 7 tests |
| 3 IdempotencyDependency (console API) | done, 14 tests |
| 4 BodySizeMiddleware (device API) | done, 12 tests |
| 5 AdminBodySizeMiddleware | done, 12 tests |
| 6 RateLimitDependency | done, 8 tests (+ 6 for the 429 refusal, + 2 for the presenters) |
| 7 JobQueuePort, JobNamesService | done, 16 unit tests + security case TC-SEC01-012-S01 (3 tests) |
| 8 Closing regression | 1071 passed, 2 xfailed, 0 failed; Vitest 58 passed; none lost |
| 9 Release gate R9 | go for the build; see `RELEASE.md` |

Security gate: static rules (libs, apps) pass, secrets scan pass (one test variable renamed because the scan took it for a secret), structure checks pass, bandit no medium or high finding, dependency audit pass, SBOM pass, front-end lint clean.

Open items: DEF-SEC-005 (static rules gate on `scripts/`), the three change items below, and the wiring of both body size middlewares and both guards into `create_app`, which belongs to the cards that own the routes and the LLD wiring list.
