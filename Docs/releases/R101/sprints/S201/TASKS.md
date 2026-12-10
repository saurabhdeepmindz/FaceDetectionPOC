# Tasks R101 / S201 - Hosting evidence script

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R101 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S200 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R100.
  - Completed: 2026-12-10 - baseline = R100 gate (backend 3908, Vitest 1345, Playwright 293, PostgreSQL 97)

- [x] Task 2: `scripts/hosting_evidence.py`: TLS 1.2 or newer in use, TLS 1.1 refused, certificate days left, browser-safety headers, database connection encrypted; prints no address, key or password (P0)  [US-API07-010]
  - Tests first: `test_hosting_evidence.py` (`TC-API07-010-P01` to `P03`, `S01` to `S06`)
  - Files: `scripts/hosting_evidence.py`, `scripts/test_hosting_evidence.py`
  - Acceptance: a hosting with an old TLS, a short certificate or a plain database connection is reported as FAIL.
  - Completed: 2026-12-10 - built

- [x] Task 3: The table of what only the provider can state (encryption at rest, backups, restore test, region, backup deletion); runbook page; first report on the Railway demo (P1)  [US-API07-010]
  - Tests first: `TC-API07-010-S05`
  - Files: `Docs/runbook/HOSTING-EVIDENCE.md`, `Docs/releases/R101/hosting-evidence-railway-demo.md`
  - Acceptance: the owner can see which papers are still to come from the provider.
  - Completed: 2026-12-10 - done
