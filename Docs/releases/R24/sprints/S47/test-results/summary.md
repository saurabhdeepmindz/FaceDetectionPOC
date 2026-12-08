# Summary R24 / S47 - EPIC-API-01 tests, sandbox and quality set (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | 2174 passed, 3 xfailed |
| 2 Dependency audit in the build | already in the Jenkinsfile; passes |
| 3-4 Sandbox | done (`SandboxKeyPolicy`, tenant gate with test-key pairing) |
| 5-6 Enrol API tests and journey | done on memory stores |
| 7-8 Tenant boundary and input security | done; PostgreSQL race test added |
| 9 Quality set | done with the new `ProfileGateService` and a labelled set of 21 cases |
| 10 Closing regression | 2342 passed, 3 xfailed, 0 failed |

Expected failures (3): incident-plan walk-through, threat-note review (owner rows), list-route row.
