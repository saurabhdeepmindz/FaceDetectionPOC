# Sub-tasks US-API06-001 Liveness route (v0.1)

FaceDetectAPI (FDAPI) - Phase 1, draft v0.1. Colour rule: black is stated or agreed; {blue}blue is Suggested, to confirm{/blue}. Paths are relative to `source-code/`. Tests: J unit (pytest, beside the code), P API test in `tests/api`, E journey (pytest with httpx in `tests/e2e`, DR-19), C contract, S security (`tests/security`).

## 1. Purpose and status

As a Platform operator I want a route that says the process is running, so that the load balancer can tell a dead instance from a live one.

| Item | Value |
|---|---|
| Story | US-API06-001 Liveness route |
| Epic | EPIC-API-06 Operations and reports |
| Story type | BE (back end; no screen) |
| Built from | LLD EPIC-API-06 v0.1 (slices A), stories v0.1, decision register DR-01 to DR-22 (the register wins where it differs) |
| Contracts | C-API06-01 |
| Sub-tasks | 3 (ST-API06-001-BE-01 to ST-API06-001-BE-03) |
| Criteria | 4 (1 functional, 3 security) |
| Version and status | v0.1, draft. Pass 1: pseudo-code is not yet written (pass 2 follows the LLD acceptance). |

## 2. Acceptance criteria and tests

Each criterion has its tests named; the card that makes it pass is in the last column. Every test is written first. A criterion that no card names on its own is made to pass by the card that closes the story's tests (**ST-API06-001-BE-01**).

| Story criterion | Epic criterion | What it means | Test cases | Made to pass by |
|---|---|---|---|---|
| SC-API06-001-01 | AC-API-06-01 | Given the service process is running, when `GET /health/live` is called, then it answers 200 with a status; it does not test the database or other dependencies. | `TC-API06-001-J01`, `TC-API06-001-P01` | ST-API06-001-BE-01 |
| SC-API06-001-02 | AC-SEC-API-06-01 (security) | Given a caller with no key or session, when it calls `/health/live` or `/health/ready`, then the call is answered (these are on the written public list) and the body holds only a status: no version, host name, dependency address or error text. | `TC-API06-001-S01` | ST-API06-001-BE-01 |
| SC-API06-001-03 | AC-SEC-API-06-05 (security) | Given the production configuration, when the routes are listed, then no debug endpoint or default credential exists, and the health and metrics routes answer only on their paths. | `TC-API06-001-S02` | ST-API06-001-BE-01 |
| SC-API06-001-04 | AC-SEC-API-06-06 (security) | {blue}Given many calls to the public health routes from one source, when the limit is passed, then they are limited with 429 so the routes cannot be used to overload the service. | `TC-API06-001-S03` | ST-API06-001-BE-01, ST-API06-001-BE-02 |

Contract tests of the story (letter C):

| Contract | Test case | Written in | Made to pass by |
|---|---|---|---|
| C-API06-01 | `TC-API06-001-C01` | `backend/tests/api/test_health_routes.py` | ST-API06-001-BE-01 |

Test layers: J is a pytest unit test beside the code; P an API test in `backend/tests/api`; E a pytest journey with httpx in `backend/tests/e2e` (DR-19); C a contract check through the API client; S a security test in `backend/tests/security`, saved under `.../test-results/security/`. Supporting tests without a case id of their own are allowed; they carry the story and the criterion.

## 3. What must exist first

The LLD of EPIC-API-06 reserves no foundation sub-tasks (no story number 000). What this story needs is already built, is built by another epic, or has a stand-in.

| Needed first | Used by cards | If it is not built yet |
|---|---|---|
| Reuse `PublicRoutePolicy.is_public` (EPIC-SEC-01) | ST-API06-001-BE-01 | build it in its own epic first, or use the stand-in below |
| Reuse `RateLimitService.hit` (EPIC-SEC-01) | ST-API06-001-BE-02 | build it in its own epic first, or use the stand-in below |
| ST-API06-002-BE-03 `HealthService` | ST-API06-001-BE-01 | build that card first (LLD build order) |

Stand-ins from the LLD (section 8.1) for the slices of this story:

| Needs | From | Stand-in until it exists |
|---|---|---|
| Guards, route registry, validator, repeat protection, audit, log masking, queue schema, no-store header, outside-call client | EPIC-SEC-01 | fakes in `tests/api/support` |
| Monitoring tool and load balancer; alert owner | platform operations | none needed |

