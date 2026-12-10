# PRD R58 / S115 - The tenant dashboard (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN01-003 to 011, 013, 015 (EPIC-TEN-01).

## 2. Goals
The tenant's own figures from the check log: tiles, outcome mix, refusals by reason, checks and response time over time, the allowance meter, and CSV of each panel.

## 3. Decisions applied (suggested, to confirm)
- **Reads the check log directly**; no hourly roll-up job and no latency histogram. The 95th percentile uses `percentile_cont` over the recorded total time.
- **Only verify and identify checks that matched or did not match are counted**; refusals are shown as their own share.
- **Console routes only**; the integrator routes under `/v1/telemetry` are not built.
- **Panels built:** outcome mix, refusals by reason, checks over time, response time. Not built: spoofs by reason, busiest minute, server errors.
- **Gate = active site/group** (`sites.site_id`).
- **Allowance meter** reuses the Tenant Usage read, so both pages show the same figure.
- **Window:** default last 7 IST days, at most 92 days (the retention); hour step under 3 days, day step above.
- **Roles:** Administrator and Viewer read and export; 20 exports a minute for each person (in memory, one process).
- No auto-refresh; the page has a Refresh button.

## 4. Found while building
- The audit-log filter vocabulary of R56 used wrong outcome names; corrected to matched, not_matched, refused, enrolled, error.
- A series time was shifted twice into IST; fixed and tested.

## 5. Out of scope
Roll-up job, latency histogram, integrator telemetry routes, the three extra panels.

## 6. Tests carried forward
All tests of S01 to S114.
