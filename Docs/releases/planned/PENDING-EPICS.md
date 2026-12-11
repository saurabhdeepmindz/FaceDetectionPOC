# Epics still pending after R125

Written 2026-12-08, refreshed after every release (the owner's standing request). Status is by story, read from the release notes R14 to R123 and the story lists of the 25 epics. **Built** = in a closed release and tested; **Partly** = some stories built; **Open** = nothing built.

## Admin application (the console)
| Epic | Status | What is left |
|---|---|---|
| EPIC-TEN-10 Accuracy and speed dashboard (14 stories) | **Built in R60** except the open items | Nothing but a real run: the key-based routes (005) and the test pack (008) were built in R118. The evaluation command exists since R73; the scores file for a real run needs the real models and ABC photos, so the page shows "No evaluation run yet" until one is stored |
| EPIC-PLT-05 Tenant parameters with approval (15 stories) | **Built in R62 (back end), R63 (screens, strictness through approval), R67 (direct-change screen, hourly expiry job) and R68 (decision notice, tenant picker)** | Pending: the platform-only parameters of the backlog (the list was never defined; the owner must name them) |
| EPIC-TEN-01 Tenant dashboard (18 stories) | Built in R58 except the open items | An hourly roll-up job and latency histogram (measured in R97: not needed below about 10,000 checks a day; see `Docs/runbook/DASHBOARD-SPEED.md`) (the key-based routes under `/v1/telemetry` were built in R87) (auto-refresh was built in R76; the panels spoofs by reason, busiest minute and server errors were built in R73) |
| EPIC-PLT-04 Platform administrators (16) | Built in R59 except the open items | The test packs (the action-log screen exists; a tenant Administrator can be removed since R71) |
| EPIC-TEN-09 Tenant users and roles (14) | Built in R61 except the open items | The test pack; the Viewer read-only notice already exists on the other pages |
| EPIC-PLT-01 Tenant onboarding and lifecycle (14) | Mostly (the written reason for every status change built in R61) | The deletion at offboarding (owner rule: storage is deleted, all other data stays inactive for the record; face data is deleted at offboarding since R89; the purge of the other records after the keep period was built in R99 and is off until you switch it on), the separation pack (014) was built in R100 as a PostgreSQL proof of tenant isolation on every table. The keep period is per tenant since R72 |
| EPIC-LGN-01 Sign-in and recovery (23) | Mostly (lock and idle limits kept and changed by the platform owner in R67) | The whole-console pack (022), the sign-in security pack (023); the recovery notice (017) is built in R74; sending mail (012): the mail login works since 9 December, the sending of invitation and reset mails can now be tried on the deployed console |
| EPIC-PLT-02 Tenant limits and features (12) | Mostly | Owner decisions below were accepted 9 Dec and are built; no named story check is left |
| EPIC-TEN-06 Match strictness and policy (14) | Built in R57 except the open items | Reset to default, a per-group value, the policy-change section of the Audit Log Viewer, the live-person pass mark applied from the saved value (the checks read the saved strictness, face size and head angle since R84) |
| EPIC-TEN-02, 03, 04, 05, 07, 08 and EPIC-PLT-03 | Built (R47 to R56) | Small open items are in each release note |
| EPIC-SEC-01 Platform security | Built as a platform | The owner decided to keep the three unused services (`PasswordService.request_reset`, `SignInService`, `UserService.change_role`); clean-up closed |

## Device API and SDK side (stand-ins only, no real models yet)
| Epic | Status | What is left |
|---|---|---|
| EPIC-API-01 Enrolment (15) | Real models on your PC since R78 (stand-ins on Railway); duplicate-face guard built in R105 | Calibration and measurement on ABC pictures (also the duplicate threshold 0.52); owner decided 10 Dec: guard stays on |
| EPIC-API-02 Recognition (17) | Real models on your PC since R78 | Measurement on ABC pictures (the allowance and request limit have been read from tenant limits in the live path for a long time; the stand-alone live-person check counts against the allowance since R119, and enforcement is on by default; photos per check is a setting since R124, one by default) |
| EPIC-API-03 Live-person check (16) | Real model (MiniFASNet) on your PC since R78; low-light relief built in R104; head-turn challenge and `/v1/faces/challenge-complete` built in R106 | Infrared option, spoof measurement and calibration of the challenge and low-light values on ABC pictures; the capture agent follows the head turn since R107 and the flash colours since R117 (`--flash`, needs a screen); other terminals (ABC's make unknown) must add the same step; a try with a real camera and person |
| EPIC-API-04 Presence gate (7) | Real measurements since R78; 3D head pose built in R103; gate limits per group with a protected change built in R122; **the live check uses the group's limits and the console section exists since R125**; Mostly | Calibration on ABC pictures (gate fallback decided 11 Dec: deny with a clear message, Q-017) |
| EPIC-API-05 REST contract and terminal link (15) | **Built** | Nothing: the optional signed webhook was declined on 11 December 2026 (the reason code list, OpenAPI files and the integration guide were made in R85; the terminal result block and the conformance pack in R92) |
| EPIC-API-06 Operations and reports (11) | Mostly | Built in R120 (jobs, signed links, schedules, console section); migration 0036 passed the PostgreSQL gate and the admin API and console run it on Railway since 11 Dec; a real report job was run there and worked (CSV reports as one request were built in R93, the console Reports page in R95) (the metrics route and monitoring hook-up were built in R91) (readiness and stage timings built in R86) (loading the models at start was built in R87) |
| EPIC-API-07 Privacy and data protection (13) | Mostly (R88 to R90: erase a person, deletion record, audit, offboarding deletion, proof tests, privacy proof pack) | The provider's written papers (encryption at rest, backups with a restore test, region, backup deletion; checklist in `Docs/privacy/PROVIDER-PAPERS-CHECKLIST-v0.1.md`) and a signed privacy statement (draft written 11 Dec in `Docs/privacy/PRIVACY-STATEMENT-DRAFT-v0.1.md`); hosting evidence re-run on live Railway 11 Dec, 15 of 15 passed (`Docs/releases/planned/hosting-evidence-railway-2026-12-11.md`); the script for TLS, headers and database encryption was built in R101 (the proofs as tests and the privacy proof pack were built in R90; the purge of stale held photos after 7 days in R96) |
| EPIC-API-08 Deployment and tenancy (15) | Partly (R69: single-server deployment of the admin application; the device API has been in the package since R78; scale-out written down in R123, `Docs/runbook/SCALE-OUT.md`) | Hosting is local and Railway for now (AWS maybe later), so the India cloud service and a second-copy test wait for that decision; the hosting test pack can be run on Railway |
| EPIC-API-09 NFR and acceptance (19) | Partly (R123: load and spike run, route inventory report, acceptance runbook; tried only on a local test server) | Real load figures, throughput on 8-core and T4 servers, accuracy and spoof evaluation on ABC photos, acceptance reports |

## New epic recommended
| Epic | Status | What it is |
|---|---|---|
| EPIC-API-10 Device registry and access | **Parts 1 to 3 built (R65, R66, R67) and signed requests built in R121** | Each physical device has its own identity; sign-in by API key, paired device key or a signed request (the device signs each call; R121). R72 built the capture agent. The client certificate credential is not needed now (ABC's terminal is a PC with the capture agent, decided 11 Dec). Left: the first real run on a gate PC. See `Docs/modules/API/DEVICE-ACCESS-DESIGN-v0.1.md` and `Docs/runbook/SIGNED-REQUESTS.md` |

## Deferred by the owner (9 December 2026)
| Item | Epic | Why deferred |
|---|---|---|
| Reset to default | EPIC-TEN-06 | Left out of Phase 1 (decision B7) |
| Value per group (site) | EPIC-TEN-06 | Waits for ABC's answer to Q-004 |
| Checks read the saved policy values; 30-second delay from save to use | EPIC-TEN-06 | **Built in R84** (except the live-person pass mark) |
| Test packs (sign-in security, whole console, action log, tenant users) | EPIC-LGN-01, PLT-04, TEN-09 | **Made in R75** (`Docs/releases/R75/test-packs/`) |
| Policy-change section in the Audit Log Viewer | EPIC-TEN-06, TEN-07 | **Built in R75** |

## Owner decisions made on 9 December 2026
TBD-PLT02-01 keep RATE_LIMIT_EXCEEDED; -03 warn at 80 per cent and stop at 100; -05 console flag, e-mail later; -06 two capabilities, off by default; -15 apply from the next request. Hosting: India near New Delhi (AWS Mumbai for production). Mail: deferred; tenants get a one-time link (R80).

## Blockers that are not code
Real ABC photos for the first evaluation run (the two models are public and are fetched by us; real models run on the owner's PC and Railway still runs stand-ins). **Decided on 11 December 2026:** ABC's terminal is a normal PC with a built-in webcam (OI-002); the webhook is not built (Q-009); photos per check is one and is a setting (Q-002, Q-008; R124); the gate fallback is deny with a clear message (Q-017); hosting is local and Railway for now, AWS maybe later (API-08-007).

## Suggested next releases (to confirm; the full map with priority is `EPIC-RELEASE-SPRINT-MAP.md`)
1. **R103 to R107:** done (R107 = the capture agent's head-turn step) (the P1 items of the gap analysis: 3D head pose, low-light relief, duplicate-face guard, head-turn challenge). **R108 to R113:** done (P2 and P3: ambiguous-match flag, screen-attack rules, trial runner, backup and restore test, group-photo identify, metrics and server setup script). **R121 to R123:** done, pushed and deployed on 11 Dec (signed requests for paired devices, gate limits per group, load run, route inventory, scale-out and acceptance runbooks). **R124:** photos per check as a setting (pushed and deployed to the recognition API on 11 Dec). **R125:** the live check uses the group's gate limits and a console section sets them (built locally). **R117 to R120:** done (capture agent flash step, key-based accuracy routes and test pack, allowance on the stand-alone check, report jobs). **R114 and R115:** done (nose parallax and a real flash-colour check; Docker install, swap size and tunnel flags in the setup script); A9 closed without new code. **Pending from that analysis:** A5 tune the thresholds on ABC pictures (blocked by the pictures; a first local look is in `Docs/reports/LOCAL-PICTURE-CHECK-2026-12-10.md`); A8 kiosk screen deferred (R-3); terminals other than the capture agent must ask for flash colours and show them before the flash check can run; A14 refused (R-5). Recommendations accepted by default: `Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md`.
2. **R62 to R102:** done (the admin epics, the device registry, the saved sign-in settings, the deployment with the production profile, removal of a tenant Administrator, the keep period per tenant, the capture agent, the dashboard extra panels, the evaluation command, the start and stop scripts).
3. **Now (you):** put the release on a real server (`DEPLOY-ADMIN.md`, `START-STOP.md`), get the mail settings, run the acceptance round, and try the capture agent on a gate PC.
4. **R75 (Priority 2):** the test packs; the policy refinements (reset to default, per-group value, policy-change section) once you decide whether they belong in Phase 1.
5. **R107 onward:** real models on a server or Railway if you want them there; ABC photos to measure accuracy and spoof detection; then the last of the privacy epic (hosting evidence, a signed privacy statement).

 