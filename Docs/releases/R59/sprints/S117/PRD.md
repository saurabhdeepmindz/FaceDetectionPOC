# PRD R59 / S117 - Remove an administrator, the action log, second-factor reset (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10). Stories: US-PLT04-006, 007, 014 (server part), US-TEN09-005 (EPIC-PLT-04, EPIC-TEN-09).

## 2. Goals
A Super Administrator removes a colleague who has left; every platform action can be read; a tenant administrator (or Super Administrator) resets a person's second factor; View-only Support reads the list.

## 3. Decisions applied (suggested, to confirm)
- **Removal keeps the account** (status `removed`) so the audit trail still names the person; a removed account is unknown to every read, so the person cannot sign in and any later change answers 404. The e-mail address stays taken (a new invitation to it is 409).
- **Who can be removed:** platform accounts only (Super Administrator and Support), by a Super Administrator, never oneself; removing a tenant Administrator is not part of this epic.
- **Last active Super Administrator:** refused 409 `LAST_SUPER_ADMIN`; a locked one does not count; the Super Administrator rows are locked in id order so two removals at the same moment cannot both pass (proved on PostgreSQL).
- **Second-factor reset:** by the named approver (rule L-D3: a tenant Administrator for a viewer of the same tenant, a Super Administrator for a tenant Administrator or a platform person); the person's sessions end and a one-time link to register a new factor is mailed; if the mail does not go nothing is kept; a person who has not signed in yet or is disabled is 409.
- **Action log:** `GET /admin/v1/platform-audit` for the Super Administrator only (whether Support may read it is open, TBD-PLT04-01); rows whose actor is a platform account, newest first, default 30 days, at most 365, 50 a page (200 at most); names are shortened (`ab***@domain`); no route changes or deletes an entry. No screen yet, as designed.
- **View-only Support** reads the list (all platform accounts and tenant Administrators) with `read_only: true`; every change by Support is 403.

## 4. Out of scope
A screen for the action log, removal of a tenant Administrator, reuse of a removed person's address.

## 5. Tests carried forward
All tests of S01 to S116.
