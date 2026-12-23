# Tasks R133 / S258

Version 0.1 - cut 23 December 2026. Status: **In progress**.

- [ ] Task 1: Write the tests first: catalogue (five entries, ranges equal the group ranges, floor 45), migration 0039, parameter store mirror, policy view with nine fields, gate profile with tenant limits, saved-policy reader (check and frame guide), floor setting (P0)  [US-TEN06-014, US-PLT05-021, US-API04-005, US-API03-005]
  - Acceptance: the new tests fail for the right reason on the R132 code
  - Files: libs/parameters, libs/policy, libs/pipeline, apps/recognition_api/runtime, config (test_*.py)

- [ ] Task 2: Add the floor setting and the five catalogue entries (P0)  [US-PLT05-021, US-API03-005]
  - Acceptance: catalogue and policy ranges tests pass; floor read from FDAPI_POLICY_LIVENESS_FLOOR_PCT, default 45, 30 to 58
  - Files: config/policy.py, libs/parameters/policies/parameter_catalogue_policy.py, libs/policy/models/policy_values_model.py

- [ ] Task 3: Migration 0039 and the parameter store mirror (P0)  [US-TEN06-014]
  - Acceptance: five nullable columns; an approved value lands in its column; the four older keys are untouched; downgrade drops the columns
  - Files: migrations/versions/0039_tenant_gate_limits.py, libs/parameters/repositories/parameter_store/database.py

- [ ] Task 4: Policy values, repository and view with nine fields (P0)  [US-TEN06-014]
  - Acceptance: `GET /admin/v1/policy` returns nine values, defaults and ranges; NULL shows the standard
  - Files: libs/policy (model, policy, repository, service), apps/admin_api/schemas/policy

- [ ] Task 5: Use the tenant limits in the gate of the device API and the console enrolment (P0)  [US-API04-005]
  - Acceptance: a saved per-axis limit loosens the gate; a group limit still wins; no saved limit gives R132 behaviour
  - Files: libs/pipeline/policies/gate_profile_policy.py, apps/recognition_api/runtime/saved_policy_reader.py, apps/admin_api/composition/enrolment_composition.py

- [ ] Task 6: Run the back-end tests, lint, types and the structure check (P0)  [US-TEN06-014]
  - Acceptance: `make check` clean for the back end
  - Files: none
