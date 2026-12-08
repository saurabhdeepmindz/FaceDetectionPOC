# PRD R40 / S80 - Forgot-password page and the release gate (front end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10): baseline, form check and wording, hook, page, route and page file, browser tests, look and layout tests, front-end gates, closing, release gate. Story US-LGN01-020 (person asks for a password or app reset).

## 2. Goals
The Forgot password link of the sign-in page and the I cannot use my app link of the code step open a working page: the person enters the username, chooses what to reset (password, app, both) and is told that the approver was asked, in the same words whoever they are; nothing says whether the account exists. The sprint is done when its tests and the S-series cases pass, S01 to the previous sprint stay green and the results are saved in `test-results/`.

## 3. Decisions applied
- The page speaks of a password, an app or both (the HF page spoke only of a password; the app wording was not drawn, AC-LGN-01-17). The wording of the choice and of the confirmation is suggested (`[S]`) and goes to ABC.
- No address is asked for: the approver is chosen by rule L-D3 and the link goes to the address on the account.

## 4. Out of scope
The approver's list and Approve button; a mail provider.

## 5. Tests carried forward
All tests of S01 to S79: the closing counts of S79.
