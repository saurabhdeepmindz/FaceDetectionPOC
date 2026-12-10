# PRD R59 / S118 - Remove, reset and the View-only Support view (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10). Stories: US-PLT04-013, 014, US-TEN09-013.

## 2. Goals
The user lists get Remove (platform list) and Reset second factor, each behind a question that names the person; Support sees the list with a View-only note.

## 3. Decisions applied
- The question appears in the row; Yes sends the call, Cancel sends nothing.
- Remove shows only on platform accounts that have signed in or can sign in (not on an invited row); Reset second factor shows on active rows.
- After a removal the row goes and the page says who was removed; the last-Super-Administrator refusal is said in words on the row.
- The menu item stays Super Administrator only (the earlier menu design, TC-LGN01-021); the Support view is reachable by address until ABC decides (Appendix B item 8).
- Wording is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
A screen for the action log; the role table and notes (US-TEN09-014).

## 5. Tests carried forward
All tests of S01 to S117.
