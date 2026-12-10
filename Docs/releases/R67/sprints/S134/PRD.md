# PRD R67 / S134 - The three screens

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
6 tasks (limit 10). Stories: US-API10-008, US-LGN01-005, US-PLT05-005 (screens).

## 2. Goals
The Tenant Administrator can set a limit per device; the platform owner can change the sign-in limits and change a tenant parameter directly, with a reason.

## 3. Decisions applied
- The direct change takes effect at once, closes a waiting request of the same parameter as superseded and is written to the Parameter History and the audit log.
- The two new platform pages are in the menu for both platform roles; Support reads only.
- Wording is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
A decision notice with a seen flag; a tenant picker on the platform parameter history.

## 5. Tests carried forward
All tests of S01 to S133.
