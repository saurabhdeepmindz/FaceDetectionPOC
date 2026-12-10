# Tasks R84 / S168 - Verification and close

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. The check and the close of the release.

- [x] Task 1: Baseline: run every test of S01 to S167 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S167.
  - Completed: 2026-12-10 - baseline = S167 closing

- [x] Task 2: By hand on the PC with real photos: strictness 0.55 saved then deleted, face size 300 saved (P0)  [US-TEN06-004]
  - Tests first: by hand
  - Files: none
  - Acceptance: threshold_used 0.55 while saved, 0.42 after; a small face refused at 300 pixels.
  - Completed: 2026-12-10 - done

- [x] Task 3: Railway device API redeployed (P1)  [US-API05-001]
  - Tests first: deployment status
  - Files: none
  - Acceptance: the deployment is SUCCESS.
  - Completed: 2026-12-10 - done

- [x] Task 4: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R84/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: Vitest 1332, Playwright 290
