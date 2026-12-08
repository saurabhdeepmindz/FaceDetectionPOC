# PRD R48 / S96 - Sites and Groups page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10). Stories: US-TEN04-006, US-TEN04-007, US-TEN04-008, US-TEN04-009, US-TEN04-010.

## 2. Goals
The Sites and Groups menu item opens a table (name, group ID, employees, state) with an add form, Rename in the row and Deactivate or Activate. A viewer sees the same table without the form and without any button.

## 3. Decisions applied
- The buttons are a convenience; the server decides each call again.
- Deactivating the last active group is allowed; the page warns (suggested).
- The menu item was for the tenant administrator only; it is now for both tenant roles, because the viewer reads the list (US-TEN04-010).

## 4. Out of scope
The group choice in the employee form (US-TEN04-011).

## 5. Tests carried forward
All tests of S01 to S95.
