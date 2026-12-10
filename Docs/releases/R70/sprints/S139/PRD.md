# PRD R70 / S139 - TLS applied and Redis shared

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
4 tasks of work and the gates (limit 10). Story: US-SEC01-020 and US-API08-001.

## 2. Goals
The production profile asks for TLS to the database and the cache; this sprint makes the code actually do it, and makes the admin API use Redis.

## 3. Findings that made the sprint
- The database mode was a setting checked at start-up but never applied to the connection.
- The admin API kept the sign-in limits and revoked-key marks in memory only, so a restart forgot them and the device API could not see a revoked key.

## 4. Out of scope
A Redis password; client certificates.

## 5. Tests carried forward
All tests of S01 to S138.
