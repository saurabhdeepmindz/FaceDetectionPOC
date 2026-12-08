# Summary R27 / S53 - test pack of the recognition routes (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | copy of the closing run of S52 |
| 2 FakeAttendanceSystem | done (P02, E02: attendance stays in ABC's system) |
| 3 Terminal journey | done (E01: result in the same reply, nothing later; no attendance table or webhook) |
| 4 Tenant boundary, recognition | done (S01 to S05 on verify and identify; S06 row-level check on PostgreSQL) |
| 5 FAR/FRR/APCER/BPCER | done on seeded stand-in scores (DS-10); real figures need ABC pictures |
| 6 Search recall and time | done on PostgreSQL at 100,000 faces: see the finding and fix in `releases/R27/FINDING-search-time-100k.md` |
| 7 Locust plan | written; locust is not installed here, so the plan itself was not run |
| 8 Data set | DS-10 added |
| 9 Closing regression | 2407 passed, 3 xfailed, 0 failed |
