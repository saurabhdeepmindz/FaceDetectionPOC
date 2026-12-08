# Summary R25 / S50 - headers, refusal texts, log row and count (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | copy of the closing run of S49 |
| 2 Processing-time header test | done (J01, J02) |
| 3 RejectionReplyPolicy wiring | done; known codes use the standard text, unknown codes keep their own |
| 4 TestCheckRecordRows | done (J01, P01, S01) |
| 5 Unit of work in CallRecordService | done; row and count commit together (S03) |
| 6 Closing regression | 2366 passed, 3 xfailed, 0 failed |
| 7 Release gate R25 | Go (see RELEASE.md) |
