# Release R69 - Deployment readiness of the admin application (EPIC-API-08, single-server form)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
Everything needed to put the built admin application on a server: container images for the admin API and the console, one compose file, a liveness route, a settings file with names only, a run guide, a smoke checklist and a map of the epics to releases and sprints with priority. No admin feature was added.

| Story | Title | Sprints |
|---|---|---|
| US-API08-001 | The admin application runs from one command on one server (single-server form) | S137, S138 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S137 | Liveness route, backend image for the admin API, console image, deployment compose | 5 | **Done 2026-12-09** (backend 3629) |
| S138 | Docker smoke run, run guide, epic map, release close | 5 | **Done 2026-12-09** (Vitest 1267, Playwright 275) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **One command:** `docker compose -f docker-compose.deploy.yml --env-file .env.deploy up -d --build` starts PostgreSQL 16 with pgvector, Redis, the migrations (run once, to 0031), the admin API and the console. The admin API waits for the migrations; the console waits for a healthy admin API.
2. **Safe by default:** only the console and the admin API are published, on 127.0.0.1, for an HTTPS reverse proxy; both images run as a user without administrator rights; documentation pages are closed; every secret is a name read from `.env.deploy`, which is kept out of version control and out of the images.
3. **A liveness route:** `GET /health/live` on the admin API (it was on the public list but no route answered it).
4. **First Super Administrator:** `seed_platform_admin.py` is in the image; it prints a one-time set-up address, so the first sign-in works before mail is set up.
5. **The run guide:** `Docs/runbook/DEPLOY-ADMIN.md` (settings, start, smoke, first admin, daily operation, backup, hardening, limits) and `RUN-LOCAL.md` step 35.
6. **The epic map:** `Docs/releases/planned/EPIC-RELEASE-SPRINT-MAP.md` with Priority 1 and 2 and the sequence R69 to R76.

## Proof
The stack was built and run on this machine with throwaway values (`test-results/deploy-smoke.txt`): all services healthy, database at 0031, health 200, console 200 with the security headers, documentation 404, the console reached the admin API, the first-admin address printed, removed again.

## Client UAT
See `Docs/runbook/DEPLOY-ADMIN.md` section 4 and `RUN-LOCAL.md` step 35.

## Open points
- **Mail:** the SMTP login is refused with 535 (Deepmindz IT). Until it works only the first Super Administrator can sign in.
- **Profile:** the server starts in the development profile because PostgreSQL and Redis have no TLS on the private network. Before real customer data: TLS on both and `ENVIRONMENT=production` (guide section 8; planned for R70).
- **Hosting:** provider, region and HTTPS certificate owner are not decided (API-08-007). This release is the single-server form only.
- **Not covered:** the device (recognition) API container for production; it waits for the real models.
- **Not run here:** the Docker smoke run used the development profile and plain HTTP on 127.0.0.1; no HTTPS reverse proxy was tested.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md` and the map `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3629 passed, 0 skipped, 3 xfailed; Vitest 1267) |
| Regression of this release | Pass (Playwright 275 passed, 2 known failures of standard-error.spec.ts, 1 skipped; Docker smoke run) |
| Security (S) cases | Pass (gates clean, npm audit 0; no secret in the images or the compose file; non-root images; documentation closed) |
| PostgreSQL 16 run (PA-01) | Pass (73 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
