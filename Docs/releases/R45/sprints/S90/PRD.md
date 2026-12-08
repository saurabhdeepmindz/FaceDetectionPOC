# PRD R45 / S90 - Invite form and role select on the user lists (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN09-002, US-PLT04-002, US-PLT04-005.

## 2. Goals
Both user lists get an invite form above the table and a role select on every row.

## 3. Decisions applied
- The form offers only the roles the list's owner may invite; the server decides again.
- A row offers only the roles of the person's own side.
- The notes are written for the person at the screen (what happened and what to do next), one per outcome.

## 4. Out of scope
Send again, cancel invitation, removal (next release).

## 5. Tests carried forward
All tests of S01 to S89.
