# PRD R53 / S106 - The Tenant Usage page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN08-001, US-TEN08-002.

## 2. Goals
The menu item Tenant Usage opens a page with the allowance meter, the month totals, the days newest first, a month choice and an Export CSV button.

## 3. Decisions applied
- Two cards: **Allowance this month** (checks used of the allowance in words and a bar, photos received, a warning from 80 per cent, a used-up message) and **Days** (table with a total row).
- The figures are the server's own; the page never adds them up. Months offered: this month back to the oldest kept month.
- A Viewer sees the line "You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9)." and has the same buttons (there is nothing to change).
- Export CSV asks for the days now shown and saves the file; the button is off while it runs; a refusal is said in words.
- A month with nothing counted shows "No usage yet".
- Wording is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
Charts, the platform usage report, printing.

## 5. Tests carried forward
All tests of S01 to S105.
