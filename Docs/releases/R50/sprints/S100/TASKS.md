# Tasks R50 / S100 - Employee Photo Upload page (front end)

Version 0.1 - cut 8 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-08)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S99; save to `test-results/regression/<date>_baseline/` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint.
  - Completed: 2026-12-08 — baseline = S99 closing (backend 3238, Vitest 904, Playwright 161 + 2 known + 1 skipped)

- [x] Task 2: Photo reader: a JPEG or PNG up to 5 MB, told by its first bytes, into plain base64 (P0)  [US-TEN03-005]
  - Tests first: `src/lib/photo-file.test.ts`
  - Files: `src/lib/photo-file.ts`
  - Acceptance: tests pass; a text file named .jpg, an empty file, a GIF and a file over 5 MB are refused before any call.
  - Completed: 2026-12-08 — `readPhoto`

- [x] Task 3: Readers of the enrolled person and the active groups (P0)  [US-TEN03-005]
  - Tests first: `photo-upload.types.test.ts`
  - Files: `features/photo-upload/types`
  - Acceptance: tests pass; extra fields are dropped; a wrong shape is not accepted.
  - Completed: 2026-12-08 — `readEnrolled`, `readActiveGroups`

- [x] Task 4: Service: groups, and enrol with an Idempotency-Key; each status has its own answer (P0)  [US-TEN03-005]
  - Tests first: `photo-upload.service.test.ts`
  - Files: `photo-upload.service.ts`
  - Acceptance: tests pass; the code and hint of a refused photo are plain text.
  - Completed: 2026-12-08 — `PhotoUploadService`

- [x] Task 5: Hook: groups load once; one enrol at a time; a bad photo is told before any call (P0)  [US-TEN03-005]
  - Tests first: `usePhotoUpload.test.tsx`
  - Files: `usePhotoUpload.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-08 — `usePhotoUpload`

- [x] Task 6: Page and route: the One employee form; a viewer reads a note and sees no form; a refused photo keeps the details (P0)  [US-TEN03-005, 008]
  - Tests first: `PhotoUploadPage.test.tsx`, `PhotoUploadRoute.test.tsx`
  - Files: `PhotoUploadPage.tsx`, `PhotoUploadRoute.tsx`
  - Acceptance: tests pass; text only; the page says that many employees at once comes later.
  - Completed: 2026-12-08 — page and route

- [x] Task 7: Page file `app/(console)/photo-upload/page.tsx` and the menu item Employee Photo Upload for both tenant roles (the mirrored route list in the back end too) (P0)  [US-TEN03-005]
  - Tests first: `page.test.tsx`, `consoleNav.test.ts`
  - Files: `photo-upload/page.tsx`, `consoleNav.ts`, `console_routes.py`
  - Acceptance: tests pass; only a tenant administrator gets the form.
  - Completed: 2026-12-08 — page file and menu

- [x] Task 8: Browser tests: enrol, viewer, refused photo, not a picture, duplicate and unavailable, no group, ended session; one look-and-place test (P0)  [US-TEN03-005, 008]
  - Tests first: `tests/e2e/photo-upload.spec.ts` (7), `tests/ux/photo-upload.ux.spec.ts` (1)
  - Files: same
  - Acceptance: tests pass in a real browser; the menu test for both roles was updated.
  - Completed: 2026-12-08 — 8 cases

- [x] Task 9: Regression and close of the sprint; release gate; RELEASE.md and RELEASE.html (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R50/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-08 — closing: Vitest 937, Playwright 169 passed + 2 known failures + 1 skipped; gate in `test-results/regression/2026-12-08_release/`; Go
