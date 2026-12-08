# PRD R50 / S100 - Employee Photo Upload page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10). Stories: US-TEN03-005, US-TEN03-008.

## 2. Goals
A new menu item **Employee Photo Upload** (both tenant roles) opens the One employee form: Employee ID, Name, Group (active groups only), optional details and the photo. A viewer reads a note and sees no form.

## 3. Decisions applied
- The page checks the photo for comfort only (JPEG or PNG by its first bytes, up to 5 MB); the server checks again.
- A refused photo shows the server's code and hint as plain text and keeps the details; the photo field is cleared so a new one can be chosen.
- Duplicate ID, bad values, no photo check available and ended session each have their own message.
- The Many employees tab is not drawn as a working screen: the page says it comes in a later release.

## 4. Out of scope
Bulk upload and its report (next release); a Replace photo control (not drawn, B-01).

## 5. Tests carried forward
All tests of S01 to S99.
