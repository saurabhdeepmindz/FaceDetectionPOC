# FDAPI: read first

**Service map** (see `docs/ProjectStructure/FDAPI_Project-Structure-v0.2.md`):
- `backend/apps/recognition_api`: device-facing API (key sign-in): enrol, verify, identify, live-person, telemetry.
- `backend/apps/admin_api`: console API (user, password, second factor): tenants, accounts, workspace, employees, usage, monitoring.
- `backend/apps/worker`: slow jobs (bulk enrolment, report export). `scheduler`: timed jobs. `control_panel`: command-line tools.
- `frontend/`: the console; Platform Super Admin and Tenant Admin sides share `features/`.

**Gate:** `make check` runs both structure checkers, header check, lint, types and tests. Run it before saying done.

**Rules:** libraries are reached only through their `__init__.py`; dependencies run downward through the layers (common, technical, domain, core); routers are thin; no secrets in source or images (settings come from the environment); every file carries the standard header.

**Contract files to read first:** `docs/openapi/` (once exported), the FRD and HLD under `docs/`.
