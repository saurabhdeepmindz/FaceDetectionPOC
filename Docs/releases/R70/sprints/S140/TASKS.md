# Tasks R70 / S140 - Smoke run, run guide and the epic map

Version 0.1 - cut 9 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-09)**; `/dev` takes the first open task. Proof and documents of the same release.

- [x] Task 1: Baseline: run every test of S01 to S139 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S139.
  - Completed: 2026-12-09 - baseline = S139 closing (backend 3643, Vitest 1267, Playwright 275)

- [x] Task 2: Certificate script and the production overlay (TLS to PostgreSQL and Redis, production profile) (P0)  [US-API08-001]
  - Tests first: `test_deploy_files.py` (`TC-API08-001-J11` to `J16`)
  - Files: `scripts/deploy/make_tls.sh`, `docker-compose.production.yml`, `.gitignore`, `.dockerignore`
  - Acceptance: the certificates folder is mounted read-only and never committed or copied into an image.
  - Completed: 2026-12-09 - overlay and script

- [x] Task 3: Health check and the console reach the admin API in production (HTTPS is checked by the admin API) (P0)  [US-API08-001]
  - Tests first: `test_deploy_files.py` (`TC-API08-001-J16`); Docker run
  - Files: `docker-compose.deploy.yml`
  - Acceptance: the container check passes; a call without the https header is refused; with it the call works.
  - Completed: 2026-12-09 - fixed address for the console; health check sends the header; found in the first production run

- [x] Task 4: Production run on Docker with a private authority: start, migrations over verify-full, TLS seen on the connection, Redis keys, refusal without https (P0)  [US-API08-001]
  - Tests first: manual run, `test-results/production-smoke.txt`
  - Files: none
  - Acceptance: all four services healthy in the production profile.
  - Completed: 2026-12-09 - run on this machine with throwaway values

- [x] Task 5: Guide section 8 rewritten; regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `DEPLOY-ADMIN.md`, `Docs/releases/R70/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-09 - closing: Vitest 1267, Playwright 275 passed + 2 known failures + 1 skipped; Go
