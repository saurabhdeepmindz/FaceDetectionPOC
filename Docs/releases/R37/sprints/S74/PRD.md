# PRD R37 / S74 - Set password atomic, page file and browser tests

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-07)**.

## 1. Overview
8 tasks (limit 10). Cut from the owner's instruction to follow the recommendations on the open points of R36, in the order: migration, no-store on error replies, one unit of work for the set-password step, then the page file and browser tests of the story. The composition root (the real wiring of the routes to a running app, with one browser-to-API journey) is the first sprint of R38; it is the gate for client UAT.

## 2. Goals
The sprint is done when its tests and the S-series cases pass, S01 to the previous sprint stay green and the results are saved in `test-results/`.

## 3. Out of scope
The composition root; the second-factor set-up page (US-LGN01-019); the device API epics.

## 4. Tests carried forward
All tests of S01 to S73: backend 2894 passed, 2 skipped, 3 xfailed; PostgreSQL gate 23 passed; Vitest 360; Playwright 69 passed, 2 known failures, 1 skipped.
