# Release R113 - Extra metrics and the one-server setup script

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (10 December 2026)**. Change request: CR-FDAPI-0002 (gap A12, A13, priority P3 of the gap analysis). Built while the owner was away, on the recommendations the owner accepted by default (`Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md`).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API06-012, US-API08-017 | Extra metrics and the one-server setup script | S225, S226 |

Requirements (FRD v0.10, Suggested until ABC confirms):
- FR-025.4: The service shall count presence-gate refusals by reason, spoof refusals by live-person tier, and head-turn challenges asked and failed.
- FR-040.5: The operator shall have a one-server setup script that makes private secrets and certificates and prints the start commands, without installing software, opening a port or starting a tunnel.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S225 | Tests first and the building | 4 | **Done 10 December 2026** |
| S226 | Gate and close | 3 | **Done 10 December 2026** |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
Three new Prometheus figures help tune the limits: `fdapi_roaming_refusals_total{code}` (presence-gate refusals), the spoof counter now has a `tier` label (single, burst, infrared) and `fdapi_head_turn_challenges_total{event}` (asked, failed). `scripts/deploy/server_setup.sh` prepares a single on-premise server: checks Docker, adds swap as root, writes a private `.env.deploy` with fresh random secrets (never overwriting one), makes the certificates and prints the start commands; it starts nothing, opens no port and installs no tunnel.

- Tests first: gate refusals counted by code, spoof tier label, head-turn events, other codes add nothing; script refusals, dry run changes nothing, existing settings never replaced, no install or tunnel commands in the script
- `MetricsService`: `fdapi_roaming_refusals`, `tier` label on `fdapi_spoof_refusals`, `fdapi_head_turn_challenges`; `Docs/runbook/METRICS.md` updated
- `scripts/deploy/server_setup.sh` with `--dry-run`; run for real in a scratch folder: the secrets file was written with a 32-byte cipher key, a 64-character audit key and no empty secret
- Runbook `Docs/runbook/SINGLE-SERVER.md`

LLD: `Docs/modules/` (v0.2 change list of EPIC-API-06, EPIC-API-08). Stories and test cases: `Docs/modules/API/stories/STORIES-ADDENDUM-R108-R113-v0.1.md`.

## Recommendations this release is built on (accepted by default)
- R-14 No third-party tunnel in the setup script: data stays on the India-hosted server; a tunnel is a separate decision
- R-15 The setup script never installs software or opens a port and never overwrites an existing settings file

## Not in this release
- Threshold tuning on ABC's own pictures (A5): there are no ABC pictures yet; the values above are defaults. A first check on four real pictures of the owner is in `Docs/reports/LOCAL-PICTURE-CHECK-2026-12-10.md`.

## Open points
- The tier label of a spoof refusal is derived from its reason code (the call record does not carry the tier)
- The setup script was not run on a real server (none yet) and does not install Docker or a reverse proxy
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3807 passed, 3 xfailed (libs, apps, tests); scripts 229 passed; capture agent 30 passed; structure check passes; the full suites were run once at the end of R113 and the new tests of each release were run when it was built) |
| Regression of this release | Pass (observability and scripts suites passed) |
| Security (S) cases | Pass (secrets scan, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Last run in R105 (101 passed); no database or migration change in this release |
| Vitest and Playwright | Not re-run (no console change in R108 to R113) |
| Real models and real people | Run only on four pictures of the owner (see above); not on ABC's people or on real attack material |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (10 December 2026) |
