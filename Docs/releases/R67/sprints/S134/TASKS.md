# Tasks R67 / S134 - The three screens

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Front end of the same release.

- [x] Task 1: Baseline: run every test of S01 to S133 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S133.
  - Completed: 2026-12-09 - baseline = S133 closing (backend 3609, Vitest 1234, Playwright 265)

- [x] Task 2: Devices page: the Request limit column and a Limit action (a number from 1 to 100000, or back to the account limit) (P0)  [US-API10-008]
  - Tests first: `DevicesRoute.test.tsx` (`TC-API10-008-J10`, `J11`, `S10`, `H01`), `devices.service.test.ts` (`TC-API10-008-F10`, `F11`)
  - Files: `DevicesPage.tsx`, `devices.service.ts`, `useDevices.ts`
  - Acceptance: a Viewer sees no Limit button; a bad number is refused before the call.
  - Completed: 2026-12-09 - 1 column, 1 action

- [x] Task 3: Sign-in Settings page for the platform (lock limit, idle minutes) and its menu item (P0)  [US-LGN01-005]
  - Tests first: `AuthSettingsRoute.test.tsx` (`TC-LGN01-005-J10` to `J15`, `S10`), `authsettings.service.test.ts` (`TC-LGN01-005-F10`)
  - Files: `features/authsettings/**`, `app/(console)/platform/sign-in-settings/page.tsx`, `consoleNav.ts`, `console_routes.py`
  - Acceptance: Support reads and cannot save; a number outside the range is refused before the call.
  - Completed: 2026-12-09 - new page

- [x] Task 4: Change a Parameter Directly page for the platform (tenant picker, value, reason) and its menu item (P0)  [US-PLT05-005]
  - Tests first: `DirectRoute.test.tsx` (`TC-PLT05-005-J10` to `J16`, `S10`, `H01`), `parameters.service.test.ts` (`TC-PLT05-005-F10`, `F11`)
  - Files: `DirectPage.tsx`, `DirectRoute.tsx`, `useDirectChange.ts`, `app/(console)/platform/parameter-direct/page.tsx`
  - Acceptance: thresholds are typed as decimals and sent in hundredths; Support reads and cannot change.
  - Completed: 2026-12-09 - new page

- [x] Task 5: Browser tests and phone-width checks of the three screens (P0)  [US-API10-008, US-LGN01-005, US-PLT05-005]
  - Tests first: `devices.spec.ts` (`TC-API10-008-J30`), `auth-settings.spec.ts` (`TC-LGN01-005-J30` to `J32`), `parameter-direct.spec.ts` (`TC-PLT05-005-J30`, `J31`), `platform-settings.ux.spec.ts`
  - Files: same
  - Acceptance: pass in a real browser; nothing scrolls sideways at 390 pixels.
  - Completed: 2026-12-09 - 9 cases

- [x] Task 6: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R67/`
  - Acceptance: all gates clean; the release note is written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1261, Playwright 273 passed + 2 known failures + 1 skipped; Go
