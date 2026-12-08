# Tasks R32 / S64 - Admin console: LGN01-021, PLT01-001, PLT01-002

Version 0.1 - cut 7 December 2026 (at most 10 tasks a sprint, 2 sprints a release). Source LLDs: `docs/modules/API/lld/EPIC-API-0n/` v0.1. Status: **Done 2026-12-07**; `/dev` takes the first open task.

- [x] Task 1: Baseline: run every test of S01 to S63 and the security (S) tests of all earlier sprints; save to `test-results/regression/<date>_baseline/`. (P0)  [none]
  - Acceptance: the counts equal the closing counts of the previous sprint; if not, the sprint stops and the failure is reported.

- [x] Task 2: session-expired.ux.spec.ts (P0)  [ST-LGN01-021-FE-08]
  - Story: US-LGN01-021 Signed-out administrator sees the Session ended page and returns to the same page (v0.1)
  - Tests first: UX-LGN-01-session-expired (the UX spec; write it before the screen cards are closed).
  - Files: `frontend/tests/ux/session-expired.ux.spec.ts` : New
  - Pseudo-code: `frontend/tests/ux/session-expired.ux.spec.ts`
  - Depends on: none
  - Acceptance: The UX test of each state passes (or an accepted difference is recorded); the pseudo-code is copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 3: platform_role_dependency: require_platform_read, require_super_admin (P0)  [ST-PLT01-001-BE-02]
  - Story: US-PLT01-001 Platform administrator reads the tenant list with search and status filter (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-001-J03, TC-PLT01-001-P03. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/apps/admin_api/dependencies/test_platform_role_dependency.py` (no TC id of its own; it carries story US-PLT01
  - Files: `backend/apps/admin_api/dependencies/platform_role_dependency.py` - New (reuses libs/access) [not on disk yet]
  - Pseudo-code: `backend/apps/admin_api/dependencies/platform_role_dependency.py`
  - Security: A01 · AC-SEC-PLT-05-01 · Only a Platform Super Administrator may create, suspend, reactivate or offboard; any other caller is refused on the server and the refusal is written to the audit log; A01 · AC-SEC-PLT-04-01 · The same guard on susp
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S01` of `AC-SEC-PLT-05-01` (kept in the  Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 4: TenantPresenter: present_list_item, present_created (P0)  [ST-PLT01-001-BE-05]
  - Story: US-PLT01-001 Platform administrator reads the tenant list with search and status filter (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-001-J01, TC-PLT01-001-P01. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/apps/admin_api/presenters/tenants/test_tenant_presenter.py` (no TC id of its own; it carries story US-PLT01-0
  - Files: `backend/apps/admin_api/presenters/tenants/tenant_presenter.py` - New [not on disk yet]
  - Pseudo-code: `backend/apps/admin_api/presenters/tenants/tenant_presenter.py`
  - Security: A02 · AC-SEC-PLT-05-07 · The first administrator's name and e-mail are shown only on the platform pages, masked or left out of logs, and the invitation holds no password
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S06` of `AC-SEC-PLT-05-07` (kept in the  Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 5: TenantModel (P0)  [ST-PLT01-001-BE-08]
  - Story: US-PLT01-001 Platform administrator reads the tenant list with search and status filter (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-001-J01, TC-PLT01-001-P01. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/libs/tenants/models/test_tenant_model.py` (no TC id of its own; it carries story US-PLT01-001 and the criteri
  - Files: `backend/libs/tenants/models/tenant_model.py` - New (named in structure) [not on disk yet]
  - Pseudo-code: `backend/libs/tenants/models/tenant_model.py`
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 6: TenantStatus: ACTIVE, SUSPENDED, OFFBOARDED; DeliveryType: CLOUD_HOSTED, ON_PREMISE (P0)  [ST-PLT01-001-BE-09]
  - Story: US-PLT01-001 Platform administrator reads the tenant list with search and status filter (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J05, TC-PLT01-001-P05. Closing card: ST-PLT01-001-BE-13. No unit test of its own (declarations only); covered by the cases above.
  - Files: `backend/libs/tenants/enums/tenant_status_enum.py` - New [not on disk yet]
  - Pseudo-code: `backend/libs/tenants/enums/tenant_status_enum.py`
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built. Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 7: TenantRepository: list_page, get_by_id, get_by_short_code_ci ... (P0)  [ST-PLT01-001-BE-07]
  - Story: US-PLT01-001 Platform administrator reads the tenant list with search and status filter (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-001-J01, TC-PLT01-001-P01, TC-PLT01-001-J02, TC-PLT01-001-P02, TC-PLT01-001-J05, TC-PLT01-001-P05. Closing card: ST-PLT01-001-BE-13. Own unit test beside the code: `backend/libs/tenants/repositories/tenant/test
  - Files: `backend/libs/tenants/repositories/tenant/` - New (named in structure) [not on disk yet]
  - Pseudo-code: `backend/libs/tenants/repositories/tenant/__init__.py`; `backend/libs/tenants/repositories/tenant/contract.py`; `backend/libs/tenants/repositories/tenant/database.py`
  - Security: A03 · AC-SEC-PLT-05-03 · Hostile strings are kept as plain text and no query is altered; A04 · AC-SEC-PLT-05-04 · Two creates with the same short code arrive together and only one succeeds, because of a unique case-insensitive index
  - Depends on: ST-PLT01-001-BE-08; ST-PLT01-001-BE-09
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S03` of `AC-SEC-PLT-05-03` (kept in the  Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 8: CreateTenantSchema: validate_short_code, validate_region_rule, validate_limits ... (P0)  [ST-PLT01-002-BE-02]
  - Story: US-PLT01-002 Platform administrator creates a tenant with limits and a first administrator (v0.1)
  - Tests first: Write first, in the closing card's file: TC-PLT01-002-J01, TC-PLT01-002-P01, TC-PLT01-002-S02, TC-PLT01-002-S03. Closing card: ST-PLT01-002-BE-12. Own unit test beside the code: `backend/apps/admin_api/schemas/tenants/test_create_tenant_schema.py` (no TC id of
  - Files: `backend/apps/admin_api/schemas/tenants/create_tenant_schema.py` - New [not on disk yet]
  - Pseudo-code: `backend/apps/admin_api/schemas/tenants/create_tenant_schema.py`
  - Security: A03 · AC-SEC-PLT-05-02 · Every field of create tenant is checked for type, length, format and range; all wrong fields are named; nothing is saved; A03 · AC-SEC-PLT-05-08 · Line breaks are removed from the administrator e-mail before it is u
  - Depends on: none
  - Acceptance: the code follows the steps and the file limits (250 lines a class, 30 a method); the unit test beside the code and the cases of Test first pass; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; the security test `TC-PLT01-002-S02` of `AC-SEC-PLT-05-02` passes, and ` Security gate of `/dev` (security tests, control check, scan, secrets, findings) passes and results are saved to `test-results/`.

- [x] Task 9: Regression and close of the sprint: re-run every test of S01 to S64, save to `test-results/regression/<date>_closing/`, compare with the baseline, write `test-results/summary.md` (P0)  [none]
  - Acceptance: earlier cases all still pass, none newly skipped; a skipped case names the later sprint that owns it.

- [x] Task 10: Release gate R32: regression of all earlier releases and of this release, run `source-code/scripts/db/run_pg_gate.sh` (PostgreSQL 16), save to `releases/R32/test-results/regression/<date>_release/`, write the result and go / no-go into `RELEASE.md` (P0)  [none]
  - Acceptance: no open S1 or S2 defect; S-series cases pass; PostgreSQL 16 run passes; go / no-go written. A failure blocks the next release until fixed or accepted in writing by the owner.

## Close of S64 (2026-12-07)
Done: all 10 tasks. Backend 2695 passed / 2 skipped / 3 xfailed (was 2657); Vitest 236; Playwright 47 passed, 2 known failures of `standard-error.spec.ts`, 1 skipped (TC-LGN01-021-E06); static rules, secrets, structure, bandit clean; `npm audit` 0; PostgreSQL 16 gate 23 passed.
Notes:
- `TenantModel` maps the existing columns plus the columns this epic adds (`short_code`, `display_no`, `delivery_type`, `region`, `primary_contact`, `offboarded_at`, `usage_retain_until`), all nullable. The migration `plt01_tenants` (card ST-PLT01-001-BE-12, a later sprint) makes them real and adds the unique lower-case index on `short_code`. Until then `TenantDatabaseRepository` must not run against PostgreSQL; it is tested with a fake session only.
- `PlatformRoleDependency` takes an `on_refused` hook for the audit log; the app wiring that writes the audit entry comes with the tenants router card.
- `CreateTenantSchema` holds suggested limits: region `ap-south-1` only, 1 to 6000 requests a minute, 1 to 100,000,000 checks a month. Parameters for the owner (see the decision-parameter backlog).
- `DeliveryType` is exported through the `libs.tenants` door.
