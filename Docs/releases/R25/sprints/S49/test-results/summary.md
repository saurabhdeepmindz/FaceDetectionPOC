# Summary R25 / S49 - active-only search, recognition settings, processing time (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | copy of the closing run of S48 |
| 2 TestActiveOnly | done; a switched-off person is not found by identify or verify; both search SQL texts filter on active and current |
| 3 RecognitionSettings | done; thresholds, top-k and search limits read from FDAPI_RECOGNITION_ settings |
| 4 ProcessingTimeMiddleware | done; X-Processing-Time-Ms added, a caller-sent value stripped |
| 5 Closing regression | 2360 passed, 3 xfailed, 0 failed; all gates PASS |
