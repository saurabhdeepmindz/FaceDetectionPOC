# Tasks R91 / S182 - Metrics route and monitoring hook-up

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R91 as you recommend".

- [x] Task 1: Baseline: run every test of S01 to S181 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of S181.
  - Completed: 2026-12-10 - baseline = S181 closing

- [x] Task 2: Metrics figures: request counter and time by route template, call counter by kind and outcome, stage time histogram, spoof refusals by code (`MetricsService.observe_request`, `observe_call`) (P0)  [US-API06-003]
  - Tests first: `test_metrics_route_figures.py` (`TC-API06-003-P01`..`P03`), `test_call_record_service.py` (`P05`)
  - Files: `metrics_service.py`, `call_record_service.py`, `pipeline_wiring.py`, `real_guards.py`
  - Acceptance: fixed labels only; unknown stage names become other; a recording failure never fails a call.
  - Completed: 2026-12-10 - built

- [x] Task 3: `GET /metrics` on both APIs, closed unless a monitoring network or token is set (`MetricsAccessPolicy`, settings `METRICS_ALLOWED_NETWORKS`, `METRICS_TOKEN`), request-counting middleware (P0)  [US-API06-003]
  - Tests first: `test_metrics_route_figures.py` (`TC-API06-003-S01`, `S02`), `test_metrics_route.py` (`S03`, `P04`, `S04`)
  - Files: `metrics_access_policy.py`, `metrics_router.py` (both apps), `request_metrics_middleware.py` (both apps), `main.py` (both apps), `security_settings.py`, `.env.example`
  - Acceptance: 403 from outside; the token opens it; no tenant, key or person in the text.
  - Completed: 2026-12-10 - built

- [x] Task 4: Runbook METRICS.md (what is counted, who may read, a scrape job, first alerts) (P1)  [US-API06-004]
  - Tests first: none
  - Files: `Docs/runbook/METRICS.md`
  - Acceptance: an operator can hook up the monitoring system from this page.
  - Completed: 2026-12-10 - written

- [x] Task 5: Regression, release gate and release note (RELEASE.md and RELEASE.html) (P0)  [none]
  - Tests first: none
  - Files: `Docs/releases/R91/`
  - Acceptance: all gates clean; release note written and rendered.
  - Completed: 2026-12-10 - closing: backend 3851, Vitest 1337, Playwright 290, PostgreSQL 84
