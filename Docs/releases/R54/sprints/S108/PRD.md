# PRD R54 / S108 - The Platform Usage Report page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-PLT03-009, 010, 011.

## 2. Goals
The menu item Platform Usage Report opens a page with a period (from month, to month) and tenant choice, a table with one row for each tenant and a total, a box saying how checks are counted, and Export CSV.

## 3. Decisions applied
- The period and tenant are kept in the address (`?from=&to=&tenant=`) so a page can be shared and reopened; only well-formed values are read from it.
- The figures are the server's; the page never adds them up. Tenant names are shown as plain text.
- Columns: Tenant, Checks (billable), Matched, Not matched, Refused, Spoof, Photos received; the last row is All tenants.
- No price, invoice or payment anywhere; the box says so.
- "No checks in this period" replaces the table when nothing was counted; the filter and the export stay.
- Wording is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
Charts, choosing dates inside a month, the platform overview page.

## 5. Tests carried forward
All tests of S01 to S107.
