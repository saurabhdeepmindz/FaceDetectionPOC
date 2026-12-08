# Decisions taken by the product owner (for sharing with the customer)

Source of truth: HLD v0.10 Appendix E. This sheet lists the decisions and the settings (parameters) they define. Updated 7 December 2026.

| ID | Decision | Setting and value | Changeable without a release? |
|---|---|---|---|
| CD-01 | Build order: device API first, starting with enrolment | - | - |
| CD-02 | Sprint rule: 10 tasks a sprint, 2 sprints a release | - | - |
| CD-03 | PostgreSQL 16 checks at every release gate | - | - |
| CD-04 | Build tools start other programs in one safe form | - | - |
| CD-05 | Reply field `template_version` allowed | - | - |
| CD-06 | Enrolment photo gate: head and position | Centre offset 25 %; yaw 25; pitch 20; roll 20 | Planned (EPIC-PLT-05) |
| CD-07 | Administrator sign-in limits | Failed tries before lock: default 5, range 3 to 20. Idle sign-out: default 15 min, range 5 to 60. Changes audited | Yes, by the platform owner (US-LGN01-005) |
| CD-08 | A wrong sign-in never shows whether the account exists | Same status, text and body shape for unknown name, wrong password and locked account; attempts-left for an unknown name counted per name | No (fixed rule) |
| CD-09 | Sign-in request limits | Step 1: 30 a minute per source, 5 a minute per user name. Step 2: 10 a minute per source. Store down means refuse (503) | Planned (EPIC-PLT-05) |
| CD-10 | Alert on failed administrator sign-ins | More than 10 in 5 minutes (overall alert: more than 30 in 5 minutes) | Planned (EPIC-PLT-05) |
| CD-11 | Order of the sign-in work | Unlock by an administrator and ending an earlier session come in later sprints, not in R29 | - |
| CD-12 | Invitation link without the mail service for now | The one-time link goes to a sender function (host console) until the mail service is built (planned S120/S121) | - |
| CD-13 | Address of the sign-in page | The page is `/login`; the browser uses `/admin/v1/auth/login` and `/admin/v1/auth/code` (the older `sign-in` and `second-factor` paths are retired) | - |
| CD-14 | Short code length | 2 to 8 letters or digits (the server and the form hold the same limit) | - |
| CD-15 | Role after a page load | The console asks the server who the signed-in person is after every load; buttons hidden by role are a convenience, the server decides | - |
| CD-16 | Task bundling (A1): no bundling | One card a task, 10 tasks a sprint, 2 sprints a release stays; the customer sees a demo after every sprint (the way the earlier IPL project ran its releases) | - |
| CD-17 | Metering (B1): calls counted | Verify and identify count when the comparison runs; enrolment is free; refused or replayed calls are not counted | Yes, by the platform owner (PLT-03) |
| CD-18 | Enrolment limits (B2) | Enrolment has its own limits, kept as platform settings | Yes |
| CD-19 | Rate limits (B3) | 600 a minute per key; failed-key block 20 in 5 minutes; kept as platform parameters | Yes |
| CD-20 | Hosting and mail (E4, mail) | Deepmindz hosts the solution; Deepmindz IT holds the production secrets and supplies the mail provider details (`SMTP_*`, `CONSOLE_BASE_URL`) | - |
| CD-21 | Customer items (C1, C2, D1, D2) | C1 small consented photo set; C2 one-page question sheet for ABC with a gate fallback that fails closed; D1 guard at the gate first; D2 device camera and USB first | - |
| CD-22 | Housekeeping (E1 to E3) | E1 `git init` only on the owner's explicit word; E2 temp files are listed first and deleted only on a yes; E3 keep our lint script and book one half-day for walk-throughs and reviews | - |
| CD-23 | R42 scope | Unlock of a locked account, the locked-only-Super-Administrator case (TBD-LGN01-08), suspend / reactivate / offboard a tenant, the Limits page | - |

Working values not yet confirmed are in HLD Appendix E.2 (WV-01 onward) and the open questions are in `ToDo/DECISIONS-PENDING.md`.
