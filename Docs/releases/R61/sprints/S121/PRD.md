# PRD R61 / S121 - A written reason for every tenant status change (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
6 tasks (limit 10). Stories: US-PLT01-008, 009 (server part) (EPIC-PLT-01).

## 2. Goals
Every suspend, reactivate and offboard of a tenant carries a written reason that is kept in the audit entry, so each change has a name and a reason.

## 3. Decisions applied (suggested, to confirm)
- The reason is required for all three steps, 3 to 300 characters after trimming, stored as text.
- The reason is part of the audit entry (`details.reason`); no route changes an entry.
- The old call without a reason is refused (400); the console sends the reason from this release.

## 4. Out of scope
The 12-month keep period of the usage record (decision P-D5, TBD-PLT01-01), a history list of status changes.

## 5. Tests carried forward
All tests of S01 to S120.
