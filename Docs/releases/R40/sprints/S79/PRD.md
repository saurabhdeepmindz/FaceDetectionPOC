# PRD R40 / S79 - Ask for a reset and approve it (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10): baseline, kinds and rule L-D3, table and repository, request service, approval service, the two routes, the mail and the composition, the whole-stack recovery journey, closing, change list and runbook. Cut from the owner's instruction "go R40 as you recommend". Stories: US-LGN01-010 (ask), US-LGN01-011 (approve), US-LGN01-012 (mail only to the account address).

## 2. Goals
A person who forgot the password or lost the phone asks for a reset; the right administrator approves it (rule L-D3, checked on the server); the one-time link goes to the address held on the account; the old password and the old app stop working when the new ones are set. The sprint is done when its tests and the S-series cases pass, S01 to the previous sprint stay green and the results are saved in `test-results/`.

## 3. Decisions applied
- No self-service link: nothing is sent when a request is made; the link exists only after an approval (US-LGN01-010 AC 1). `PasswordService.request_reset` of an earlier sprint issues a link without an approver and is no longer called by any route (noted in the change list; to be removed in a clean-up).
- A reset does not unlock a locked account (the unlock stays a separate action).
- A request lives 7 days (the same as a link); a newer request for the same person replaces the older one.
- Approving needs an `Idempotency-Key`; the same key twice gives the first answer and one link.

## 4. Out of scope
The approver's list of open requests and its Approve button (user pages, later release); a mail provider account (the sender is tested against a fake server); the deadlock when the only Super Administrator is locked (TBD-LGN01-08, still open).

## 5. Tests carried forward
All tests of S01 to S78: the closing counts of S78.
