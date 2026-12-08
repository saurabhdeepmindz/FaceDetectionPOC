# PRD R41 / S82 - Reset Requests page and Tenant List page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10): baseline, approvals reading and service, hook, page with menu item, tenant list hook, tenant list page, browser tests, look-and-layout tests, closing, release gate. Stories: US-LGN01-011, US-PLT01-007.

## 2. Goals
A Super Administrator or Tenant Administrator opens Reset Requests, sees who is waiting and approves with one button (one key per click, a second click does nothing). A platform role opens Tenant List and Status, searches, filters and pages; only a Super Administrator sees Create tenant; support sees a view-only note.

## 3. Decisions applied
- Wording of the tenant list follows `HF-PLT-04-tenant-list-and-status.html`; the Last activity column is left out (no data yet).
- The buttons are a convenience; the server decides each action again.
- Names and addresses are shown as text only.
- The console page lists in the test mirror `backend/config/console_routes.py`.

## 4. Out of scope
Changing a tenant's state (suspend, offboard), the Limits page, the user lists, the unlock.

## 5. Tests carried forward
All tests of S01 to S81.
