# PRD R70 / S140 - Production overlay and proof

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
5 tasks (limit 10).

## 2. Goals
A production start of the admin application that was run, not only written.

## 3. Decisions applied
- A private authority script for a first server; a company authority can replace it.
- The admin API checks HTTPS itself; the console is the only trusted forwarder and has a fixed address.

## 4. Out of scope
The hosting provider; the device API container.

## 5. Tests carried forward
All tests of S01 to S139.
