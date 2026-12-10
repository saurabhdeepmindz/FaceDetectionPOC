# Tasks R79 / S157 - Real face parts

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Cut by the owner's instruction "go R79 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S156 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R78.
  - Completed: 2026-12-09 - baseline = R78 gate (backend 3725, Vitest 1311, Playwright 284, PostgreSQL 80)

- [x] Task 2: SendGrid mail sender over HTTPS and a chooser of sender (Resend, SendGrid, SMTP) (P0)  [US-PLT01-003]
  - Tests first: `test_sendgrid_mail_sender_service.py` (`TC-PLT01-003-P20` to `P23`, `S20`)
  - Files: `sendgrid_mail_sender_service.py`, `security_settings.py`, `mail_composition.py`
  - Acceptance: a key set picks that sender; blank keys count as not set; a refusal is a failed send, never a fault.
  - Completed: 2026-12-09 - built

- [x] Task 3: Resend mail sender over HTTPS (P0)  [US-PLT01-003]
  - Tests first: `test_sendgrid_mail_sender_service.py`
  - Files: `resend_mail_sender_service.py`
  - Acceptance: sends from the configured address; keys never appear in a log.
  - Completed: 2026-12-09 - built

- [x] Task 4: Settings and example files for `RESEND_API_KEY` and `SENDGRID_API_KEY` (P1)  [US-SEC01-024]
  - Tests first: `test_deploy_files.py`, `test_settings_files.py`
  - Files: `.env.example`, `.env.deploy.example`, compose files
  - Acceptance: both names listed; empty by default.
  - Completed: 2026-12-09 - built
