# PRD R56 / S111 - The audit log (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN07-002, 003, 004 (EPIC-TEN-07).

## 2. Goals
A tenant Administrator or Viewer reads the checks made with the tenant's own keys: a window of dates, filters, one check in detail, and the same as a CSV file.

## 3. Decisions applied
- **Own tenant only.** The tenant is the session's, never a parameter; row-level security is the second lock. An unknown check, an expired one and another tenant's check are the same 404.
- **Window.** Last 7 IST days by default; at most 93 days on screen, 31 days and 100,000 rows in a CSV. Checks are kept 92 days. Test calls are never listed.
- **Pages by position, not by number.** A cursor of the time and id of the last row, so new checks arriving do not move a page.
- **What is shown.** Time, check id, call, outcome, reason code, group, key prefix, total and step times, strictness used, liveness pass mark, photo count. Never a photo, a template or a person's name.
- **Export.** BOM, IST times, formula-safe cells, 10 a minute for each person (in this process), audited as `check_log_exported` with the dates and the row count.
- **Roles.** Administrator and Viewer; platform people get 403 (they see counts in the usage report, not a tenant's checks).

## 4. Found while building
- The usage CSV cell-safety rule was moved to the common library so the audit log can share it.

## 5. Out of scope
Search by person, a platform-wide log, keeping checks beyond 92 days.

## 6. Tests carried forward
All tests of S01 to S110.
