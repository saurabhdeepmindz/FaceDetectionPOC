# PRD R55 / S110 - The Platform Overview page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-PLT03-006, 007, 008, 013.

## 2. Goals
The menu item Platform Overview opens a page with four tiles, the busiest tenants, the tenants close to their allowance, and the right state when there are no tenants or the person is View-only Support.

## 3. Decisions applied
- Tiles: Active, Suspended, Offboarded (each opens the tenant list) and Checks this month (opens the usage report).
- Busiest tenants: tenant, checks and a share bar; the note says a check with several photos counts once. A Usage report button opens the report.
- Close to their allowance: used of allowance with the percent, a bar and a Limits button that opens the tenant page.
- No tenants yet: a card with a Create tenant button for the Super Administrator; support sees a read-only note and no button.
- The figures are the server's; tenant names are plain text. Wording is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
Charts, filters, auto-refresh.

## 5. Tests carried forward
All tests of S01 to S109.