## 4. Work order (test first)

Step 1 writes the failing tests of the whole story. After that every card starts by writing its own tests from that list, then writes its code.

| Order | Sub-task | Tests to write first | Then the code |
|---|---|---|---|
| 1 | ST-API06-001-BE-01 | `TC-API06-001-C01`, `TC-API06-001-J01`, `TC-API06-001-P01`, `TC-API06-001-S01`, `TC-API06-001-S02`, `TC-API06-001-S03` (the full list of the story) | router `health_router.py` (HealthRouter) |
| 2 | ST-API06-001-BE-02 | `TC-API06-001-S03` | dependency `public_route_limit_dependency.py` (PublicRouteLimitDependency) |
| 3 | ST-API06-001-BE-03 | supporting test (no case id) | router `health_router.py` (AdminHealthRouter) |

## 5. The sub-tasks

### ST-API06-001-BE-01 HealthRouter (router, extend)

| Row | Detail |
|---|---|
| Relative size | Large |
| Files | `backend/apps/recognition_api/routers/health/health_router.py` (Extend) |
| Classes and methods | `HealthRouter`: `live`, `ready`, `metrics` |
| What to do | **`HealthRouter.live`**<br>1. Control (A01, A05, AC-SEC-API-06-01): the route is on the written public list (`PublicRoutePolicy.is_public`); no key or session is needed.<br>2. Apply `PublicRouteLimitDependency` ({blue}per source address, AC-SEC-API-06-06{/blue}).<br>3. Call `HealthService.liveness`; return 200 and the body of `HealthStatus.as_body` (status only: no version, host name, dependency address or error text).<br>**`HealthRouter.ready`**<br>1. Same guard and limit as `live`.<br>2. Call `HealthService.readiness`; 200 with the status body when ready, 503 with the same short body when not (never a stack or a dependency name). |
| Depends on | Reuse `PublicRoutePolicy.is_public` (EPIC-SEC-01); ST-API06-001-BE-02 `PublicRouteLimitDependency`; ST-API06-002-BE-03 `HealthService`; this card writes the story's tests first |
| Test first | `TC-API06-001-C01` in `backend/tests/api/test_health_routes.py`; `TC-API06-001-J01` in `backend/apps/recognition_api/routers/health/test_health_router.py`; `TC-API06-001-P01` in `backend/tests/api/test_health_routes.py`; `TC-API06-001-S01` in `backend/tests/security/test_ops_security.py`; `TC-API06-001-S02` in `backend/tests/security/test_ops_security.py`; `TC-API06-001-S03` in `backend/tests/security/test_ops_security.py`<br>This card closes the story's tests: every other card of the story starts from this list. |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A, steps table |
| OWASP | A01 · AC-SEC-API-06-01 · The health routes are on the written public list; the body holds only a status; A05 · AC-SEC-API-06-05 · The health routes answer with a status only (no version, host name, address or error text); no debug route or default credential in production |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S01/S02 of AC-SEC-API-06-01, AC-SEC-API-06-05 passes, and `@owasp A01 AC-SEC-API-06-01` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-001-BE-02 PublicRouteLimitDependency (dependency, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/recognition_api/dependencies/public_route_limit_dependency.py` (New) |
| Classes and methods | `PublicRouteLimitDependency`: `__call__` |
| What to do | **`PublicRouteLimitDependency.__call__`**<br>1. {blue}Take the caller address from the trusted proxy header only; call `RateLimitService.hit(source, bucket public_health)`; over the limit gives 429 `RATE_LIMITED` (suggested 60 per source per minute).{/blue} Control (A04, AC-SEC-API-06-06). |
| Depends on | Reuse `RateLimitService.hit` (EPIC-SEC-01); ST-API06-001-BE-01 (the story's tests are written first) |
| Test first | `TC-API06-001-S03` in `backend/tests/security/test_ops_security.py` |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A, steps table |
| OWASP | A04 · AC-SEC-API-06-06 · {blue}Many calls to the public health routes from one source are limited with 429{/blue} |
| Prevention checks | Branch table: 429 over the limit; source address from the trusted proxy header only, each with its own case (ids under Test first); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | the tests under Test first pass; the security test S03 of AC-SEC-API-06-06 passes, and `@owasp A04 AC-SEC-API-06-06` is in the class block of the pseudo-code; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

### ST-API06-001-BE-03 AdminHealthRouter (router, new)

| Row | Detail |
|---|---|
| Relative size | Medium |
| Files | `backend/apps/admin_api/routers/health/health_router.py` (New) |
| Classes and methods | `AdminHealthRouter`: `live`, `ready`, `metrics` |
| What to do | 1. Create the same three routes on `admin_api` (`live`, `ready`, `metrics`) as `AdminHealthRouter`, with the same guards, limit and bodies as `HealthRouter` (blue: Appendix B 8).<br>2. Use the same `HealthService` and `MetricsService`; no second copy of the logic. |
| Depends on | ST-API06-001-BE-01 (the story's tests are written first) |
| Test first | Supporting unit test in `backend/apps/admin_api/routers/health/test_health_router.py` (no case id of its own; carries US-API06-001). |
| Pseudo-code | Not yet written (pass 2). Method steps: LLD 6.1 slice A |
| Prevention checks | Branch table: not applicable (not a shared guard or client); Rollback test: not applicable (one write or none); Date rule: not applicable (no date comparison); Identifiers in the path: not applicable (no identifier in a route here); Credential question: not applicable (no screen or form); Late call: not applicable (no sign-out or end of session) |
| Done when | its supporting test passes; pseudo-code copied from the LLD and `@status` moves pseudo -> elaborated -> built; class under 250 lines, method under 30 |

## 6. Trace of the story's sub-tasks

| Sub-task | Criteria | Test cases | Files | LLD section |
|---|---|---|---|---|
| ST-API06-001-BE-01 | AC-API-06-01, AC-SEC-API-06-01, AC-SEC-API-06-05, AC-SEC-API-06-06 | TC-API06-001-C01, TC-API06-001-J01, TC-API06-001-P01, TC-API06-001-S01, TC-API06-001-S02, TC-API06-001-S03 | `backend/apps/recognition_api/routers/health/health_router.py` | 6.1 slice A |
| ST-API06-001-BE-02 | AC-SEC-API-06-06 | TC-API06-001-S03 | `backend/apps/recognition_api/dependencies/public_route_limit_dependency.py` | 6.1 slice A |
| ST-API06-001-BE-03 | - | supporting | `backend/apps/admin_api/routers/health/health_router.py` | 6.1 slice A |

## 7. Rules for the developer

- Start from the pseudo-code copied from the LLD steps; when pass 2 of the LLD exists the card gains the file path, and `@status` moves pseudo -> elaborated -> built.
- Test first: write the failing test of the card from the criterion's Given / When / Then, then the code, then run it green.
- Reuse the platform classes of EPIC-SEC-01 (and the owners named by the decision register); never build a copy.
- Limits: 250 lines a class, 30 lines a method; one job per class; the router stays thin.
- Update the LLD with the code when a file, class or method changes; the sub-task id never changes.
- No secret, key, image, template or token in a log line, a reply or a test fixture; use test values only.
- A control card is not marked built until its security test passes and `@owasp <code> <criterion>` is in the class block.

## 8. Open points

| # | Question | Suggested answer | Decision made |
|---|---|---|---|
| 1 | What readiness checks (LLD point 6) | {blue}Models loaded and database reachable; Redis and the queue shown on an internal route only.{/blue} | Open: suggested answer applies |
| 2 | Probes on `admin_api` as well (LLD point 8) | {blue}Same three routes on both apps (rows in slice A are blue).{/blue} | Open: suggested answer applies |
| 3 | No workflow for FR-025 or FR-026 (LLD point 14) | {blue}Add an operations workflow if ABC wants one.{/blue} | Open: suggested answer applies |
| 4 | Rate limit of the public health routes (LLD point 20) | {blue}60 per source per minute; ABC or operations to confirm.{/blue} | Open: suggested answer applies |
| 5 | Method names of the platform classes (`is_public`, `assert_inventory`, `allows`, `record`, `mask`, `hit`) (LLD point 24) | {blue}Align this LLD with the LLD of EPIC-SEC-01 when it is published.{/blue} | Open: suggested answer applies |

## 9. Version history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 5 December 2026 | First draft: one card per reserved sub-task id of the LLD; pseudo-code not yet written (pass 2) | Deepmindz |
