# Tasks R30 / S60 - Admin console: LGN01-015

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Planned**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S59 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: hf-tokens.css (P0)  [ST-LGN01-015-FE-04]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: a Vitest case `frontend/src/styles/hf-styles.test.ts` that compares the copied file with the HF source byte for byte (and finds no demo account or demo code in the styles folder); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the c
  - Files: `frontend/src/styles/hf-tokens.css` : New (copy of the HF file)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none
  - Acceptance: The file is identical to the HF source and the UX test of the states passes; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: hf-ui.css (P0)  [ST-LGN01-015-FE-05]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: a Vitest case `frontend/src/styles/hf-styles.test.ts` that compares the copied file with the HF source byte for byte (and finds no demo account or demo code in the styles folder); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the c
  - Files: `frontend/src/styles/hf-ui.css` : New (copy of the HF file)
  - Pseudo-code: none for this card (config, script or document); build from the sub-task page
  - Depends on: none
  - Acceptance: The file is identical to the HF source and the UX test of the states passes; the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: Button.render (P0)  [ST-LGN01-015-FE-06]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/components/ui/Button/Button.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23.
  - Files: `frontend/src/components/ui/Button/Button.tsx` : New (shared ui)
  - Pseudo-code: `frontend/src/components/ui/Button/Button.tsx`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: Input.render (P0)  [ST-LGN01-015-FE-07]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/components/ui/Input/Input.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23.
  - Files: `frontend/src/components/ui/Input/Input.tsx` : New (shared ui)
  - Pseudo-code: `frontend/src/components/ui/Input/Input.tsx`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: Card.render (P0)  [ST-LGN01-015-FE-08]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/components/ui/Card/Card.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23.
  - Files: `frontend/src/components/ui/Card/Card.tsx` : New (shared ui)
  - Pseudo-code: `frontend/src/components/ui/Card/Card.tsx`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: Alert.render (P0)  [ST-LGN01-015-FE-09]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/components/ui/Alert/Alert.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23.
  - Files: `frontend/src/components/ui/Alert/Alert.tsx` : New (shared ui)
  - Pseudo-code: `frontend/src/components/ui/Alert/Alert.tsx`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: PublicShell.render (P0)  [ST-LGN01-015-FE-10]
  - Story: US-LGN01-015 Administrator enters username and password on the sign-in page (v0.1)
  - Tests first: Write first: unit test beside the code: `frontend/src/components/layout/PublicShell/PublicShell.test.tsx` (G7); test cases it helps pass: TC-LGN01-015-J03, TC-LGN01-015-E03; the API or journey cases are in the test-pack card ST-LGN01-015-FE-23.
  - Files: `frontend/src/components/layout/PublicShell/PublicShell.tsx` : New (shared layout)
  - Pseudo-code: `frontend/src/components/layout/PublicShell/PublicShell.tsx`
  - Depends on: none
  - Acceptance: The unit test of this card passes and the test cases it serves (see Test first) are green; the UX test of its states passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S60, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 10: Release gate R30: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R30/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.

Sprint closed 2026-12-07: all tasks done. Closing run backend 2657 passed, 2 skipped, 3 xfailed; Vitest 149 passed; PostgreSQL gate 23 passed (see test-results/summary.md).
