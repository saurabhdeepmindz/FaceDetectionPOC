# CR-FDAPI-0002 - P2 and P3 items of the gap analysis (v0.1)

Raised 10 December 2026 by the project team; the owner asked for the P2 and P3 items to be built after P1 and said "I will go with your recommendations". Follows CR-FDAPI-0001.

| Release | Sprints | Story | Gap | What |
|---|---|---|---|---|
| R108 | S215, S216 | US-API02-018 | A6 (P2) | Ambiguous-match flag on identify |
| R109 | S217, S218 | US-API03-020 | A7 (P2) | Richer burst signals: border movement and screen pattern |
| R110 | S219, S220 | US-TEN10-015 | A9 (P2) | Genuine and attack benchmark: the trial runner |
| R111 | S221, S222 | US-API08-016 | A10 (P2) | Database backup and restore test |
| R112 | S223, S224 | US-API02-019 | A11 (P3) | Identify every face of one photo |
| R113 | S225, S226 | US-API06-012, US-API08-017 | A12, A13 (P3) | Extra metrics and the one-server setup script |
| - | - | - | A8 (P2) | Kiosk screen: **deferred** (R-3) |
| - | - | - | A14 (P3) | Platform face directory: **refused** (R-5) |
| - | - | - | A5 | Tuning on ABC's pictures: **pending**, first local look done |

## Contract change
Additive only: new reply field `ambiguous_match` on identify; new route `POST /v1/faces/identify-multi` (off unless the platform owner switches it on; 403 `FEATURE_NOT_ENABLED` otherwise). No code removed or renamed; the two new burst rules reuse the existing reason codes.

## Decisions
All choices are in `Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md` (R-1 to R-15). The per-tenant switch for the duplicate guard comes later, not now (owner, 10 December 2026).

## Completion of the partly built items (11 December 2026)
| Release | Sprints | Story | Gap | What |
|---|---|---|---|---|
| R114 | S227, S228 | US-API03-021 | A7 (completion) | Nose parallax and a real flash-colour check |
| R115 | S229, S230 | US-API08-017 | A13 (completion) | Setup script: Docker install, swap size and tunnel on request |
| - | - | US-TEN10-015 | A9 | Closed without new code: the Accuracy page already has the curves and the CSV export; the runner came in R110 |
| R117 | S231, S232 | US-API03-022 | A7 (agent side) | Capture agent flash-colour step; flash challenge id `fl-` |
| R118 | S233, S234 | US-TEN10-005, 008 | A9 (routes) | Key-based accuracy routes and the test pack |
| R119 | S235, S236 | US-PLT02-006 | - | Allowance counts the stand-alone live-person check; on by default |
| R120 | S237, S238 | US-API06-013 | - | Report jobs, signed download links, schedules |
| R121 | S239, S240 | US-API10-009 | - | Signed requests for paired devices (EPIC-API-10) |
| R122 | S241, S242 | US-API04-003, 004 | - | Gate limits for each group with a protected change (EPIC-API-04) |
| R123 | S243, S244 | US-API09-005, 006, 007 | - | Load and spike run, route inventory, scale-out and acceptance runbooks |
| R124 | S245, S246 | US-API02-002 | - | Photos per check as a setting (one by default) |
| R125 | S247, S248 | US-API04-003, 004 | - | Group gate limits used by the live check; console section |
| R126 | S249, S250 | US-PLT03-020, 021 | - | Platform dashboard: platform-wide graphs on the Platform Overview page |
| R127 | S251, S252 | US-TEN01-030 to 032 | 0038 | Tenant dashboard: decision mix, recent checks with person and match %, registered directory |
