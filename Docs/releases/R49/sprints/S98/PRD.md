# PRD R49 / S98 - Employee List page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10). Stories: US-TEN02-005, US-TEN02-006, US-TEN02-007, US-TEN02-009.

## 2. Goals
The Employee List menu item (already there for both tenant roles) opens a search form (text, state, group, sort), a table (employee ID, name, group, face data, state), Show more, and for an administrator Edit in the row and Deactivate or Activate. A viewer sees the same page without the Action column.

## 3. Decisions applied
- The buttons are a convenience; the server decides each call again.
- A new search starts again from the first page; an older answer that arrives late is dropped.
- A saved row is replaced by the server's answer, so the new version is used for the next edit.
- The group choices come from the sites list; the edit form offers the active groups and the person's own group.
- Paging is Show more (forward only), because the cursor is opaque.

## 4. Out of scope
Removing face data (see S97), bulk upload (EPIC-TEN-03).

## 5. Tests carried forward
All tests of S01 to S97.
