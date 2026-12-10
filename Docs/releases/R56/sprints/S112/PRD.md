# PRD R56 / S112 - The Audit Log Viewer page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN07-002, 003, 004.

## 2. Goals
The menu item Audit Log Viewer opens a page with filters (From, To, Outcome, Call, Group, Key, Check id), the checks newest first with Load more, one check opened with its steps, and Export CSV.

## 3. Decisions applied
- Nine columns; time shown in IST; values from the server are plain text, never markup.
- A check id opens a panel with the steps, the strictness used and the liveness pass mark; a check that is gone says so.
- A Viewer reads and exports; nothing on the page changes anything.
- Wording is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
Auto-refresh, saved filters, column choice.

## 5. Tests carried forward
All tests of S01 to S111.
