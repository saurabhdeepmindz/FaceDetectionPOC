# PRD R68 / S135 - The decision notice, server part

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
5 tasks (limit 10). Story: US-PLT05-009 (server part).

## 2. Goals
The person who asked for a parameter change is told what was decided, and the notice stays until they dismiss it.

## 3. Decisions applied (recommended, to confirm)
- The notice belongs to the person who asked, not to the whole tenant. A colleague does not see it.
- It is shown for approved, rejected and expired requests of origin tenant. A withdrawn request and a direct change by the platform give none.
- Decisions made before this release count as seen, so nothing old appears as new.
- Dismissing is kept as a time; the request itself is never changed.

## 4. Out of scope
A notice by e-mail; a notice for every Administrator of the tenant.

## 5. Tests carried forward
All tests of S01 to S134.
