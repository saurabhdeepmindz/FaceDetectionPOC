# Pipeline status - FaceDetectAPI (FDAPI)

Made 2026-12-23, after release R133 (R133 built and tested on branch release/R133-stored-photo-tuning, not merged or deployed: five tenant photo limits, live-person floor 0.45, console preset; no epic opened or closed); R129 (R129 built and deployed: tenant state change shows the short code to type and a reason of 10 to 500 characters with a counter); R128 (R128 built and deployed: the frame guide inspect-frame uses the same gate and limits as the checks; the testing checklist has API address and payload columns); R127 (R127 built and deployed: the tenant dashboard with decision mix, recent checks with person and match %, and the registered directory; R126 built and deployed: the platform dashboard with platform-wide graphs on the Platform Overview page; R125 built and deployed: the live check uses the group's gate limits and a console section sets them; R124 built: photos per check as a setting, one photo by default; R121 to R123 built, the epics that do not wait for ABC: signed requests for paired devices, gate limits per group with a protected change, load run, route inventory and the scale-out and acceptance runbooks; R117 to R120 built: capture agent flash step, key-based accuracy routes, allowance on the stand-alone check, report jobs; R108 to R115 built: P2 and P3 gap items, partly built ones completed in R114 and R115; A5 tuning, A8 kiosk deferred, A14 refused). Epics: 27 rows; built 18 (10 with nothing open, 8 with small items open); mostly built 7; partly built 2. Owner decisions of 11 December 2026 are listed under Blockers.

Legend: ✔ built, ◐ mostly built (some stories open), ◔ partly built, small items open = the epic works and is tested; only the listed items are left.


## A. Admin application (the console)

| Epic | Stories | Status | Built in | What is left | Needs |
|---|---|---|---|---|---|
| EPIC-TEN-02 | - | ✔ Built | R47 to R56 | Small open items are in its release note | - |
| EPIC-TEN-03 | - | ✔ Built | R47 to R56 | Small open items are in its release note | - |
| EPIC-TEN-04 | - | ✔ Built | R47 to R56 | Small open items are in its release note | - |
| EPIC-TEN-05 | - | ✔ Built | R47 to R56 | Small open items are in its release note | - |
| EPIC-TEN-07 | - | ✔ Built | R47 to R56 | Small open items are in its release note | - |
| EPIC-TEN-08 | - | ✔ Built | R47 to R56 | Small open items are in its release note | - |
| EPIC-PLT-03 | - | ✔ Built | R47 to R56, R126 | R126 added the platform dashboard (platform-wide graphs, numbers only) on the Platform Overview page | - |
| EPIC-SEC-01 Platform security | - | ✔ Built | as a platform | Three unused services kept by the owner's decision; clean-up closed | - |
| EPIC-TEN-10 Accuracy and speed dashboard | 14 | ✔ Built, small items open | R60, R73, R118 | The page shows "No evaluation run yet" until a real run is stored | Real models and ABC photos for a real run |
| EPIC-PLT-05 Tenant parameters with approval | 15 | ✔ Built, small items open | R62 to R68 | The platform-only parameters of the backlog: the list was never defined (owner decisions open since R75), so nothing can be built yet | Owner: name which parameters |
| EPIC-TEN-01 Tenant dashboard | 18 | ✔ Built, small items open | R58, R73, R76, R87 | Hourly roll-up job and latency histogram (measured in R97: needed only above about 10,000 checks a day) | - |
| EPIC-PLT-04 Platform administrators | 16 | ✔ Built, small items open | R59, R71 | Test packs | - |
| EPIC-TEN-09 Tenant users and roles | 14 | ✔ Built, small items open | R61 | The test pack | - |
| EPIC-TEN-06 Match strictness and policy | 14 | ✔ Built, small items open | R57, R84 | Reset to default (out of Phase 1, owner decision B7) and a value per group (waits for ABC answer Q-004). The live-person pass mark is applied from the saved value since R88 (checked 11 Dec 2026; this line was stale) | Owner decision on reset to default; ABC answer Q-004 |
| EPIC-PLT-01 Tenant onboarding and lifecycle | 14 | ✔ Built, small items open | R61, R72, R80, R89, R99, R100 | The purge after the keep period is built but off until you set TENANT_PURGE_ENABLED | - |
| EPIC-LGN-01 Sign-in and recovery | 23 | ◐ Mostly built | R67, R74, R79, R80 | The whole-console pack (022) and the sign-in security pack (023) | - |
| EPIC-PLT-02 Tenant limits and features | 12 | ◐ Mostly built | R57 to R68 | Owner decisions TBD-PLT02 accepted 9 Dec 2026 and built; no named story check is left (checked 11 Dec 2026) | - |

## B. Device API and SDK side

| Epic | Stories | Status | Built in | What is left | Needs |
|---|---|---|---|---|---|
| EPIC-API-01 Enrolment | 15 | ◐ Mostly built | R77, R78, R105 | Calibration and measurement on ABC pictures (real models on Railway too, checked 16 Dec 2026); duplicate-face guard built in R105 (owner decided: stays on) | ABC photos |
| EPIC-API-02 Recognition | 17 | ◐ Mostly built | R77, R78, R84, R119 | Measurement on ABC pictures | ABC photos |
| EPIC-API-03 Live-person check | 16 | ◐ Mostly built | R78, R83, R104, R106, R107, R109, R114, R117 | Infrared option; spoof measurement and calibration of low-light (R104) and head-turn (R106) values on ABC pictures; head-turn step (R107) and flash step (R117) built in the capture agent (other terminals still to add them) | ABC photos |
| EPIC-API-06 Operations and reports | 11 | ✔ Built | R86, R87, R91, R93, R95, R98, R120 | Nothing: the admin API with migration 0036 and the console run on Railway since 11 Dec, and a real report job was run and worked | - |
| EPIC-API-07 Privacy and data protection | 13 | ◐ Mostly built | R88 to R90, R96, R101 | The provider's written papers (encryption at rest, backups, restore test, region); a signed privacy statement | Hosting choice |
| EPIC-API-04 Presence gate | 7 | ✔ Built, small items open | R78, R103, R122, R125 | Gate limits per group and their protected change (R122); the live check uses them and the console section sets them (R125). Gate fallback decided: deny with a clear message (Q-017). Left: calibration on ABC pictures | ABC photos |
| EPIC-API-05 REST contract and terminal link | 15 | ✔ Built | R85, R92, R94 | Nothing: the optional signed webhook was declined by the owner on 11 December 2026 (Q-009 closed; the terminal passes the result on) | - |
| EPIC-API-08 Deployment and tenancy | 15 | ◔ Partly built | R69, R78, R123 | The device API is in the one-server package (since R78); scale-out written down in R123 (`SCALE-OUT.md`). Hosting is local and Railway for now (AWS maybe later), so the India cloud service and a second-copy test wait for that decision; the hosting test pack can be run on Railway | - |
| EPIC-API-09 NFR and acceptance | 19 | ◔ Partly built | R123 | Built in R123: load and spike run (`scripts/load_run.py`), route inventory report, acceptance runbook; tried only on a local test server. Left: real load figures, throughput on 8-core and T4 servers, accuracy and spoof evaluation on ABC photos, acceptance reports | ABC photos; a sized server |

## C. New epic recommended

| Epic | Stories | Status | Built in | What is left | Needs |
|---|---|---|---|---|---|
| EPIC-API-10 Device registry and access | - | ◐ Mostly built | R65 to R67, R72, R121 | Signed requests built in R121. The client certificate credential is not needed now (ABC's terminal is a PC with the capture agent). Left: the first real run on a gate PC | A gate PC |

## Blockers that are not code
- Still open: real ABC photos (about 200 labelled pictures and some attack pictures) for the first evaluation run and threshold tuning. The two models (AuraFace, MiniFASNet) are public and are fetched by us; they are not an ABC input. Real models run on the owner's PC and on Railway (`PIPELINE_STAND_INS=false`, checked 16 December 2026; a device API test with real photos passed, see `Docs/customer-testing/TESTING-REPORT-2026-12-16.md`).
- **Decided by the owner on 11 December 2026:** ABC's terminal is a normal PC with a built-in webcam (the capture agent applies; no vendor terminal, no client certificate needed for now); the webhook is **not built** (Q-009 closed); **photos per check: one**, kept as a setting (platform setting `FDAPI_RECOGNITION_PHOTOS_PER_CHECK`, agent `--photos` or `FDAPI_PHOTOS_PER_CHECK`; R124); gate fallback: **deny with a clear message** (Q-017 closed).
- **Hosting (owner, 11 December 2026): local and Railway for now (Railway already deployed); AWS (Mumbai) possibly later.** No AWS work is planned.

## Releases done
R14 to R115 and R117 to R129 (the admin epics, the device registry, deployment, the real models, privacy, metrics, result block, conformance pack, reports, the head pose, low-light, duplicate guard, head-turn and flash steps, the P2 and P3 gap items, key-based accuracy routes, allowance on the stand-alone check, report jobs, signed requests for paired devices, gate limits per group, load run and route inventory). R116 is not used. R121 to R123 were pushed and deployed to Railway on 11 December 2026 (migration 0037 applied); R124 was deployed to the recognition API; R125 to R127 were pushed and deployed on 11 December 2026 (migration 0038 applied). Mail from Railway works (Office 365, 10 December 2026). The full map is `Docs/releases/planned/EPIC-RELEASE-SPRINT-MAP.md`; the detail is `Docs/releases/planned/PENDING-EPICS.md`.
