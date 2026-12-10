# Tasks R94 / S187 - Rate-limit headers on errors and the mail log line

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "write it up as a short R94".

- [x] Task 1: Baseline: run every test of S01 to S186 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R93.
  - Completed: 2026-12-10 - baseline = R93 gate (backend 3873, Vitest 1337, Playwright 290, PostgreSQL 84)

- [x] Task 2: Rate-limit headers on error replies: `RateLimitHeadersMiddleware`; the guard keeps the two values in the request state (P0)  [US-API05-001]
  - Tests first: `test_rate_limit_headers_on_errors.py` (`TC-API05-001-J20`, `J21`, `S20`)
  - Files: `rate_limit_headers_middleware.py`, `rate_limit_guard_dependency.py`, `main.py`
  - Acceptance: a 400 or 404 after the key check carries both headers; a good reply carries each once; no key means none.
  - Completed: 2026-12-10 - built; found by the conformance run on the Railway test service

- [x] Task 3: Invitation mail leaves one log line: sent (try n of m) or not sent (tries and kind of problem), with no address, link or password (P1)  [US-PLT01-003]
  - Tests first: `test_invitation_mail_service.py` (`TC-PLT01-003-J02`, `S02`)
  - Files: `invitation_mail_service.py`
  - Acceptance: an operator can tell from the server log whether a mail went.
  - Completed: 2026-12-10 - built
