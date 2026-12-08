# PRD R44 / S87 - Sign-in refused for a closed tenant, disable and enable (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10): baseline, sign-in step one, step two, every request, wiring, the disable and enable service, the two routes, whole-stack journey, closing, change list. Stories: US-LGN01-001, US-LGN01-002, US-SEC01-001, US-PLT01-004, US-LGN01-003.

## 2. Goals
After R43 a suspend ended the open sessions of a tenant's accounts, but its administrators could sign in again at once. Now the console refuses them, at both sign-in steps and on every request, until the tenant is active again. An administrator can also switch one account off (Disable) and back on (Enable) from the user lists.

## 3. Decisions applied
- The refusal of a closed tenant or a disabled account has the same body as a locked account (attempts left 0, no reason); the reason is in the audit only (CD-08). It is given only after a right password, so a wrong password looks as before and the state of a tenant is not shown to anyone without the password.
- Only the state `active` is open; an unknown tenant counts as closed. Platform people have no tenant and are not asked.
- Disable and enable use the same rule as unlock (rule L-D3). A disable ends the person's open sessions in the same unit of work; an enable gives back `active`, or `invited` when no password was ever set, with a clean failure count.
- Repeating a disable or an enable changes and audits nothing.

## 4. Out of scope
Inviting a new account and changing a role (next release); reading the tenant state from a cache.

## 5. Tests carried forward
All tests of S01 to S86: the closing counts of S86 and the R43 release gate.
