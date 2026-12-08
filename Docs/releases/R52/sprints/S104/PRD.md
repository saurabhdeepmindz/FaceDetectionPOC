# PRD R52 / S104 - Allowance and capabilities on the tenant page (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-PLT02-009, US-PLT02-010.

## 2. Goals
The tenant page of the platform console shows the checks used this month and lets a Super Administrator switch the two capabilities on or off.

## 3. Decisions applied
- Two new cards under the Limits card: **Allowance this month** (checks used of the allowance, a bar, a warning from 80 per cent, "used up" at 100 per cent, and whether the warning was raised) and **Capabilities** (two ticks and one Save button).
- The figures are the server's own; the page never adds them up. The page does not decide what a limit means: the server refuses each change again.
- Support reads both cards; only a Super Administrator has the Save button; an offboarded tenant is shown fixed.
- A failed read of the allowance does not hide the capabilities; a failed read of the capabilities shows an alert with a retry and leaves the rest of the page.
- Wording of the new cards is suggested (`[S]`) for ABC to confirm.

## 4. Out of scope
The limits page of the tenant list picker (US-PLT02-002 is the existing list), unsaved-changes prompt, the Platform Overview list.

## 5. Tests carried forward
All tests of S01 to S103.
