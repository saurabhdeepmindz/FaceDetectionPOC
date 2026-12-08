# Tasks R51 / S101 - Bulk upload (back end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Cut by the owner's instruction "go R51 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S100 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = R50 gate (backend 3238 / Vitest 937 / Playwright 169 + 2 known + 1 skipped / PostgreSQL 37)

- [x] Task 2: Migration 0021: tables upload_jobs, upload_job_rows (the report) and upload_job_photos (sealed photo slots), each with row-level security and the rights of the two runtime roles (P0)  [US-TEN03-003, 004]
  - Tests first: PostgreSQL journey
  - Files: `migrations/versions/0021_bulk_upload_jobs.py`, `libs/bulk_upload/models`
  - Acceptance: migration runs on PostgreSQL 16; a slot can be deleted, a row and a job cannot.
  - Completed: 2026-12-08 — 0021

- [x] Task 3: Store: create a job with its rows and slots in one write; read a job and its report; take the next pending row (across tenants); finish a row (result, slot deleted, counts, state) (PostgreSQL and memory versions) (P0)  [US-TEN03-003, 004]
  - Tests first: `test_bulk_uploads_router.py`, PostgreSQL journey
  - Files: `libs/bulk_upload/repositories/upload_job/*`
  - Acceptance: tests pass; one transaction per row.
  - Completed: 2026-12-08 — `UploadJobRepository`

- [x] Task 4: Start service: read the CSV list and the photos; check every row (ID, name, formula start, group by name or ID, duplicate in the list, duplicate in the group, photo present) and put each problem in the report; seal each photo; audit the start (P0)  [US-TEN03-003]
  - Tests first: same (17 tests)
  - Files: `libs/bulk_upload/services/bulk_upload_service.py`
  - Acceptance: tests pass; more than 500 photos is 400 TOO_MANY_PHOTOS with no job; a bad header, bad photo name or bad base64 refuses the call; Windows line ends, a byte-order mark and quoted commas are read.
  - Completed: 2026-12-08 — `BulkUploadService.start`

- [x] Task 5: Worker: take one pending row, unseal the photo in memory, run it through the same enrolment pipeline, write the result, drop the photo; a refused or failing photo is that row's result; with no pipeline nothing is taken (P0)  [US-TEN03-004, 009]
  - Tests first: same
  - Files: `libs/bulk_upload/services/bulk_enrol_worker.py`
  - Acceptance: tests pass; two tenants run in turn; the job audit is written once at the end.
  - Completed: 2026-12-08 — `BulkEnrolWorker`

- [x] Task 6: Schema and routes: `POST /admin/v1/bulk-uploads` (201, Idempotency-Key, Administrator only) and `GET /admin/v1/bulk-uploads/{job_id}` (P0)  [US-TEN03-003, 004]
  - Tests first: same
  - Files: `apps/admin_api/schemas/bulk_uploads`, `routers/bulk_uploads`
  - Acceptance: tests pass; the list may have line breaks and nothing else may be a control character; another tenant's job and an unknown one are the same 404; nothing cached.
  - Completed: 2026-12-08 — two routes

- [x] Task 7: Composition and start-up: the worker runs beside the admin API and reads the pipeline when it works (P0)  [US-TEN03-004]
  - Tests first: `test_main`
  - Files: `bulk_uploads_composition.py`, `main.py`
  - Acceptance: tests pass; the app starts and stops with its worker; with no pipeline the jobs stay queued.
  - Completed: 2026-12-08 — lifespan worker

- [x] Task 8: Whole-stack journey on PostgreSQL 16 with the real store, the sealed slots, the worker and the report (P0)  [PA-01]
  - Tests first: `tests/postgres/test_recovery_on_postgres.py`
  - Files: same
  - Acceptance: passes on PostgreSQL 16; the slots hold no readable photo text and are all gone when the job is done.
  - Completed: 2026-12-08 — passes (37)

- [x] Task 9: Regression and close of the sprint; change list, runbook and release note for the back-end half (P0)  [none]
  - Tests first: none
  - Files: `LLD-CHANGE-LIST-R1-S01.md`, `RUN-LOCAL.md`
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: backend 3256 passed / 0 skipped / 3 xfailed; PostgreSQL 37; items 163 to 165
