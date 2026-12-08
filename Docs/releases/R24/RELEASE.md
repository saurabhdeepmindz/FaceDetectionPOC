# Release R24 - Device API (EPIC-API), sprints S47 and S48

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Status: **Released (7 Dec 2026)**.

## Scope
See `releases/planned/ROADMAP-API-R14-onward.md` (row R24). At most 10 tasks a sprint.

## Client UAT
None: no screen in this release.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 2349 passed, 3 xfailed (2 owner rows, 1 list-route row), 0 failed; Vitest 120; Playwright 13 passed + 3 known failures (front end unchanged, not re-run) |
| Regression of this release | S47 and S48 tests pass (175 new tests: enrol API, journey, tenant boundary, input security, quality set, load script, gate, sandbox, tenant gate) |
| Security (S) cases | TC-API01-007-J01 (suspended tenant), TC-API01-012-S01 (sandbox pairing), TC-API01-014-S01..S05 (tenant boundary, hostile input, challenge replay, create race on PostgreSQL); static, secrets, structure, bandit, dependency audit pass. Not run: real pictures and real models (not installed here) |
| PostgreSQL 16 run (PA-01) | Pass: migrations up, down, up; tests/postgres 15 passed (adds the two-connection create race) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (7 Dec 2026). EPIC-API-01 is complete on stand-ins. Carried: real measuring of pictures (OpenCV, face detector) and the real AuraFace model, ABC pictures for the quality set, the employee list screen (EPIC-TEN-02), monthly allowance (usage epic), production wiring of the pipelines in `create_app` |
