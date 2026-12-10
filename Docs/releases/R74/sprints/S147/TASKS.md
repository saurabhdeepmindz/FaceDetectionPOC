# Tasks R74 / S147 - Recovery notice (back end)

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R74 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S146 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R73.
  - Completed: 2026-12-09 - baseline = R73 gate (backend 3694, Vitest 1286, Playwright 279, PostgreSQL 78)

- [x] Task 2: FailedAttemptService tells a notice callback once, at the lock (P0)  [US-LGN01-017]
  - Tests first: `test_failed_attempt_service.py` (`TC-LGN01-017-J04`, `S01`)
  - Files: `failed_attempt_service.py`
  - Acceptance: the notice goes once at the lock and never before; a failing notice changes neither the lock nor the reply.
  - Completed: 2026-12-09 - built

- [x] Task 3: MailComposition.locked_notice_sender: the recovery notice mail with a link holding only the kind of account (P0)  [US-LGN01-017]
  - Tests first: `test_tenant_composition.py` (`TC-LGN01-017-J05`, `S02`)
  - Files: `mail_composition.py`, `auth_composition.py`
  - Acceptance: link to `/account-locked?who=<kind>`, no name and no token; nothing raised when mail is off or fails.
  - Completed: 2026-12-09 - built

- [x] Task 4: Secrets scan skips the git-ignored local `.env` (owner approved 9 December) (P0)  [none]
  - Tests first: `test_gate_common.py` (`TC-SEC01-023-S03`)
  - Files: `gate_secrets_scan.py`
  - Acceptance: `.env` skipped, `.env.example` still scanned, `.gitignore` lists `.env`.
  - Completed: 2026-12-09 - built
