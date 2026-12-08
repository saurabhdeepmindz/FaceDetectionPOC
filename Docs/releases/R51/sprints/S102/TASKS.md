# Tasks R51 / S102 - Bulk upload page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S101; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = S101 closing (backend 3256, Vitest 937, Playwright 169 + 2 known + 1 skipped)

- [x] Task 2: Readers of the job and its report rows; the text reader for the list file (P0)  [US-TEN03-006, 007]
  - Tests first: `photo-upload.types.test.ts`, `photo-file.test.ts`
  - Files: `photo-upload.types.ts`, `src/lib/photo-file.ts`
  - Acceptance: tests pass; the counts are those the server sent.
  - Completed: 2026-12-08 — `readJob`, `readText`

- [x] Task 3: Service: start a bulk upload (one key per attempt) and read a job; each status has its own answer; a job id of another form is never sent (P0)  [US-TEN03-006, 007]
  - Tests first: `photo-upload.service.test.ts`
  - Files: `photo-upload.service.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 — `startBulk`, `job`

- [x] Task 4: Hook: limits told before any call, one key kept for a retry of the same files, job read every few seconds until it has finished, last counts kept when a read fails (P0)  [US-TEN03-006, 007]
  - Tests first: `useBulkUpload.test.tsx`
  - Files: `useBulkUpload.ts`
  - Acceptance: tests pass; polling stops when the job has finished or the page is left.
  - Completed: 2026-12-08 — `useBulkUpload`

- [x] Task 5: Panel: the file choosers with the page texts, the count of photos, the progress, and the report with the result in words (P0)  [US-TEN03-006, 007]
  - Tests first: `BulkUploadPanel.test.tsx`
  - Files: `BulkUploadPanel.tsx`
  - Acceptance: tests pass; every server text is shown as text only; the page never computes the counts.
  - Completed: 2026-12-08 — `BulkUploadPanel`

- [x] Task 6: Page: two tabs (One employee, Many employees) and the route wiring; the page file keeps the job in the address (`?job=`) and opens it again (P0)  [US-TEN03-007]
  - Tests first: `PhotoUploadPage.test.tsx`, `PhotoUploadRoute.test.tsx`, `page.test.tsx`
  - Files: `PhotoUploadPage.tsx`, `PhotoUploadRoute.tsx`, `photo-upload/page.tsx`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 — tabs and address

- [x] Task 7: Browser tests: start and follow with the report, opened again from the address, not found, more than 500 photos, not a picture and the server's refusal, ended session; the look-and-place test now covers the tabs (P0)  [US-TEN03-006, 007]
  - Tests first: `tests/e2e/photo-upload.spec.ts` (6 new), `tests/ux/photo-upload.ux.spec.ts`
  - Files: same
  - Acceptance: tests pass in a real browser.
  - Completed: 2026-12-08 — 6 new cases

- [x] Task 8: Regression and close of the sprint (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped.
  - Completed: 2026-12-08 — closing: Vitest 963, Playwright 175 passed + 2 known failures + 1 skipped

- [x] Task 9: Release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R51/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 — gate saved to `test-results/regression/2026-12-08_release/`; Go
