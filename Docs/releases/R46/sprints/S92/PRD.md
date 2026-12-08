# PRD R46 / S92 - Send again and cancel on the user lists (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
8 tasks (limit 10). Stories: US-TEN09-003, US-TEN09-004.

## 2. Goals
A person still in state Invited has Send again and Cancel invitation on both user lists (and no Disable); a cancelled row reads Cancelled.

## 3. Decisions applied
- The buttons are a convenience; the server decides each call again.
- The note of a failed mail says that the earlier link still works.

## 4. Out of scope
Removal of an account that has signed in.

## 5. Tests carried forward
All tests of S01 to S91.
