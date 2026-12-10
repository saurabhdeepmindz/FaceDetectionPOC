# Tasks R92 / S184 - Conformance pack and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. The pack and the close of the release.

- [x] Task 1: Baseline: run every test of S01 to S183 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S183.
  - Completed: 2026-12-10 - baseline = S183 closing

- [x] Task 2: Conformance pack: `scripts/conformance_check.py` (12 checks; no photo; key read from the environment and never printed; https only) (P0)  [US-API05-015]
  - Tests first: `test_conformance_check.py` (`TC-API05-015-P01`, `P02`, `S01`..`S05`)
  - Files: `scripts/conformance_check.py`
  - Acceptance: a well-built API passes all 12; a plain error body, an attendance field, an open metrics route or a non-match without a reason fails the matching check.
  - Completed: 2026-12-10 - built

- [x] Task 3: Conformance pack document for ABC (what it checks, how to run it, what it does not cover) (P1)  [US-API05-015]
  - Tests first: none
  - Files: `Docs/conformance/CONFORMANCE-PACK.md`
  - Acceptance: an integrator can run it from the page.
  - Completed: 2026-12-10 - written

- [x] Task 4: Run against the Railway test service with a made-up key (no real key was available) (P1)  [US-API05-015]
  - Tests first: by hand
  - Files: none
  - Acceptance: the checks that need no real key give their true answer.
  - Completed: 2026-12-10 - done: 6 of 12 pass; the others need a real key, and the documentation page is open on purpose

- [x] Task 5: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R92/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3864, Vitest 1337, Playwright 290, PostgreSQL 84
