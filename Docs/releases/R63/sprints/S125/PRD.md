# PRD R63 / S125 - Match strictness through approval, back end

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
6 tasks (limit 10). Story: US-PLT05-020 (strictness through approval) and the console pages of US-PLT05-003, 006, 008.

## 2. Goals
The four numbers that decide who is let in (match strictness, smallest face, head angle, live-person pass mark) change only after the platform administrator approves, and the checks read the approved value.

## 3. Decisions applied (recommended, to confirm)
- All four go through approval; the tenant keeps the ranges of the policy page.
- The two thresholds are kept in hundredths (42 means 0.42) so the whole catalogue stays in whole numbers; the screens show decimals.
- The approved value is written to the table the checks already read, in the same unit of work as the approval.
- The direct save of the policy page is removed; the unused `PolicyService.save` stays with its tests (the owner asked to keep the three services).

## 4. Out of scope
Screens (S126). A screen to set a value directly for a tenant.

## 5. Tests carried forward
All tests of S01 to S124.
