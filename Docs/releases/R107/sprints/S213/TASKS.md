# Tasks R107 / S213

Version 0.1 - cut 10 December 2026. Status: **Done (10 December 2026)**. Cut by the owner's instruction to build the terminal's turn-your-head step.

- [x] Task 1: Tests first: the agent follows a real challenge reply to the real complete-route body; unreadable challenge, failed turn, second challenge, ended token (P0)  [US-API03-019]
  - Completed: 10 December 2026 - built

- [x] Task 2: `ApiError` keeps the reply code and `details`; `ApiClient.complete_head_turn` and `complete_body` (P0)  [US-API03-019]
  - Completed: 10 December 2026 - built

- [x] Task 3: `CaptureAgent` follows `HEAD_TURN_CHALLENGE_REQUIRED` once: checks token and direction, tells the person which way to turn, takes 5 photos 0.4 s apart after a 1 s pause, sends them with the token (P0)  [US-API03-019]
  - Completed: 10 December 2026 - built

- [x] Task 4: A failed turn is shown as not recognised and never retried; an ended token asks for a new try; a second challenge is not followed (P0)  [US-API03-019]
  - Completed: 10 December 2026 - built

- [x] Task 5: The command line prints the instruction; README of the agent updated (P0)  [US-API03-019]
  - Completed: 10 December 2026 - built

- [x] Task 6: Contract tests in `tests/api/test_capture_agent_contract.py` (body accepted by the real schema, real error body read by the agent) (P0)  [US-API03-019]
  - Completed: 10 December 2026 - built
