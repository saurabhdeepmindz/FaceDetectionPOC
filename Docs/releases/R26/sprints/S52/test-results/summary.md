# Summary R26 / S52 - limits, photo checks, API tests (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | copy of the closing run of S51 |
| 2-3 Image and photo-list checks | already in `PhotoInput` and the capture stage (decode, size, pixel and count caps); covered by the 112 enrol input cases and the new request tests |
| 4 Rate limit on verify and identify | done; per-key limit, 429 with headers (TC-API02-011-S01) |
| 5 Key dependency | done in S51 (same guard) |
| 6 Dependency audit | `gate_dependency_audit.py ..` passes |
| 7 TestVerifyIdentifyApi | done (P01 verify, P02 identify, limit and suspension) |
| 8 Closing regression | 2376 passed, 3 xfailed, 0 failed |
| 9 Release gate R26 | Go (see RELEASE.md) |
