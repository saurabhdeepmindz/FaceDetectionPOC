# Dashboard speed on a large check log

Measured 10 December 2026 with `scripts/db/run_dashboard_speed.sh` (needs Docker; starts a throwaway PostgreSQL 16, fills the check log with made-up checks of one made-up tenant, times each dashboard read five times as that tenant, removes everything). Counts and times only; no photo or person is made. **The numbers are from a laptop container, not a production server**: read them as a comparison between sizes, not as a promise.

Run it again: `bash scripts/db/run_dashboard_speed.sh 3000000` from `source-code/` with the backend virtual environment on PATH.

## 300,000 checks in 92 days (about 3,300 a day)
| Window | Read | Fastest ms | Middle ms | Slowest ms |
|---|---|---|---|---|
| 1 day | figures | 44 | 64 | 70 |
| 1 day | reasons | 41 | 72 | 76 |
| 1 day | extras | 144 | 193 | 248 |
| 1 day | series (hour) | 53 | 63 | 73 |
| 1 day | has_data | 2 | 2 | 3 |
| 7 days | figures | 120 | 142 | 192 |
| 7 days | reasons | 62 | 91 | 115 |
| 7 days | extras | 191 | 232 | 365 |
| 7 days | series (day) | 113 | 136 | 216 |
| 7 days | has_data | 3 | 3 | 6 |
| 31 days | figures | 272 | 323 | 704 |
| 31 days | reasons | 50 | 71 | 121 |
| 31 days | extras | 220 | 275 | 608 |
| 31 days | series (day) | 310 | 495 | 694 |
| 31 days | has_data | 2 | 3 | 3 |

Slowest single read: 704 ms.

## 3,000,000 checks in 92 days (about 33,000 a day)
| Window | Read | Fastest ms | Middle ms | Slowest ms |
|---|---|---|---|---|
| 1 day | figures | 287 | 317 | 1794 |
| 1 day | reasons | 262 | 331 | 455 |
| 1 day | extras | 766 | 1008 | 1076 |
| 1 day | series (hour) | 311 | 383 | 476 |
| 1 day | has_data | 2 | 3 | 4 |
| 7 days | figures | 459 | 698 | 863 |
| 7 days | reasons | 258 | 344 | 383 |
| 7 days | extras | 896 | 964 | 1261 |
| 7 days | series (day) | 705 | 979 | 1051 |
| 7 days | has_data | 2 | 3 | 5 |
| 31 days | figures | 1946 | 2514 | 2795 |
| 31 days | reasons | 305 | 436 | 555 |
| 31 days | extras | 1631 | 1821 | 3015 |
| 31 days | series (day) | 2615 | 3316 | 3635 |
| 31 days | has_data | 4 | 4 | 6 |

Slowest single read: 3635 ms.

## How to read this
- The dashboard reads the raw check log. Its slowest reads are the exact 95th percentile (figures), the busiest minute and spoof reasons (extras) and the graph points (series).
- **At about 3,300 checks a day** every read is under 0.7 s even for 31 days. No roll-up is needed.
- **At about 33,000 checks a day** a 7-day view (the default) needs about 0.7 s for the tiles, 1 s for the extra panels and 1 s for the graph (together about 2 to 3 s when read one after the other); a 31-day view needs 2.5 to 3.5 s for each of those reads, so about 7 to 9 s together. That is too slow for a landing page.
- So the hourly roll-up of the LLD (EPIC-TEN-01, story 006) pays off from roughly **10,000 checks a day** and long periods. ABC's real volume is not known yet; it comes with the load run.
- The cost of the roll-up: a new table and an hourly job, and the 95th percentile would come from a histogram (a close estimate) instead of the exact figure.
