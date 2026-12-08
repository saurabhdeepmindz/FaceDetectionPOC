# PRD R39 / S78 - Tenant routes, mail sender, startup and the release gate

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-07)**.

## 1. Overview
10 tasks (limit 10): baseline, mail sender, tenant routes, logout and refresh routes, reset mail, startup, first platform administrator seed, whole-stack journey, closing, release gate. Cut from the owner's instruction "go R39 as you recommend, allow the package".

## 2. Goals
The sprint is done when its tests and the S-series cases pass, S01 to the previous sprint stay green and the results are saved in `test-results/`.

## 3. Out of scope
the real mail provider account (the sender is built and tested against a fake server); the Redis cache store.

## 4. Tests carried forward
All tests of S01 to S77: the closing counts of S77.
