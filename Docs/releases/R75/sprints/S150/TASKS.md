# Tasks R75 / S150 - Test packs and close

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. The test packs and the close of the same release.

- [x] Task 1: Baseline: run every test of S01 to S149 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S149.
  - Completed: 2026-12-09 - baseline = S149 closing

- [x] Task 2: Test-pack maker `scripts/make_test_pack.py` and its tests (P0)  [US-LGN01-023]
  - Tests first: `test_make_test_pack.py` (`TC-LGN01-023-J01` to `J03`)
  - Files: `scripts/make_test_pack.py`
  - Acceptance: lists the cases of an epic found in test files, by kind, with the run result.
  - Completed: 2026-12-09 - built

- [x] Task 3: Four packs: sign-in security (LGN-01), whole console (LGN-01), action log (PLT-04), tenant users (TEN-09) (P0)  [US-LGN01-022, US-LGN01-023, EPIC-PLT-04, EPIC-TEN-09]
  - Tests first: run of the maker
  - Files: `Docs/releases/R75/test-packs/*.md`
  - Acceptance: each pack names every case, its kind and its files; result is the release run.
  - Completed: 2026-12-09 - written

- [x] Task 4: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R75/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1307, Playwright 283
