# PRD R72 / S144 - Keep card and the capture agent

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
6 tasks (limit 10). Stories: US-PLT01-014 (screen), US-API10-006 (capture agent).

## 2. Goals
A Super Administrator sets the keep period on the tenant page; a gate PC with a USB camera can pair and check a person with a small Python program (owner choice of 9 December 2026).

## 3. Decisions applied
- The agent uses only the standard library for the network; OpenCV (camera) and keyring (credential store) are optional installs.
- The device key is stored in the operating system credential store and is never printed, logged or put on a command line.
- Only https addresses (plain http only for localhost); a result that cannot be read is never shown as a pass.

## 4. Out of scope
Live preview, opening a door, client certificates and signed requests, other cameras.

## 5. Tests carried forward
All tests of S01 to S143.
