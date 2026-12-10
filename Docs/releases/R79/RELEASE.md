# Release R79 - Invitation e-mail: new senders and a resend button (EPIC-PLT-01)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)** for the code; **mail from Railway is not working yet** (see Open points).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-PLT01-003 | Invitation and reset e-mail through Resend or SendGrid over HTTPS, otherwise SMTP | S157 |
| US-PLT01-011 | Send invitation again from the tenant page | S158 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S157 | SendGrid and Resend senders, the chooser, settings | 4 | **Done 2026-12-09** (backend 3730) |
| S158 | Resend button on the tenant page, mail wait, close | 4 | **Done 2026-12-09** (Vitest 1313, Playwright 286, PostgreSQL 80) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Sender choice:** if `RESEND_API_KEY` is set the console mail goes through Resend; else if `SENDGRID_API_KEY` is set, through SendGrid; else SMTP as before. Both use HTTPS (port 443), so the host's SMTP block does not matter. Keys are secret settings and are never logged.
- **Tenant page:** a new **Invitation** card with **Send invitation again** for a Super Administrator on a tenant that is not offboarded. It says sent, already accepted, or not sent. Before, the button existed only on the page right after creating a tenant.
- **Railway:** the mail wait was raised from 5 to 20 seconds (`OUTSIDE_CALL_TIMEOUT_SECONDS`); a stale SendGrid key was removed so it cannot override SMTP.

## What was found about the mail
| Route tried | Result |
|---|---|
| Office 365 SMTP from Railway (Hobby, then Pro plan) | Still "did not answer in time", also with a 20 s wait |
| SendGrid | Key and sender valid, but the account has no credits ("Maximum credits exceeded") |
| Resend | Key valid; refused because `deepmindz.co` is not verified in Resend |

## Client UAT
Create a tenant or open a tenant page and press **Send invitation again**; the administrator receives the mail once mail works.

## Open points
- **Mail from Railway:** not working. The fix is on the owner's side: add the Resend DNS records for `deepmindz.co` and press Verify; then set `RESEND_API_KEY` on the Railway admin API and redeploy (no code change).
- **Not measured:** accuracy and spoof detection on ABC pictures; **not built:** saved-policy reader, standalone live-person and inspect-frame routes; real models on Railway; legal confirmation of model licences.
- **Deferred by the owner:** reset to default, a value per group, checks reading the saved values with the 30-second delay.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3730 passed, 0 skipped, 3 xfailed; Vitest 1313) |
| Regression of this release | Pass (Playwright 286 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; keys are secret settings; a refused send is never a fault) |
| PostgreSQL 16 run (PA-01) | Pass (80 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
