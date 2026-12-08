# S103 test summary (2026-12-08)

| Suite | Baseline (R51 gate) | Closing S103 |
|---|---|---|
| Backend pytest | 3256 passed, 0 skipped, 3 xfailed | 3300 passed, 0 skipped, 3 xfailed (44 new) |
| Vitest | 963 | see S104 |
| Playwright | 175 passed, 2 known failures, 1 skipped | see S104 |
| PostgreSQL gate | 37 passed | 41 passed (4 new: the device role reads only its own limits, switches and usage and sees a saved change on the next call; the switch upsert and a missing row is off; the device role cannot write the switches or the warning flags; the warning once a month at 80 per cent and a suspended tenant not warned) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) - all pass.

## New tests (44)
Policy (the 80 per cent line and small allowances), limit reader / allowance / capability services, warning service and its loop, the capability and allowance routes (read by both roles, audited change, bad names, offboarded), and the device API with the tenant's saved limit, the allowance setting, the standalone and infrared switches and a failing read.

## Found while building
- Nothing is reachable in production until the device API has its key check and pipelines.
- The structure check stopped two first attempts: the reader's SQL must sit in a `repositories/<entity>/database.py`, and an app may not import another app (the loop now lives in the service).

Result: no test lost. Go.
