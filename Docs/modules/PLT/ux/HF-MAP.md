# HF-MAP — PLT (high-fidelity mock-up to application screen)

| | |
|---|---|
| Step | S31 check-hf-fidelity, step 1 (inventory) |
| Date | 6 Dec 2026 |
| Status | Inventory only. No screen is built yet, so no pixel comparison has run. |

| HF file | Folder | Epic | Application route | States (data-view) | Test ids to write |
|---|---|---|---|---|---|
| HF-PLT-02-platform-overview.html | 02-Platform-Super-Admin | EPIC-PLT-03 | `/overview` | main, no-tenants-yet | UX-PLT02-main, UX-PLT02-no-tenants-yet |
| HF-PLT-04-tenant-list-and-status.html | 02-Platform-Super-Admin | EPIC-PLT-01 | `/tenants/tenantlist` | main, empty-list | UX-PLT04-main, UX-PLT04-empty-list |
| HF-PLT-05-create-tenant.html | 02-Platform-Super-Admin | EPIC-PLT-01 | `/tenants/tenantlist` | main, duplicate-short-code, tenant-created, validation-errors | UX-PLT05-main, UX-PLT05-duplicate-short-code, UX-PLT05-tenant-created, UX-PLT05-validation-errors |
| HF-PLT-06-tenant-limits-and-features.html | 02-Platform-Super-Admin | EPIC-PLT-02 | `/tenants/tenantlimits/[tenantId]` | main, saved, unsaved-changes | UX-PLT06-main, UX-PLT06-saved, UX-PLT06-unsaved-changes |
| HF-PLT-07-platform-usage-report.html | 02-Platform-Super-Admin | EPIC-PLT-03 | `/overview` | main, no-data-for-period | UX-PLT07-main, UX-PLT07-no-data-for-period |
| HF-PLT-08-platform-administrator-users.html | 02-Platform-Super-Admin | EPIC-PLT-04 | `/administration/platformusers` | main, invite-pending | UX-PLT08-main, UX-PLT08-invite-pending |

## Coming-soon register

Every screen above is Coming soon: its page file exists only as pseudo-code in the LLD; no front-end project (package.json) exists yet. Rows move out of this register when the screen is built and its UX test passes.

| HF file | Reason not built | Planned in |
|---|---|---|
| HF-PLT-02-platform-overview.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-PLT-04-tenant-list-and-status.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-PLT-05-create-tenant.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-PLT-06-tenant-limits-and-features.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-PLT-07-platform-usage-report.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |
| HF-PLT-08-platform-administrator-users.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |

## Checks still to run per screen

- Port the CSS with `port_hf_css.py` (once, first front-end sprint).
- Write the UX spec from `templates/ux-compare.ts`; desktop 1440x900 and mobile 390x844; diff limit 24 per channel, 0.5 percent of pixels.
- Save evidence under `docs/releases/R<n>/sprints/S<nn>/test-results/ux/<date>/`.
- UX decisions are named `UX-ACC-nn · <screen> (<HF id>)`.
