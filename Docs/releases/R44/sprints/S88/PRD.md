# PRD R44 / S88 - Disable and Enable on the user lists (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10): baseline, service, hook, page, route, browser tests, look-and-layout test, closing, release gate. Story: US-LGN01-003.

## 2. Goals
Both user lists get a Disable button for every person who is not disabled and an Enable button for a disabled one; the state column shows Disabled.

## 3. Decisions applied
- The buttons are a convenience; the server decides each change again.
- A disabled person shows no Locked mark and no Unlock.

## 4. Out of scope
Invite and role change (next release).

## 5. Tests carried forward
All tests of S01 to S87.
