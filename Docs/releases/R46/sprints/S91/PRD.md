# PRD R46 / S91 - Send an invitation again, cancel it (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN09-003, US-TEN09-004, US-PLT04-003.

## 2. Goals
The person who invited can send the one-time link again (the earlier one stops) or cancel an invitation that was never used.

## 3. Decisions applied
- Rule L-D3 decides who may do it, as for Unlock, Disable and role change; a refusal is 403 and audited.
- Only an account in state invited is touched; a person who has signed in is 409.
- Cancel removes the unused account and its links, so the address can be invited again later. It is not offered for a tenant Administrator: the tenant would be left with nobody, so that invitation can only be sent again (a Super Administrator can do that).
- If the mail does not go, send again changes nothing and the earlier link still works (503).
- **Second-factor re-registration approval (US-TEN09-005) needs no new code:** a person asks for an app reset on the forgot-password page and the named approver approves it on Reset Requests (R40, R41). The tenant Users page does not duplicate it.

## 4. Out of scope
Removal of an account that has signed in (needs the last-Super-Administrator rule and the end of sessions), the action log of platform administrators.

## 5. Tests carried forward
All tests of S01 to S90: the closing counts of S90 and the R45 release gate.
