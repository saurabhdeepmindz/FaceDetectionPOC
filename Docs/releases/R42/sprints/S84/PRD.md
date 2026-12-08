# PRD R42 / S84 - Unlock button, tenant detail with state and limits (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10): baseline, unlock in service and hook, unlock on the page, tenant detail reading and service, hook, page with route and page file, browser tests, look-and-layout test, closing, release gate. Stories: US-LGN01-003, US-PLT01-004.

## 2. Goals
On Reset Requests a locked person has an Unlock button; a tenant name in the list opens its page where a Super Administrator suspends, reactivates or offboards and sets the limits, and support reads.

## 3. Decisions applied
- State and limits share one page at `/platform/tenants/<id>`.
- The buttons are a convenience; the server decides each change again. After every change the page shows what the server sent.
- An offboard is confirmed by typing the short code again; limits are checked on the page before they are sent.

## 4. Out of scope
The usage numbers of the tenant, its key list and its users (later releases).

## 5. Tests carried forward
All tests of S01 to S83.
