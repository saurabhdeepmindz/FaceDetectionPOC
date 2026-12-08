# PRD R51 / S102 - Bulk upload page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10). Stories: US-TEN03-006, US-TEN03-007.

## 2. Goals
The Employee Photo Upload page gets its second tab, **Many employees**: choose photos and the list, start one upload, follow it, and read the report.

## 3. Decisions applied
- The page checks for comfort only: up to 500 photos, about 35 MB in all, JPEG or PNG by content; the server decides again.
- The page texts of the story are shown as written (the three lines about JPEG or PNG, the 500 limit and the 200 pictures before go-live).
- One Idempotency-Key per attempt; the same files tried again use the same key.
- The job id is held in the address (`?job=`), so the Administrator can leave and come back; the report is read again from the job. Polling every 3 seconds stops when the job has finished or the page is left.
- The counts shown are the server's, never added up from the rows. The result is written in words (Waiting, Accepted, Refused) with the reason code and hint as plain text.

## 4. Out of scope
CSV download of the report; deleting an upload.

## 5. Tests carried forward
All tests of S01 to S101.
