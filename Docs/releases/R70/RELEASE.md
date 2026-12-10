# Release R70 - Production hardening of the admin application (EPIC-SEC-01, EPIC-API-08)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
The plan said "fixes from the test round and TLS hardening". No test round has been held yet, so there were no tester findings; the release is the hardening, and running the production profile found real defects.

| Story | Title | Sprints |
|---|---|---|
| US-SEC01-020 | The database and cache links really use TLS | S139 |
| US-API08-001 | The admin application starts in the production profile on one server | S139, S140 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S139 | TLS mode applied to the database link, certificate authority setting, Redis for the admin API | 5 | **Done 2026-12-09** (backend 3643) |
| S140 | Certificate script, production overlay, production run on Docker, guide, release close | 5 | **Done 2026-12-09** (Vitest 1267, Playwright 275) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## Defects found and fixed
1. **The database TLS mode was never applied.** `DATABASE_SSL_MODE` was read and checked at start-up, but the connection ignored it. Now `verify-full`, `verify-ca` and `require` build a TLS context for every connection (proved on a live PostgreSQL: `pg_stat_ssl` shows ssl on).
2. **The admin API kept its working state in memory only.** Sign-in limits, one-time tokens and revoked-key marks were lost at restart, and the device API could not see a key revoked in the console. With a Redis link set they are kept in Redis (proved: keys appear after a sign-in attempt).
3. **The production start failed its own health check.** The admin API refuses calls that do not arrive over HTTPS, including the container check and the console-to-API call. Fixed with a health check that sends the HTTPS header and a fixed, trusted console address on the compose network.

## What it does
- `bash scripts/deploy/make_tls.sh` makes a private authority and the PostgreSQL and Redis certificates; a company authority can replace them.
- `docker-compose.production.yml` (with the base file) turns on TLS in PostgreSQL and Redis, runs the migrations with `verify-full`, and starts the admin API with `ENVIRONMENT=production`, which refuses to start while any setting is open.
- `DEPLOY-ADMIN.md` section 8 describes the steps and the HTTPS rule for the reverse proxy.

## Client UAT
`Docs/runbook/DEPLOY-ADMIN.md` sections 4 and 8; `RUN-LOCAL.md` step 35 on the production start.

## Open points
- **Test round:** still to be held by you; its findings become the next fix release.
- **Mail:** SMTP login still refused with 535 (Deepmindz IT).
- **Hosting:** provider, region and certificate owner undecided (API-08-007). Redis has no password (private network, TLS only).
- **Not tested here:** an HTTPS reverse proxy in front of the console; renewal of the certificates; the device API in production.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3643 passed, 0 skipped, 3 xfailed; Vitest 1267) |
| Regression of this release | Pass (Playwright 275 passed, 2 known failures of standard-error.spec.ts, 1 skipped; production-profile Docker run) |
| Security (S) cases | Pass (gates clean, npm audit 0; certificates never in an image or in version control; a non-HTTPS call is refused) |
| PostgreSQL 16 run (PA-01) | Pass (73 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
