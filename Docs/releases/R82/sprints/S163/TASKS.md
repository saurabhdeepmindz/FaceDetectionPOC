# Tasks R82 / S163 - Models and parameters route

Version 0.1 - cut 10 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Status: **Done (2026-12-10)**; `/dev` takes the first open task. Cut by the owner's instruction "go R82 as per your recommendation".

- [x] Task 1: Baseline: run every test of S01 to S162 (P0)  [none]
  - Tests first: none
  - Files: none
  - Acceptance: the counts equal the closing counts of R81.
  - Completed: 2026-12-10 - baseline = R81 closing

- [x] Task 2: Model catalogue: the four models (job, version, licence, source, SHA-256) and the default parameters read from the settings (P0)  [US-PLT05-001]
  - Tests first: `test_models_router.py` (`TC-PLT05-001-J01`, `J02`, `P01`, `S02`)
  - Files: `model_catalogue_service.py`
  - Acceptance: no figure typed twice; the list equals the manifest and the build list.
  - Completed: 2026-12-10 - built

- [x] Task 3: Read-only route GET /admin/v1/platform/models for both platform roles; the switch PIPELINE_STAND_INS also set on the admin API (P0)  [US-PLT05-001]
  - Tests first: `test_models_router.py` (`TC-PLT05-001-S01`)
  - Files: `models_router.py`, `models_composition.py`, `main.py`, `console_routes.py`, `docker-compose.deploy.yml`
  - Acceptance: 401 without a session, 403 for a tenant person, never cached.
  - Completed: 2026-12-10 - built
