# PRD R38 / S75 - Composition root

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-07)**.

## 1. Overview
6 tasks (limit 10; the mail sender moved out, see out of scope). Cut from the owner's instruction to follow the recommendations on the open points of R37. Repositories take a session when they are made, while the services live as long as the app; a repository that opens its own session per call joins the two. Services that run before sign-in use the platform connection (the app role cannot `SET ROLE fdapi_platform`; found in R37).

## 2. Goals
The sprint is done when its tests and the S-series cases pass, S01 to the previous sprint stay green and the results are saved in `test-results/`.

## 3. Out of scope
The mail sender and the link base (the tenant and reset mail routes are not attached yet); the second-factor set-up page (S76); the tenant routes and the device API wiring (later releases); a Redis-backed cache store (the cache stays in memory until a cache link is set, which only suits one process).

## 4. Tests carried forward
All tests of S01 to S74: backend 2921 passed, 2 skipped, 3 xfailed; PostgreSQL gate 31 passed; Vitest 376; Playwright 78 passed, 2 known failures, 1 skipped.
