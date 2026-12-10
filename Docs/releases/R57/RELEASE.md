# Release R57 - Admin application, part 28 (EPIC-TEN-06): Match strictness and policy

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R57 as you recommend": the tenant's match strictness and policy page.

| Story | Title | Sprints |
|---|---|---|
| US-TEN06-001 | Read the tenant's four values with their ranges | S113, S114 |
| US-TEN06-002 | Save them | S113, S114 |
| US-TEN06-003 | The allowed ranges are checked by the server | S113 |
| US-TEN06-004 | Every change is recorded with its old and new value | S113 |
| US-TEN06-005 to 010 | The page: values, sliders, messages, Save changes and Cancel | S114 |
| US-TEN06-011 | A Viewer is refused (the design leaves a read-only view open) | S113, S114 |
| US-TEN06-013 | A check reads the saved values | S113 (the reader is built; the pipeline calls it when the device API is wired) |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S113 | Table, ranges rule, store, read, save, change record, check reader, routes, PostgreSQL tests | 10 | **Done 2026-12-08** (backend 3449, PostgreSQL 50) |
| S114 | Reader, service, hook, Match Strictness and Policy page and route, browser and look tests | 10 | **Done 2026-12-08** (Vitest 1102, Playwright 220) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Match Strictness and Policy** (`/policy`): the tenant Administrator reads and changes match strictness (default 0.42), minimum face size (80 px), largest head angle (25 degrees) and the live-person pass mark (0.85), each inside an allowed range.
2. **The server decides.** A value outside the range, not a number, or not whole where it must be is refused; the page says so in words under the field and the ranges are read again.
3. **Every change is recorded** in the audit, one row for each changed value with its old and new value, and a refused save too. Saving the same values changes nothing.
4. **Who:** the tenant Administrator only; a Viewer and platform people are refused (403).

## Important: not reachable in production yet
The device API's real wiring has no key check and no pipelines, so no check reads the saved values yet; `PolicyService.values_for_checks` is ready for it. The page and the store are proved with stand-ins and on PostgreSQL 16.

## What running the code found
- The unit of work turns a database refusal into the generic standard error; the cross-tenant test expects that.
- The audit row names the person by account id; the page shows when the values were changed but not who, until a name lookup exists.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 23.

## Open points
- **Owner decisions to confirm (suggested):** the defaults and ranges (strictness 0.30 to 0.60 is from the page design; face size 40 to 300 px, head angle 5 to 45 degrees and pass mark 0.50 to 0.95 are suggestions; pixels and one angle against the HLD's ratio and three angles; pass mark 0.85 against 0.58); a Viewer sees nothing here (the design offers a read-only view); no Idempotency-Key on the save; the ranges become the platform's once EPIC-PLT-02 has range fields; plus the earlier list: checks kept 92 days, the CSV limits, busiest list of 3 or 5, whole months or dates in the usage report, stop or warn at the allowance (TBD-PLT02-03), the request-limit reply code (TBD-PLT02-01), the capability list (TBD-PLT02-06), the warning channel (TBD-PLT02-05), "applied at once" (TBD-PLT02-15).
- Not built: reset to default, a per-group value, the policy-change section of the Audit Log Viewer, a cache for the check reader.
- **Device API:** key check and pipelines (the real picture models and ABC photos), then a real end-to-end run.
- Mail provider settings (the SMTP login is still refused with 535); removal of an account that has signed in; the platform administrators' action log; removing a person's face data (EPIC-API-07); recognition reading the deactivated state; adopting existing group ids from terminals; report retention and CSV download of the bulk upload; privacy review of the sealed photo slot; ABC's photo sizes against the 50 MB request limit.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- The cache and the export limits are in memory in one API process; two error shapes; the audit is written on its own session.
- Wording `[S]` of the page goes to ABC for confirmation.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md` (tenant dashboard, accuracy and speed dashboard, decision parameters, the rest of platform administrators and tenant users, and the device API real parts).

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3449 passed, 0 skipped, 3 xfailed; Vitest 1102) |
| Regression of this release | Pass (Playwright 220 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; Viewer and platform roles refused, no session 401, another tenant's row hidden by row-level security, ranges decided by the server, values shown as text) |
| PostgreSQL 16 run (PA-01) | Pass (50 passed, includes the policy row) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
