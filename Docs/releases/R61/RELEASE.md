# Release R61 - Admin application, part 32 (EPIC-PLT-01, EPIC-TEN-09): written reason for every tenant status change, roles note

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R61 as you recommend". Only items that do not wait for an owner answer are built; the rest of the open points are in `Docs/releases/planned/OPEN-DECISIONS-AND-RECOMMENDATIONS-v0.1.md`.

| Story | Title | Sprints |
|---|---|---|
| US-PLT01-008 | Suspend or reactivate a tenant in a dialog that asks for a reason | S121, S122 |
| US-PLT01-009 | Offboard a tenant: cannot be undone, reason, short code typed again | S121, S122 |
| US-TEN09-014 | Roles note on the Tenant Users page | S122 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S121 | Reason required and kept in the audit entry (back end) | 6 | **Done 2026-12-08** (backend 3536, PostgreSQL 58) |
| S122 | Reason dialog, offboard wording, roles note, browser tests | 6 | **Done 2026-12-08** (Vitest 1156, Playwright 246) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Reason for every status change:** Suspend, Reactivate and Offboard open one dialog that asks a question, requires a written reason (3 to 300 characters) and, for an offboard, the short code typed again. Cancel sends nothing. The server refuses a missing, short or long reason (400) and keeps the reason in the audit entry next to who and when.
2. **Offboard wording:** the dialog says it cannot be undone, that face templates and API keys are deleted and that the usage record is kept for the agreed period.
3. **Roles note:** the Tenant Users page says what each role may do (Administrator changes settings; Viewer reads Dashboard, Usage, Audit log and Accuracy and speed and changes nothing).

## Also in this cut (documents, no code)
- **EPIC-PLT-05 stories** (15): tenant parameters edited by the Tenant Administrator, approved by the Platform administrator, every step audited. `Docs/modules/PLT/stories/EPIC-PLT-05-tenant-parameters-with-approval/STORIES-PLT-05-v0.1.md`.
- **Device access design:** how many kinds of device sign in (USB camera first), the patterns used, a device registry and a new epic EPIC-API-10. `Docs/modules/API/DEVICE-ACCESS-DESIGN-v0.1.md`.
- **Decisions and recommendations** for every open epic, for the owner's review. `Docs/releases/planned/OPEN-DECISIONS-AND-RECOMMENDATIONS-v0.1.md`.

## What running the code found
- The old status call sent no reason, so every earlier test of suspend, reactivate and offboard had to send one; the call without a reason is now a 400.
- The old offboard box and the new dialog had different test ids; the look test followed the new one (`status-dialog`).

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 27.

## Open points
- **Owner decisions to confirm (suggested):** the reason is required for all three steps, 3 to 300 characters; the wording of the dialogs; the roles note appears on the tenant list only. Still open: the 12-month keep period of the usage record (TBD-PLT01-01). All earlier decisions are collected, with recommendations, in `OPEN-DECISIONS-AND-RECOMMENDATIONS-v0.1.md`.
- Not built: a history list of status changes on the tenant page; the test packs of PLT-01 and TEN-09.
- **Device API:** key check and pipelines (the real picture models and ABC photos); mail provider settings (the SMTP login is still refused with 535).
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- Wording `[S]` goes to ABC for confirmation.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3536 passed, 0 skipped, 3 xfailed; Vitest 1156) |
| Regression of this release | Pass (Playwright 246 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; only a Super Administrator changes a status, a Support or tenant person is refused, no session 401, the reason is stored and shown as text) |
| PostgreSQL 16 run (PA-01) | Pass (58 passed, the audit row holds the reason) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
