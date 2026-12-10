# PRD R53 / S105 - Tenant usage is counted and read (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN08-001, US-TEN08-002 (EPIC-TEN-08). Before this release the monthly counter existed but the pipeline always wrote "do not count", so no check was ever counted, and nothing showed usage per day.

## 2. Goals
Every verify and identify that compares a face is counted once per day and month (IST), and a tenant can read its own month and days and export them.

## 3. Decisions applied
- **What counts (CD-17):** a verify or identify that ran the comparison (matched or not matched) is one check; enrolment is free; refused, replayed and failed calls are not counted. A check with several photos is one check; its photos are counted apart (Q-014, P-D6).
- **Day and month are IST** (UTC+5:30), as the allowance month is. A call at 18:30 UTC counts on the next IST day.
- The month and the day are written **in the same transaction** as the call row, so a call and its count stay or go together.
- **Day rows are kept 92 days;** a month or period older than that, in the future or badly written is 400.
- **Export:** CSV of day, checks, photos for at most 93 days; every export is audited (`usage_exported`, tenant and dates only); 10 a minute for each person, then 429. The limit is kept in the API process (a second process has its own count).
- **Roles:** Administrator and Viewer read and export their own tenant; the tenant is the session's, never a parameter; a platform person is 403.
- The 80 per cent flag is `checks x 100 >= allowance x 80`, the same whole-number rule as the warning job of R52.

## 4. Found while building
- The counter was never switched on: the pipeline passed "no count" for every call. It is on now.
- The device API still has no key check and pipelines in its real wiring, so nothing is counted in production until they are built; proved with stand-ins and on PostgreSQL 16 with the real store and roles.
- The test that cleans up the request-path PostgreSQL test had to delete the day rows first.

## 5. Out of scope
The platform-wide usage report (PLT-03, US-TEN08-007), a PDF or Excel export, per-key usage, a Redis-shared export limit.

## 6. Tests carried forward
All tests of S01 to S104.
