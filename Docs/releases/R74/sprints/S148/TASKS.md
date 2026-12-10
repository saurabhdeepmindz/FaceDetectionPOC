# Tasks R74 / S148 - Recovery notice page, plain address, close

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. The page, the 404 fix and the close of the same release.

- [x] Task 1: Baseline: run every test of S01 to S147 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S147.
  - Completed: 2026-12-09 - baseline = S147 closing

- [x] Task 2: Public page `/account-locked` and the AccountLockedNotice card (P0)  [US-LGN01-017]
  - Tests first: `AccountLockedNotice.test.tsx` (`TC-LGN01-017-J01` to `J03`), `account-locked.spec.ts` (`TC-LGN01-017-E03`, `E04`)
  - Files: `AccountLockedNotice/*`, `app/(public)/account-locked/page.tsx`, `addressMap.ts`, `auth.constants.ts`
  - Acceptance: names who unlocks per kind of account; an unknown kind shows the general rule only; needs no session.
  - Completed: 2026-12-09 - built

- [x] Task 3: The plain console address opens the sign-in page (it showed a 404) (P0)  [US-LGN01-015]
  - Tests first: `root-address.spec.ts` (`TC-LGN01-015-J40`)
  - Files: `app/page.tsx`
  - Acceptance: `/` redirects to `/login`.
  - Completed: 2026-12-09 - built

- [x] Task 4: Mail checked and the stack redeployed on this PC (P0)  [none]
  - Tests first: login test and one test mail
  - Files: `~/.fdapi/.env.deploy`
  - Acceptance: the Office 365 login works; a test mail went through the application's sender.
  - Completed: 2026-12-09 - done

- [x] Task 5: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R74/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1295, Playwright 282
