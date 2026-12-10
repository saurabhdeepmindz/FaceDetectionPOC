# PRD R76 / S151 - Automatic refresh of the Dashboard

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
4 tasks (limit 10). Story: US-TEN01-003.

## 2. Goals
The tenant Dashboard can read its figures again by itself (every 30 seconds, 1 minute or 5 minutes), quietly, without the page going blank.

## 3. Out of scope
The integrator `/v1/telemetry` routes (need the device API) and the hourly roll-up job (needs traffic).
