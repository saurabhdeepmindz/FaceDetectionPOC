# PRD R43 / S86 - User list pages (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10): baseline, reading and service, hook, page, route with the two page files, browser tests, look-and-layout test, closing, release gate. Story: US-LGN01-003.

## 2. Goals
The menu items Tenant Users and Roles and Platform Administrator Users open their lists (they were coming-soon pages); a locked person has an Unlock button.

## 3. Decisions applied
- One page component for both lists; the title and the sentence under it depend on the list.
- The buttons are a convenience; the server decides each unlock again.

## 4. Out of scope
Invite, disable, role change (later releases).

## 5. Tests carried forward
All tests of S01 to S85.
