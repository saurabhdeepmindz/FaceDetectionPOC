# PRD R63 / S126 - Parameters, Approvals and History screens; strictness request

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
9 tasks (limit 10). Stories: US-PLT05-003 to 009, US-PLT05-020.

## 2. Goals
A tenant Administrator asks for a change on Parameters or Match Strictness; a Super Administrator decides on Parameter Approvals; everyone concerned reads Parameter History and exports it.

## 3. Decisions applied
- The four strictness values are listed on Match Strictness only, not on Parameters; Parameters says so.
- Reject needs a reason of 3 characters; approve takes an optional note.
- Support reads the queue and the history; the buttons are hidden for Support and the server refuses anyway.
- The tenant sees the platform decision on the entry itself (last decision and note); no separate "seen" flag.
- Wording is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
Direct change screen, expiry scheduler, e-mail notice.

## 5. Tests carried forward
All tests of S01 to S125.
