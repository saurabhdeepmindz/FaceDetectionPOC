# PRD R47 / S94 - API keys page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10). Stories: US-TEN05-001, US-TEN05-002, US-TEN05-003.

## 2. Goals
The API Keys menu item (already in the menu for the tenant Administrator) opens a page with the list, a make form, a once-only panel for the new key (Copy, then "I have saved it") and a revoke that asks first.

## 3. Decisions applied
- The buttons are a convenience; the server decides each call again.
- The key is kept in memory only: it is gone after the panel is closed or the page is reloaded.
- A viewer does not see the menu item (as already set in the menu).

## 4. Out of scope
The per-key requests-a-minute field.

## 5. Tests carried forward
All tests of S01 to S93.
