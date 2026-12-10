# PRD R69 / S137 - Images and compose

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
5 tasks (limit 10). Story: US-API08-001 (single-server form).

## 2. Goals
The admin API and the console run as container images from one compose file.

## 3. Decisions applied (recommended)
- One backend image for the admin API, migrations and the first-admin script.
- Only the console and the admin API are published, on 127.0.0.1, for an HTTPS reverse proxy.
- The server starts in the development profile (no TLS on the private Docker network); production needs TLS first (guide section 8).

## 4. Out of scope
The device API container; hosting provider; TLS to the database.

## 5. Tests carried forward
All tests of S01 to S136.
