# PRD R41 / S81 - The approver's list and the tenant list (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10): baseline, repository list, list service, list route, tenant list service, tenant list route, composition, whole-stack journey, closing, change list and runbook. Cut from "go R41 as you recommend". Stories: US-LGN01-011 (the named approver sees what waits for them), US-PLT01-007 (the tenant list).

## 2. Goals
The approver sees the open reset requests they may approve (rule L-D3, cut on the server) and nothing else; the platform roles read the tenant list with a search, a status filter and a page. Done when the tests and the S-series cases pass, S01 to the previous sprint stay green and results are saved in `test-results/`.

## 3. Decisions applied
- The list holds no address and no link; each item has id, username, role, kind, requested, expires, locked.
- A request older than 7 days is not listed.
- The tenant list route follows the existing front-end client: `q`, `status`, `offset`, `limit`; body `{items, total, offset, limit}`; page size default 25 through the request limit service.
- Support reads the tenant list but does not see or approve reset requests.

## 4. Out of scope
The unlock action, the user lists, mail provider settings, a Redis-backed cache.

## 5. Tests carried forward
All tests of S01 to S80: the closing counts of S80 and the R40 release gate.
