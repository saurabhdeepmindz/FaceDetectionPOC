# Tasks R90 / S180 - Privacy proof pack and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. The pack and the close of the release.

- [x] Task 1: Baseline: run every test of S01 to S179 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S179.
  - Completed: 2026-12-10 - baseline = S179 closing

- [x] Task 2: Privacy proof pack made from the code (tables, what is never stored, erasing, proofs, checks at deployment, known limits) and a test that keeps it current (P0)  [US-API07-013]
  - Tests first: `test_privacy_proof.py` (`TC-API07-013-P01`..`P04`)
  - Files: `scripts/privacy_proof.py`, `Docs/privacy/PRIVACY-PROOF-PACK.md/.html`
  - Acceptance: every table is described; every proof names a file that exists; the pack equals the code.
  - Completed: 2026-12-10 - built

- [x] Task 3: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R90/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3836, Vitest 1337, Playwright 290, PostgreSQL 84
