# S99 test summary (2026-12-08)

| Suite | Baseline (R49 gate) | Closing S99 |
|---|---|---|
| Backend pytest | 3212 passed, 0 skipped, 3 xfailed | 3238 passed, 0 skipped, 3 xfailed (26 new) |
| Vitest | 904 | see S100 |
| Playwright | 161 passed, 2 known failures, 1 skipped | see S100 |
| PostgreSQL gate | 37 passed | 37 passed (the journey enrols with the real store, repeats the key, refuses a duplicate, a bad group and a platform person, replaces the photo keeping history with one current record, answers 404 for an unknown person, and checks the audit and that no photo text is in it) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) — all pass.

## New tests (26)
23 route tests (enrol: details, audit without photo or name, tenant from the session, same key twice, no key, duplicate ID, group rule, bad values, not-base64 photos, over 5 MB, unknown fields, viewer and platform, a refused photo stores nothing, no pipeline is 503, the person is in the list; replace: details kept, other keys passed on, refused photo keeps the old face, deactivated 409, same 404 for another tenant and an unknown person, roles, bad input, no key, same key twice, no pipeline 503) and the rest of the count in the existing suites that read the route list.

## Found while building
- The console API body-size cap was not installed in `main.py`; fixed in this sprint (task 7).
- The enrolment store replaces a person's whole details record; the replace sends the full record back so nothing is lost.

Result: no test lost. Go.
