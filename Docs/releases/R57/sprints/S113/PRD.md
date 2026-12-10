# PRD R57 / S113 - The tenant policy (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN06-001, 002, 003, 004, 013 (EPIC-TEN-06).

## 2. Goals
The tenant Administrator reads and changes four numbers for the whole tenant, inside ranges, with every change recorded; a check can read the saved values.

## 3. Decisions applied (suggested, to confirm)
- **One value for the whole tenant** (T-D5): one row a tenant in the new table `tenant_policy`; a tenant with no row uses the defaults.
- **Defaults and ranges** (fixed in this release because the platform range fields do not exist yet, EPIC-PLT-02): match strictness 0.42 (0.30 to 0.60, from the page design), minimum face size 80 px (40 to 300), largest head angle 25 degrees (5 to 45), live-person pass mark 0.85 (0.50 to 0.95). The three ranges and defaults other than strictness are suggestions; the design lists the units and the 0.85 against 0.58 question as open (B3).
- **Roles:** only the tenant Administrator reads and saves; a Viewer and platform people get 403 (design point B4 suggests this; the menu already shows the item to the Administrator only).
- **The server decides.** Ranges are the ones current at the moment of saving, never from the request; a value that is not a finite number, not whole where it must be, or outside its range is 400 and nothing is stored.
- **Change record:** one audit row for each changed value with its old and new value, and one for a refused save. A save that changes nothing writes and records nothing.
- **No Idempotency-Key.** The save replaces all four values, so repeating it is harmless; the design asked for a key (D3).
- **Checks:** `values_for_checks` gives the saved values or the defaults; it is not yet called by the check pipeline because the device API's real wiring is not built.

## 4. Found while building
- The unit of work turns a database refusal into the generic standard error, so the cross-tenant test expects that.
- The audit row names the person by their account id; the page cannot show a name until a name lookup exists.

## 5. Out of scope
Reset to default, a per-group value, a policy-change section in the Audit Log Viewer, a cache (a check reads the row each time).

## 6. Tests carried forward
All tests of S01 to S112.
