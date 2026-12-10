# PRD R60 / S120 - Accuracy and Speed Dashboard page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
9 tasks (limit 10). Stories: US-TEN10-009, 010, 011, 012, 013, 014.

## 2. Goals
The page behind the Accuracy and Speed Dashboard menu item: the table first, then the threshold curve, the spoof-check errors and the speed by step.

## 3. Decisions applied
- Every status is a word and a shape (filled circle, triangle, square, open circle), never colour alone.
- The two lines of a curve differ by solid and dotted, so they differ without colour; the chosen threshold is marked with a dashed line and its words.
- Each panel switches between graph and table and has its own Export CSV; the note for an export shows in that panel only.
- With no evaluation run the page says so and still shows the live speed. A run older than 90 days shows a banner naming its date.
- A Viewer sees the read-only line and can still read and export.
- Wording is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
Choosing a period or a gate; a button that starts an evaluation.

## 5. Tests carried forward
All tests of S01 to S119.
