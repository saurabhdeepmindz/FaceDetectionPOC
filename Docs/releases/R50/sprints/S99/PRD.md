# PRD R50 / S99 - Photo upload of one employee (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN03-001, US-TEN03-002, US-TEN03-009 (one pipeline), US-TEN03-011 (limits).

## 2. Goals
A tenant Administrator adds one person with a photo, or replaces a person's photo, from the console. The console does not make a second pipeline: the photo goes through the same enrolment pipeline as the device API (quality gate, live-person check, template, one transaction), so a face record has the same quality whichever way it was made.

## 3. Decisions applied
- **The photo is one plain base64 text up to 5 MB** (the same shape as the device API's `image`); a link, a data URL or spaces are refused before any work. The console never opens it; the pipeline's decoder does.
- **The photo is never stored, logged or audited.** The audit holds the person's internal id and the field names only.
- **Enrol**: the group must be an **active group of the tenant** (R48); the same employee ID already in that group is 409 `duplicate_id` (the device API upserts; the console refuses, as the story says). The person is created and the face record written in one transaction by the pipeline's store.
- **Replace**: the person is named by the internal id; a deactivated person is 409 `deactivated`; the name, group and every detail key (also those a terminal wrote) are passed on unchanged, so only the face changes. The earlier face record is kept as history and marked not current.
- A refused photo is the pipeline's own 422 with its code and hint; nothing is stored and the old face stays.
- Both calls need an `Idempotency-Key`; the same key and body twice runs the pipeline once.
- **No pipeline installed is 503** (fail closed). The real picture models (AuraFace, MiniFASNet) and OpenCV measuring need the model files and the ABC photos, which are not here yet; the pipeline is installed on `app.state.enrolment_pipeline` when they are. The PostgreSQL journey runs the real store with stand-in models.
- Only an Administrator; a Viewer and a platform person get 403 before anything runs; another tenant's person and an unknown one give the same 404.

## 4. Found while building
- **The console API had no body-size cap**: `AdminBodySizeMiddleware` existed and was tested, but `main.py` did not install it. It is installed now (cap `max_request_megabytes`, 50 by default); a photo call is the first route that makes this matter.
- The enrolment store replaces a person's whole details record; the console replace therefore sends the full record back. (A terminal enrolling the same person again still replaces it, as before.)

## 5. Out of scope
Bulk upload with a list (US-TEN03-003, 004, 006, 007) comes in the next release: it needs a queue job and a worker. The Replace photo button in Employee List is not drawn in the customer's screens (B-01); the route is ready.

## 6. Tests carried forward
All tests of S01 to S98.
