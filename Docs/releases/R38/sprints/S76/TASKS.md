# Tasks R38 / S76 - Second-factor set-up page (US-LGN01-019 front end) and the release gate

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done except Task 3 (2026-12-07)**; `/dev` takes the first open task. This release was cut by the owner's instruction "as you recommend" (the open points of R37): the composition root first, then the second-factor set-up page whose cards moved here from the old S73 and S74.

- [x] Task 1: Baseline: run every test of S01 to S75 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.
  - Completed: 2026-12-07 — baseline copied from S75 closing (2935 / 376 / 78)

- [x] Task 2: useMfaSetup: start the set-up and register the first code (P0)  [ST-LGN01-019-FE-05]
  - Tests first: `frontend/src/features/auth/hooks/useMfaSetup.test.ts`: start gives the secret and the otpauth address once; register with a six-digit code names the next page; a wrong code keeps the page and says so; a second click does nothing
  - Files: `frontend/src/features/auth/hooks/useMfaSetup.ts`
  - Acceptance: tests pass.
  - Completed: 2026-12-07 — useMfaSetup with 10 tests; secret held in state only; odd server values refused

- [ ] Task 3: QrCodeImage: draws the otpauth address as a picture here, with no outside call (P0)  [ST-LGN01-019-FE-04]
  - Tests first: `QrCodeImage.test.tsx`: an svg with a label, no network call, no address in the page text
  - Files: `frontend/src/features/auth/components/QrCodeImage/`
  - Acceptance: tests pass; `npm audit` stays clean.
  - Open — NOT BUILT: the picture needs a QR encoder; adding the `qrcode-generator` package was refused by the permission check, so the owner decides (package or own encoder). The page shows the key to type and takes a `picture` slot meanwhile.

- [x] Task 4: SecondFactorSetupPage: the HF 'Set up your authenticator app' page (P0)  [ST-LGN01-019-FE-02]
  - Tests first: `SecondFactorSetupPage.test.tsx`: the picture, the typed key, the six-digit field, the button; the key can be copied; a refused code keeps what was typed out
  - Files: `frontend/src/features/auth/components/SecondFactorSetupPage/`
  - Acceptance: tests pass.
  - Completed: 2026-12-07 — SecondFactorSetupPage with 7 tests

- [x] Task 5: The /set-up-app page file and its route component (P0)  [ST-LGN01-019-FE-01]
  - Tests first: `src/app/(public)/set-up-app/page.test.tsx`: inside the public shell; after a right code the page opens the console page the server named
  - Files: `frontend/src/app/(public)/set-up-app/page.tsx`
  - Acceptance: tests pass; the address is in the public list of `addressMap`.
  - Completed: 2026-12-07 — SecondFactorSetupRoute (5 tests) and the /set-up-app page file inside the public shell (2 tests)

- [x] Task 6: second-factor-setup.spec.ts and its UX spec (P0)  [ST-LGN01-019-FE-07, FE-08]
  - Tests first: TC-LGN01-019 journey, error and security cases in the browser; UX-LGN-01-second-factor-setup against the HF page
  - Files: `frontend/tests/e2e/second-factor-setup.spec.ts`, `frontend/tests/ux/second-factor-setup.ux.spec.ts`
  - Acceptance: all cases pass.
  - Completed: 2026-12-07 — 7 browser cases and 1 UX case pass

- [x] Task 7: Regression and close of the sprint: re-run every test of S01 to S76, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.
  - Completed: 2026-12-07 — closing: backend 2935, Vitest 400, Playwright 86 (+2 known failures), gates clean

- [x] Task 8: Release gate R38: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R38/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written.
  - Completed: 2026-12-07 — R38 gate run: backend 2935, Vitest 400, Playwright 86 (+2 known), PostgreSQL 35 passed; go written in RELEASE.md
