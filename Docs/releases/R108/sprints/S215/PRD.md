# PRD R108 / S215 - Ambiguous-match flag on identify

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (10 December 2026)**.

## 1. Overview
4 tasks (limit 10). Story US-API02-018, change request CR-FDAPI-0002, gap A6.

## 2. Goals
A match whose second-best face is almost as close is now flagged `ambiguous_match: true`, so the terminal can ask for a second look. The flag names nobody; the runner-up is shown only to an administrator-scope key, as before.

## 3. Out of scope
Anything that needs ABC's pictures or a real server; console screens.
