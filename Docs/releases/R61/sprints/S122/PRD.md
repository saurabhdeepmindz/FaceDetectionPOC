# PRD R61 / S122 - Reason dialog and roles note (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
6 tasks (limit 10). Stories: US-PLT01-008, 009, US-TEN09-014.

## 2. Goals
The tenant detail page asks for a reason before a suspend, a reactivate or an offboard; the Tenant Users page says what each role may do.

## 3. Decisions applied
- One dialog for the three actions: the question, the reason field (required, up to 300 characters), and for an offboard the short code typed again. The confirm button stays off until the reason has 3 characters and the code matches.
- The offboard question says it cannot be undone, that face templates and API keys are deleted and that the usage record is kept for the agreed period.
- The roles note appears on the tenant list only; a Viewer cannot reach the page (the menu hides it and the server refuses).
- Wording is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
A history of status changes on the page.

## 5. Tests carried forward
All tests of S01 to S121.
