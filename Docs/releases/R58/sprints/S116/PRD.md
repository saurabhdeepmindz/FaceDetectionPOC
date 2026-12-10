# PRD R58 / S116 - The Dashboard page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN01-003 to 015.

## 2. Goals
The tenant home page `/dashboard` shows the tiles, the allowance meter and four panels, each as graph or table with Export CSV.

## 3. Decisions applied
- Filters: window dates and gate, applied with Apply; Refresh reads again.
- A panel switches between graph and table without a new call.
- No data shows No checks yet with Go to API Keys; a suspended tenant shows a banner; a Viewer sees a read-only line.
- Wording is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
Auto-refresh, the three extra panels.

## 5. Tests carried forward
All tests of S01 to S115.
