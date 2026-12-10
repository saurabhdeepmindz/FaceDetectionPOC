# PRD R54 / S107 - Platform usage is counted by outcome and read (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-PLT03-001, 003, 004, 012 (EPIC-PLT-03). R53 counted the checks for one tenant; this release lets the platform read every tenant's counts by outcome and export them.

## 2. Goals
A platform administrator (or support) reads, for a period of months, one row for each tenant with checks, matched, not matched, refused, spoof and photos received, and a total, and exports it as a CSV.

## 3. Decisions applied
- **Months, not dates.** The story asks for a period of dates; the monthly counters are the 24-month source (daily rows are kept 92 days), so the period is whole months, `from` and `to` as `YYYY-MM`, at most 24, not in the future. Default: this IST month. Dates inside a month are a later option.
- **Outcome columns.** `usage_monthly` gets `matched`, `not_matched` and `spoof`; the existing `rejected` column holds the refused calls. They are written in the same transaction as the call row.
- **What each column means.** Checks = billable checks (CD-17: matched or not matched). A refused call and a spoof refusal (a refusal whose reason names a spoof) are shown but add no check, no photos and no day. Enrolment and other calls are not shown.
- **Counters from before this release have no outcome split** (they were never written before R53), so older rows show checks only; the page warns if a row's outcomes do not add up.
- **Same route, two scopes** (the LLD): `GET /admin/v1/usage` gives the platform report to the two platform roles and the tenant's own page to tenant roles. `format=csv` gives the file.
- **Roles:** both platform roles read and export (support is read-only data); a tenant person gets only their own page; the platform report is never reachable by a tenant.
- **Export:** byte order mark, header, one row for each tenant and a total; names and codes are made safe against spreadsheet formulas; audited (`platform_usage_exported`: who, period, tenant); 10 a minute for each person (kept in the API process). An empty period still has a header and a row for each tenant.
- A tenant filter must be on the platform list (any other value is 400); it is never put into a query as text.

## 4. Found while building
- Nothing is counted in production until the device API has its key check and pipelines.
- The whole-report "outcomes add up" check also flags rows counted without an outcome (older or directly written rows); on a clean system it is always true.

## 5. Out of scope
The platform overview (US-PLT03-005 to 008, 013), the roll-up job and rebuild (US-PLT03-002; the counters are written directly, so there is nothing to roll up), a daily split in the CSV, per-key usage.

## 6. Tests carried forward
All tests of S01 to S106.
