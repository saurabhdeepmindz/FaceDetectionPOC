# PRD R65 / S129 - Device registry back end

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
7 tasks (limit 10). Stories: US-API10-001 to 005 (server part). First part of EPIC-API-10.

## 2. Goals
Every physical device has its own identity in the registry: registered by a Tenant Administrator, paired once with a code, revocable at once.

## 3. Decisions applied (recommended, to confirm)
- Device types: USB camera on a PC and IP camera (burst of 3 photos, stronger), vendor terminal and mobile phone (one photo, weaker). A new type is one more entry.
- Pairing code: 8 characters without look-alikes, shown XXXX-XXXX, valid 15 minutes, single use, only its hash kept; a new code may be asked for while the device is not paired.
- Device key: `fdd_<id>.<secret>`, shown once at pairing, only its hash kept. It is not yet accepted by the device API (part 2).
- Limits: 200 devices a tenant, 30 registrations an hour for a person, 10 pairing tries a minute for one place.
- A Tenant Administrator writes, a Viewer reads, platform roles are refused (a device belongs to a tenant).

## 4. Out of scope
The key check on the device API, the device column in the check log, limits per device, the capture agent, client certificates and signed requests (R66 onward).

## 5. Tests carried forward
All tests of S01 to S128.
