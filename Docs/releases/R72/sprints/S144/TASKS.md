# Tasks R72 / S144 - Keep card and the capture agent

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Screens and the agent of the same release.

- [x] Task 1: Baseline: run every test of S01 to S143 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S143.
  - Completed: 2026-12-09 - baseline = S143 closing (backend 3671, Vitest 1271, Playwright 276)

- [x] Task 2: Tenant page: the Keep period card (P0)  [US-PLT01-014]
  - Tests first: `TenantKeepPanel.test.tsx`, `useTenantKeep.test.tsx`, `tenant-keep.service.test.ts` (`TC-PLT01-014-F20` to `F22`), `tenant-detail.spec.ts` (`TC-PLT01-014-J30`, `J31`)
  - Files: `TenantKeepPanel.tsx`, `useTenantKeep.ts`, `tenant-keep.service.ts`, `TenantDetailRoute.tsx`
  - Acceptance: Super Administrator saves 1 to 120; Support sees it without a button.
  - Completed: 2026-12-09 - card, hook, service

- [x] Task 3: Capture agent: pair, check, watch, forget; credential store; https only (P0)  [US-API10-006]
  - Tests first: `capture-agent/tests/test_agent.py` (`TC-API10-006-A01` to `A19`)
  - Files: `source-code/capture-agent/**`
  - Acceptance: the key is never printed; a result that cannot be read is never a pass.
  - Completed: 2026-12-09 - small Python program

- [x] Task 4: Contract test between the agent and the device API schemas (P0)  [US-API10-006]
  - Tests first: `tests/api/test_capture_agent_contract.py` (`TC-API10-006-C01` to `C03`)
  - Files: same
  - Acceptance: the agent's body is accepted by the real identify schema; the agent reads real presenter answers.
  - Completed: 2026-12-09 - 3 cases

- [x] Task 5: Guides: CAPTURE-AGENT.md, RUN-LOCAL step 37; map and pending list updated (P0)  [none]
  - Tests first: none
  - Files: `Docs/runbook/`, `Docs/releases/planned/`
  - Acceptance: steps for the gate PC and the Super Administrator.
  - Completed: 2026-12-09 - written

- [x] Task 6: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R72/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1282, Playwright 278 passed + 2 known failures + 1 skipped; Go
