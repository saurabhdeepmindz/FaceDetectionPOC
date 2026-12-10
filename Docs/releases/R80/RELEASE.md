# Release R80 - One-time invitation link without e-mail (EPIC-PLT-01)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-PLT01-015 | A Super Administrator makes a one-time invitation link and hands it over without e-mail | S159, S160 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S159 | The route, the service and the audit entry | 3 | **Done 2026-12-09** (backend 3734) |
| S160 | The button on the tenant page, the hand-over guide, close | 3 | **Done 2026-12-09** (Vitest 1322, Playwright 288, PostgreSQL 80) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Route:** `POST /admin/v1/tenants/{id}/invitation/link` (Super Administrator only, never cached). It cancels the older open link, makes a new one valid for 7 days, and returns the console link once. The token is stored only as a hash, as before. `409 ALREADY_ACCEPTED` once the password is set; `404` if the tenant has no first administrator.
- **Console:** the tenant page Invitation card has **Make invitation link**, then the link in a read-only box with **Copy link** and **Hide link**. The link lives in the page's memory only. The page accepts only an http or https address from the server.
- **Audit:** every link made writes `invitation_link_shown` to the Action Log with the actor and the tenant, never the token.
- **Why a link and not a password:** the administrator still chooses their own password and registers the second factor; the platform never holds a password it should not know. Guide: `Docs/runbook/TENANT-HANDOVER-WITHOUT-EMAIL.md`.
- The route exists only when the console address (`CONSOLE_BASE_URL`) is set, as the mail does.

## Client UAT
Create a tenant, open it, make the link, open it in a private window and set a password with the second factor.

## Open points
- **Mail from Railway:** still not working (waits for the Resend domain DNS of `deepmindz.co`); not blocking, the link replaces it.
- **Not measured:** accuracy and spoof detection on ABC pictures; **not built:** saved-policy reader, standalone live-person and inspect-frame routes; real models on a server or Railway; legal confirmation of model licences.
- **Owner decisions of 9 December 2026:** the TBD-PLT02 defaults were accepted (reply code RATE_LIMIT_EXCEEDED; warn at 80 per cent, stop at 100; console flag for warnings; two capabilities off by default; limits apply from the next request). Hosting: India, near New Delhi (AWS Mumbai preferred for production).
- **Deferred by the owner:** reset to default, a value per group, checks reading the saved values with the 30-second delay.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3734 passed, 0 skipped, 3 xfailed; Vitest 1322) |
| Regression of this release | Pass (Playwright 288 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; Super Administrator only; no token in the audit entry or a log; only a web address is shown) |
| PostgreSQL 16 run (PA-01) | Pass (80 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
