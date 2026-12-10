# Tasks R98 / S196 - Held photo days as a setting, deploy and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Setting, deploy and close.

- [x] Task 1: Baseline: run every test of S01 to S195 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S195.
  - Completed: 2026-12-10 - baseline = S195 closing

- [x] Task 2: Setting `HELD_PHOTO_DAYS` (1 to 30, default 7) for the purge of held photos; the hint names the days; `.env.example` and the privacy pack updated (P0)  [US-API07-006]
  - Tests first: `test_held_photo_purge_service.py` (`TC-API07-006-P05`, `S03`), the `.env.example` test, `test_privacy_proof.py`
  - Files: `security_settings.py`, `held_photo_purge_service.py`, `bulk_uploads_composition.py`, `.env.example`, `privacy_proof.py`
  - Acceptance: the number of days is no longer fixed in code.
  - Completed: 2026-12-10 - built

- [x] Task 3: OpenAPI files made again; runbook page; deploy the admin API and the console to Railway (P1)  [US-API06-001]
  - Tests first: `TC-API05-001-P34` and the route inventory
  - Files: `Docs/openapi/*`, `Docs/runbook/REPORTS.md`
  - Acceptance: the new route is in the contract; both services run it.
  - Completed: 2026-12-10 - done

- [x] Task 4: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R98/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3891, Vitest 1345, Playwright 293, PostgreSQL 86
