# Release R115 - Setup script: Docker install, swap size and tunnel on request

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**. Change request: CR-FDAPI-0002 (gap A13 (completion)). Built after the owner asked for the partly built P2 and P3 items to be completed.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API08-017 | Setup script: Docker install, swap size and tunnel on request | S229, S230 |

Requirement (FRD v0.10, Suggested until ABC confirms):
- FR-040.6: The one-server setup script shall, only when asked for with a flag, install Docker from the distribution's packages, make a swap file of a chosen size and register a Cloudflare tunnel from a token file; without a flag it shall do none of these.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S229 | Tests first and the building | 3 | **Done 11 December 2026** |
| S230 | Gate and close | 3 | **Done 11 December 2026** |

## What changed
The setup script from R113 only checked for Docker, made a 2 GB swap file and never touched a tunnel. It now has three opt-in flags: --install-docker (Debian or Ubuntu, root, distribution packages), --swap-gb N (1 to 64) and --tunnel (a Cloudflare tunnel; needs cloudflared installed and a token file; the token is never printed). Without a flag it does exactly what it did before. Every flag shows its step in a dry run and changes nothing there.

- Tests first: dry run without flags shows none of the three steps, dry run with all flags shows them and changes nothing, bad options refused, a real tunnel run needs the program and a token file
- Flag handling and the three steps in the script; header comment updated
- Runbook SINGLE-SERVER.md updated

Files: source-code/scripts/deploy/server_setup.sh; backend/scripts/test_server_setup_script.py; Docs/runbook/SINGLE-SERVER.md

## Recommendations this release is built on
- R-18 The tunnel is built because the owner asked for the partly built item to be completed. It is opt-in, uses the customer's own Cloudflare token file, and the script never installs cloudflared itself. This replaces R-14 (no third-party tunnel) only for customers who ask.
- R-19 Docker is installed only from the distribution's own packages (docker.io and docker-compose-v2), never from a downloaded script.

## Not in this release
- Threshold tuning on ABC pictures (A5): still pending.

## Open points
- The Docker install and the tunnel registration have not been run on a real Debian or Ubuntu server, nor with a real Cloudflare token; only the refusals, the dry run and the syntax are proved here.
- The tunnel needs a Cloudflare account of the customer; hosting and data stay in India but traffic then passes through Cloudflare (to be written in the privacy statement before use).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3838 passed, 3 xfailed (libs, apps, tests); scripts 237 passed; capture agent 30 (last run R113); structure check passes) |
| Regression of this release | Pass (8 new tests in the script suite (14 in all); the script was run in dry-run mode with every flag on this PC) |
| Security (S) cases | Pass (secrets scan, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Last run in R105; no database or migration change |
| Vitest and Playwright | Not re-run (no console change) |
| Real models and real people | Not run on real attack material or real flash captures |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (11 December 2026) |
