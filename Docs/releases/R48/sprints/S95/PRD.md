# PRD R48 / S95 - Sites and groups (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN04-001, US-TEN04-002, US-TEN04-003, US-TEN04-004.

## 2. Goals
A tenant Administrator keeps the list of the tenant's sites and groups: add, rename, deactivate, activate. A Viewer reads it. Nothing of this existed on the server: until now a group was only a text on an employee.

## 3. Decisions applied
- **Flat model** (FR-007.3): a site and a group are one kind of entry; no parent, no owner.
- The **group identifier** that terminals send is made by the server (`grp_` and 20 characters), is shown read-only and never changes on rename.
- Name rules (suggested, B-08): 3 to 60 characters, plain text (no control characters, `<`, `>`, quotes, back-tick, semicolon or back-slash); two names that differ only by capital letters or spaces count as the same; at most 100 entries per tenant. The rules are in one place, `site_console_service.py`.
- An entry is **deactivated, never deleted**; its employees and face data are kept and the employee count does not change (read at the time of the call).
- Allowed transitions: active to deactivated and back; the same state again is 409 (`invalid_transition`). Activate is a PATCH with a `state` field (B-03).
- Add needs an `Idempotency-Key`: the same key and body twice gives the first answer and one entry.
- The tenant comes from the session. A Viewer reads only; a platform person gets 403 on every route. Another tenant's entry and an unknown entry give the same 403.
- Every change writes an audit entry with the tenant and the entry (`admin_action`, event `site_added`, `site_renamed`, `site_deactivated`, `site_activated`).
- The table has row-level security and the two runtime roles get SELECT, INSERT, UPDATE only (migration 0020).
- A reason is carried in the hint of a 409: `duplicate_name`, `too_many`, `invalid_transition` (the story names a code DUPLICATE_NAME; the hint keeps the existing code list unchanged).

## 4. Out of scope
- US-TEN04-005 and US-TEN04-011: a check names only an active group, and the employee form offers only active groups. Both touch the device API and the employee list (EPIC-API-02, EPIC-TEN-02); they come with those releases, and the group state port is then read there. The state cache (B-09) comes with them.
- Group ids that terminals already send but that have no entry here (the stand-in data): they are not listed. The employee list release decides how existing group ids are adopted.

## 5. Tests carried forward
All tests of S01 to S94: the closing counts of S94 and the R47 release gate.
