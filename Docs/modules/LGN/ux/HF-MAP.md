# HF-MAP — LGN (high-fidelity mock-up to application screen)

| | |
|---|---|
| Step | S31 check-hf-fidelity, step 1 (inventory) |
| Date | 6 Dec 2026 |
| Status | Inventory only. No screen is built yet, so no pixel comparison has run. |

| HF file | Folder | Epic | Application route | States (data-view) | Test ids to write |
|---|---|---|---|---|---|
| HF-LGN-01-admin-login.html | 01-Login | EPIC-LGN-01 | `/login` | main, account-locked, code-step, first-time-second-factor-set-up, forgot-password, session-expired, set-password, sign-in-error | UX-LGN01-main, UX-LGN01-account-locked, UX-LGN01-code-step, UX-LGN01-first-time-second-factor-set-up, UX-LGN01-forgot-password, UX-LGN01-session-expired, UX-LGN01-set-password, UX-LGN01-sign-in-error |

## Coming-soon register

Every screen above is Coming soon: its page file exists only as pseudo-code in the LLD; no front-end project (package.json) exists yet. Rows move out of this register when the screen is built and its UX test passes.

| HF file | Reason not built | Planned in |
|---|---|---|
| HF-LGN-01-admin-login.html | front-end project and screen not yet built | first front-end sprint (after S02 SEC-01) |

## Checks still to run per screen

- Port the CSS with `port_hf_css.py` (once, first front-end sprint).
- Write the UX spec from `templates/ux-compare.ts`; desktop 1440x900 and mobile 390x844; diff limit 24 per channel, 0.5 percent of pixels.
- Save evidence under `docs/releases/R<n>/sprints/S<nn>/test-results/ux/<date>/`.
- UX decisions are named `UX-ACC-nn · <screen> (<HF id>)`.
