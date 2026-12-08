# HF-MAP — TEN (high-fidelity mock-up to application screen)

| | |
|---|---|
| Step | S31 check-hf-fidelity, step 1 (inventory) |
| Date | 6 Dec 2026 |
| Status | Inventory only. No screen is built yet, so no pixel comparison has run. |

| HF file | Folder | Epic | Application route | States (data-view) | Test ids to write |
|---|---|---|---|---|---|
| HF-TEN-03-tenant-dashboard.html | 03-Tenant-Admin | EPIC-TEN-01 | `/dashboard` | main, no-data-yet, table-view | UX-TEN03-main, UX-TEN03-no-data-yet, UX-TEN03-table-view |
| HF-TEN-09-employee-list.html | 03-Tenant-Admin | EPIC-TEN-02 | `(tenant) employees (LLD page path not named)` | main, empty-list | UX-TEN09-main, UX-TEN09-empty-list |
| HF-TEN-10-employee-photo-upload.html | 03-Tenant-Admin | EPIC-TEN-03 | `(tenant) employee photo upload (path not named)` | main, large-upload, upload-in-progress | UX-TEN10-main, UX-TEN10-large-upload, UX-TEN10-upload-in-progress |
| HF-TEN-11-sites-and-groups.html | 03-Tenant-Admin | EPIC-TEN-04 | `(tenant) sites and groups (path not named)` | main, empty-list | UX-TEN11-main, UX-TEN11-empty-list |
| HF-TEN-12-api-keys.html | 03-Tenant-Admin | EPIC-TEN-05 | `/sitesandkeys/apikeys` | main, empty-list | UX-TEN12-main, UX-TEN12-empty-list |
| HF-TEN-13-match-strictness-and-policy.html | 03-Tenant-Admin | EPIC-TEN-06 | `/policy/matchpolicy` | main | UX-TEN13-main |
| HF-TEN-14-audit-log-viewer.html | 03-Tenant-Admin | EPIC-TEN-07 | `/monitoring/auditlogs` | main, no-results | UX-TEN14-main, UX-TEN14-no-results |
| HF-TEN-15-tenant-usage.html | 03-Tenant-Admin | EPIC-TEN-08 | `/monitoring/tenantusage` | main, no-usage-yet | UX-TEN15-main, UX-TEN15-no-usage-yet |
| HF-TEN-16-tenant-users-and-roles.html | 03-Tenant-Admin | EPIC-TEN-09 | `/users/tenantusers` | main, invite-pending | UX-TEN16-main, UX-TEN16-invite-pending |
| HF-TEN-17-accuracy-and-speed-dashboard.html | 03-Tenant-Admin | EPIC-TEN-10 | `/monitoring/accuracy` | main, evaluation-older-than-90-days, no-evaluation-run-yet, table-view | UX-TEN17-main, UX-TEN17-evaluation-older-than-90-days, UX-TEN17-no-evaluation-run-yet, UX-TEN17-table-view |

## Coming-soon register

Every screen above is Coming soon: its page file exists only as pseudo-code in the LLD; no front-end project (package.json) exists yet. Rows move out of this register when the screen is built and its UX test passes.

| HF file | Reason not built | Planned in |
|---|---|---|
| HF-TEN-03-tenant-dashboard.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-TEN-09-employee-list.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-TEN-10-employee-photo-upload.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-TEN-11-sites-and-groups.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-TEN-12-api-keys.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-TEN-13-match-strictness-and-policy.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-TEN-14-audit-log-viewer.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-TEN-15-tenant-usage.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-TEN-16-tenant-users-and-roles.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-TEN-17-accuracy-and-speed-dashboard.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |

## Checks still to run per screen

- Port the CSS with `port_hf_css.py` (once, first front-end sprint).
- Write the UX spec from `templates/ux-compare.ts`; desktop 1440x900 and mobile 390x844; diff limit 24 per channel, 0.5 percent of pixels.
- Save evidence under `docs/releases/R<n>/sprints/S<nn>/test-results/ux/<date>/`.
- UX decisions are named `UX-ACC-nn · <screen> (<HF id>)`.
