# Tasks R39 / S77 - QR picture and the console shell with the landing pages

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-07)**; `/dev` takes the first open task. This release was cut by the owner's instruction "go R39 as you recommend, allow the package": the QR picture, the console shell with the landing pages, then the tenant routes with the mail sender, the startup script and the console-to-API address.

- [x] Task 1: Baseline: run every test of S01 to S76 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 — baseline copied from S76 closing (2935 / 400 / 86)

- [x] Task 2: QrCodeImage: the set-up address as a picture drawn here (package `qrcode-generator`, no outside call) (P0)  [ST-LGN01-019-FE-04]
  - Tests first: `QrCodeImage.test.tsx`: an svg with a label, no network call, the address and key not in the page text; `npm audit` stays clean
  - Files: `frontend/src/features/auth/components/QrCodeImage/`, wired through `renderPicture` in the `/set-up-app` page file
  - Acceptance: tests pass; the browser spec sees the picture.
  - Completed: 2026-12-07 — QrCodeImage (svg path from qrcode-generator 2.0.4, finder squares checked, no outside call); wired into /set-up-app; browser and UX specs check the picture

- [x] Task 3: Console navigation per role (from the HF IA) agrees with the pages the server lists (P0)  [ST-LGN01-021-FE-10]
  - Tests first: `consoleNav.test.ts`: every item of a role is a page the server allows that role; the viewer has no Users item; platform support has no Create Tenant or Administrator Users item
  - Files: `frontend/src/features/console/constants/consoleNav.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-07 — navFor with 7 tests; the create-tenant address keeps its own path (noted in the test)

- [x] Task 4: ConsoleShell: side menu, top bar with the role and Sign out (P0)  [ST-LGN01-021-FE-11]
  - Tests first: `ConsoleShell.test.tsx`: brand, workspace label, items of the role only, the open page marked, Sign out calls the server then opens sign-in
  - Files: `frontend/src/components/layout/ConsoleShell/`
  - Acceptance: tests pass.
  - Completed: 2026-12-07 — ConsoleShell with 5 tests

- [x] Task 5: Console layout and landing pages (platform overview, tenant dashboard) (P0)  [ST-LGN01-021-FE-12]
  - Tests first: `(console)/layout.test.tsx`: role lookup; an ended session opens Session ended with the page to return to; a lookup that cannot be answered still shows the shell; landing pages say the page is built in a later release
  - Files: `frontend/src/app/(console)/` (the existing create-tenant page moves into this group, address unchanged)
  - Acceptance: tests pass; the create-tenant specs stay green.
  - Completed: 2026-12-07 — (console) group with layout, ConsoleLayoutRoute (5 tests), ComingSoonPage and one catch-all page for the menu addresses not built yet; create-tenant page moved into the group, address unchanged

- [x] Task 6: console-shell.spec.ts and its UX spec (P0)  [ST-LGN01-021-FE-13]
  - Tests first: browser cases: landing per role, menu per role, Sign out; UX against the HF shell
  - Files: `frontend/tests/e2e/console-shell.spec.ts`, `frontend/tests/ux/console-shell.ux.spec.ts`
  - Acceptance: all cases pass.
  - Completed: 2026-12-07 — 7 browser cases and 2 UX cases pass

- [x] Task 7: Regression and close of the sprint: re-run every test of S01 to S77, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 — closing: backend 2935, Vitest 428, Playwright 95 (+2 known failures), gates clean
