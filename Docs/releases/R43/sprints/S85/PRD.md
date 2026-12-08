# PRD R43 / S85 - User list, unlock from it, sessions end on suspend (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10): baseline, repository list, list service, unlock by account id, the two routes, a defect fix in the reset list, sessions ended on suspend and offboard, whole-stack journey, closing, change list. Story: US-LGN01-003 (and US-PLT01-004 for the sessions).

## 2. Goals
A tenant Administrator sees the viewers of their tenant, a Platform Super Administrator the tenant Administrators and the platform users they manage, each with a Locked mark and an Unlock action, also for a person who never asked for a reset. A suspend or an offboard ends the open console sessions of the tenant's accounts.

## 3. Decisions applied
- One rule for both lists and both unlocks: rule L-D3 (`ApproverRulePolicy`), checked on the server; the query narrows, the code cuts again.
- The list holds no address and no password data; at most 200 rows.
- A locked person's own session is refused, so nobody unlocks themselves.
- A suspended tenant's administrators can still sign in again after their sessions end; refusing that sign-in is listed as an open point.

## 4. Out of scope
Inviting, disabling or changing the role of an account; sign-in refusal for a suspended tenant; mail provider settings.

## 5. Tests carried forward
All tests of S01 to S84: the closing counts of S84 and the R42 release gate.
