# PRD R51 / S101 - Bulk upload (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10). Stories: US-TEN03-003, US-TEN03-004, US-TEN03-009 (one pipeline).

## 2. Goals
A tenant Administrator sends many photos and one CSV list; the server checks the list, makes a job and returns at once; a worker enrols the people one photo at a time through the same enrolment pipeline as the device API; the Administrator reads the progress and a result report.

## 3. Decisions applied
- **The queue message and the report never hold a photo.** The start call keeps each photo **sealed** (AES-256-GCM with the secret cipher, context = job id and row number) in a short-lived slot table; the slot is deleted in the same transaction that writes the row's result. The worker unseals it in memory only. **This is the one place a photo is kept at rest, for minutes**; it follows the story rule "held in a short-lived slot and removed when processed". It is listed as an open point for ABC's privacy review.
- **Matching (B-03):** the list is a CSV with the header `employee_id,name,group`; each photo file is named after the employee ID (`E-1001.jpg` or `.png`, any capitals in the extension). The group may be written as its name (capitals and spaces ignored) or its ID, and must be an active group of the tenant.
- **Every list problem goes to the report, the rest still runs:** a bad row, a cell starting with = + - @, an unknown or deactivated group, the same ID twice in a list, an ID that already exists in the group, a row with no photo, a photo with no row. Only a problem with the whole call refuses it: more than 500 photos (400 TOO_MANY_PHOTOS), a bad header, an empty list, more than 500 rows, a photo name or base64 that is not valid, or two photos with the same ID.
- **The job is answered at once** (`queued`, or `done` when no row can run). Counts (processed, accepted, refused) are written by the worker after each row. A refused or failing photo is that row's result and the job continues; a failing photo shows only a fixed message, never the inner error.
- **Worker:** runs inside the admin API process (start-up hook) and takes one row at a time across tenants, oldest job first. With **no enrolment pipeline installed it takes nothing** and the jobs stay `queued` (the page says so). A separate worker process is a later deployment choice; the class does not depend on where it runs.
- Role: Administrator only, for both calls; another tenant's job and an unknown one are the same 404; the job id is an opaque UUID.
- Start needs an `Idempotency-Key`; the same key and body twice gives the same job.

## 4. Found while building
- **The story limits do not fit together:** 500 photos at up to 12 MB each cannot travel in the 50 MB request limit of Annex D.1. The call is capped by the request limit (413 above it); the page warns above about 35 MB of photos. ABC should say how large its photos really are (Q-NEW below).
- The job record and its audit entry are written by two writers (the audit has its own session, the known open point), so a failure between them could leave a job without its start audit entry.
- Rows enrolled before a failure are not rolled back with the rest of the job: one row is one transaction, as the story says.

## 5. Out of scope
Report retention (3 months, suggested B-05) and its clean-up job; a CSV download of the report (suggested, not agreed); resuming a job after the worker's process restarts is covered (jobs stay `running` and are picked up again) but a stuck job with no photo slot is not cleaned.

## 6. Tests carried forward
All tests of S01 to S100.
