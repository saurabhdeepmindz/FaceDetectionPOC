# Walkthrough R1 / S01 - Security foundation, first bundle (EPIC-SEC-01)

6 December 2026. 99 sub-task cards (136 points) of 24 stories, plus one card added by the lead (ConflictException). All tasks ticked in `TASKS.md`.

## What was built (back end, Python 3.12)
- **Access:** `AccessGuardService`, API-key and session authentication, `RolePermissionPolicy`, `TenantScopeService`, `PublicRoutePolicy` (6 public routes, DR-04), fail-closed guards, route inventory test over the real apps.
- **Tenant isolation:** `TenantScopedQueryService`, `UnitOfWorkService`, `RlsHelper` and migration 0004 (PostgreSQL only; SQLite no-op), `TenantContextService`.
- **Errors:** `BaseApiException` family, standard failure body and `ErrorPresenter` handlers (404, 405, validation and unknown errors too).
- **Audit and logging:** `AuditService` with row MAC and daily seal (DR-18), verify, retention and integrity tasks, `LogMaskingService`, `SecurityLogService`, `TracingService`, request id middleware.
- **Transport and headers:** `TransportGuardService/Middleware`, `SecurityHeaderService/Middleware`, origin allow list, production profile validator, `SecuritySettings`, `LogSettings`.
- **Outside calls and models:** `OutsideCallService`, circuit breaker, retry, model fetch script and manifest.
- **Pipeline and evidence:** Jenkinsfile, nine gate scripts (secrets, dependency audit, lock files, SBOM, log scan, static rules, image provenance, pipeline settings, locked install), security suite runner, alert rules, incident plan, threat notes.
- **Front end:** `security-headers.ts`, `next.config.ts`, e2e spec (not run).
- **Lead work:** library doors for all libraries, `create_app` for both apps, relocation of the access exceptions to `libs/common/errors`, test-kit environment, structure clean-up.

## What the owner must do or decide
1. Record the incident-plan walk-through and the threat-note review (dated rows with attendees).
2. Run the migrations and RLS tests on a real PostgreSQL 16; decide how sign-in reads `admin_users` under RLS (DEF-SEC-001, for EPIC-LGN-01).
3. Install the front-end tooling (a `frontend/package.json` with Vitest, Playwright, Next types) so the one front-end card and e2e spec can run.
4. Confirm the Suggested items and the design differences in `docs/modules/SEC/lld/EPIC-SEC-01/LLD-CHANGE-LIST-R1-S01.md`.
5. Initialise git for `backend` and `frontend` so each task can be committed.

## Next
Sprint S02 (the remaining 71 cards, 97 points of EPIC-SEC-01; one Small card, ConflictException, is already built) closes release R1.
