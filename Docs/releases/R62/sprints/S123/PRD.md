# PRD R62 / S123 - Tenant parameters with approval, rules and storage

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-PLT05-001 to 012 (server part) (EPIC-PLT-05).

## 2. Goals
The Tenant Administrator asks for a change of a parameter; the Platform administrator approves or rejects it; every step is kept with who, old and new value, reason and time.

## 3. Decisions applied (recommended, to confirm)
- Three parameters now (check retention, dashboard default days, export row limit); the match strictness four come in R63.
- A request waits 14 days, then expires. A Platform administrator may also change a value directly, with a reason.
- Only a Super Administrator decides; Support reads.
- Unsafe values (loosening a safe direction) go through approval; a value outside the range is refused.

## 4. Out of scope
Screens (R63), match strictness through approval (R63), a scheduler that runs the expiry (the service method exists), a "seen" flag on the decision notice.

## 5. Tests carried forward
All tests of S01 to S122.
