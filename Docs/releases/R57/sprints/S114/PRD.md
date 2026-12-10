# PRD R57 / S114 - The Match Strictness and Policy page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN06-005 to 011.

## 2. Goals
The menu item Match Strictness and Policy opens a page with the four values, each with its allowed range, Save changes and Cancel.

## 3. Decisions applied
- Match strictness and the live-person pass mark have a number box and a slider; face size and head angle are whole-number boxes.
- The browser checks the same ranges as a convenience and says so in words under the field; the server decides.
- Save changes is off while a value is bad or nothing changed; Cancel goes back to the saved values.
- After a refusal by the server the ranges are read again.
- The page says when the standard values are in use, or when the values were last changed (IST). Who changed them is recorded but not shown (no name lookup yet).
- Wording is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
Reset to default, scope selector, a read-only Viewer view.

## 5. Tests carried forward
All tests of S01 to S113.
