# PRD R67 / S133 - Limit per device, saved sign-in settings, expiry job

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
7 tasks (limit 10). Stories: US-API10-008, US-LGN01-005, US-PLT05-005 (server part), US-PLT05-008 (job).

## 2. Goals
Close the small items left by R62 to R66: a request limit per device, the sign-in limits kept in the database and changed by the platform owner, the read route for the direct-change screen, and the hourly job that expires old parameter requests.

## 3. Decisions applied (recommended, to confirm)
- A device limit can only lower the tenant limit; the lower number counts.
- The device limit is read at the door through a one-minute memory, so a change reaches the device API within a minute.
- Only a Super Administrator changes the sign-in settings; Support reads. The ranges stay as built: 3 to 20 wrong tries, 5 to 60 idle minutes.
- The expiry job runs every hour beside the admin API, the same way as the allowance job; running it twice does nothing the second time.

## 4. Out of scope
The capture agent; client certificates and signed requests; sending mail.

## 5. Tests carried forward
All tests of S01 to S132.
