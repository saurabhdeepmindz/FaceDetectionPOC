# PRD R60 / S119 - Accuracy and speed figures (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10). Stories: US-TEN10-001, 002, 003, 004, 012 (server part) (EPIC-TEN-10).

## 2. Goals
A tenant Administrator or Viewer can read whether the system is within its targets: eight parameters with a status, the threshold and spoof curves from the latest evaluation run, and the speed by step.

## 3. Decisions applied (suggested, to confirm)
- **Targets** (FR-043, suggested until ABC confirms): FAR below 0.1%, FRR below 3%, APCER below 1%, BPCER below 3%, response time average and p95 below 250 ms, throughput 15 to 25 checks a second per server, server errors below 0.1%.
- **Status rule:** met; close to the limit when the value is at 80% or more of the limit; not met; not available when there is no figure. The mock-up shows p95 212 ms as Met, but 212 of 250 is 85%, so this rule says Close to the limit. The rule was followed. To confirm.
- **Throughput** is a range: met inside 15 to 25, not met outside.
- **Live figures** cover the last 7 days (IST) of the tenant's check log, with no period or gate filter. Server errors are the share of errors among checks and errors; with no live checks the load run's value is used.
- **Accuracy figures** come only from stored evaluation runs, written with the owner role. The app and platform roles can only read them.
- **Older than 90 days** is flagged only when the latest run is more than 90 days old. A run before a model change is not marked.
- **Steps** show only the stages the check log records (currently capture and total).

## 4. Out of scope
The evaluation command (US-TEN10-006), the key-based routes for the integrator (US-TEN10-005), and decision parameters as settings (EPIC-PLT-05, which has no stories yet).

## 5. Tests carried forward
All tests of S01 to S118.
