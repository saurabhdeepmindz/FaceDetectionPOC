# Epics mapped to releases and sprints, with priority

Version 0.1 - written 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Audience: the owner (Deepmindz presales). Dates are filled at sprint planning, not guessed. Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## 1. The short answer
- **All 25 admin-side epics are built and tested** (R14 to R68). What is open inside them are small items, not features you need to start using the console.
- **The thing missing for "deploy and use" was the deployment itself.** R69 adds it: the admin API and the console as container images, one compose file, a health route, a run guide and a smoke checklist. It was run end to end on this machine (build, start, migrations to 0031, first Super Administrator, console to API call).
- **Two things block real use that code cannot fix:** the mail settings (SMTP login refused with 535, Deepmindz IT) and the hosting decision (provider, region, HTTPS certificate). Until mail works only the first Super Administrator can sign in.
- **Priority 1** is what you need to test and use now. **Priority 2** is deferred; most of it either waits for ABC data (photos, models) or is a small refinement.

## 2. Priority 1 - test and use immediately
| # | Item | Why it is first | Release / sprint | Needs from you |
|---|---|---|---|---|
| 1 | Deployment of the admin application (images, compose, health route, run guide, smoke) | Nothing else can be used until it runs on a server | **R69 (S137, S138) - done** | Server, domain name, HTTPS certificate |
| 2 | Acceptance test of the built admin epics on the deployed address (RUN-LOCAL steps 1 to 35) | This is the use of all 25 admin epics: sign-in, tenants, sites, employees, keys, devices, limits, parameters with approval, audit | No code; a test round after R69 | Testers; list of defects goes to R70 |
| 3 | Mail settings | Invitations, password resets and recovery links are mailed; without mail nobody but the first Super Administrator can sign in | Configuration only (story LGN-01-012, already built) | Deepmindz IT: working SMTP login (535 today) |
| 4 | Fixes from the acceptance round | Real use always finds small defects | **R70 (S139, S140)**, sized by the findings (at most 20 tasks) | The defect list |
| 5 | Hardening before real customer data: TLS to PostgreSQL and Redis, `ENVIRONMENT=production` | The production check refuses to start until these are closed | Part of R70 (S140) | Hosting decision (API-08-007) |
| 6 | Removal of a tenant Administrator (PLT-04); the action-log screen already existed | A real operator must be able to take access away and see who did what | **R71 (S141, S142) - done** | Confirm the suggested rule |
| 7 | Keep date of 12 months for an offboarded tenant (PLT-01, TBD-PLT01-01) | A privacy promise to confirm before real data | R71 - **date written and shown; deletion waits for EPIC-API-07** | Confirm 12 months |
| 8 | Capture agent for the USB camera (API-10) | The only way to show a real camera in a demo while the models are stand-ins | **R72 (S143, S144) - done, a small Python program** | A gate PC to try it on |

## 3. Priority 2 - deferred (can wait without blocking use)
| Item | Epic | Why it can wait | Planned release |
|---|---|---|---|
| Panels spoofs by reason, busiest minute, server errors; integrator `/v1/telemetry` routes; hourly roll-up; auto-refresh | EPIC-TEN-01 | The dashboard already shows the main counts; the panels need device-API traffic to be meaningful | R73 |
| Evaluation command that writes an accuracy run; key-based routes | EPIC-TEN-10 | The page says "No evaluation run yet" until real photos and models exist | R73 (command), real run when ABC photos arrive |
| Recovery notice, whole-console pack, sign-in security pack | EPIC-LGN-01 | The notice needs mail; the packs are test bundles | Notice built in R74; packs R75 |
| Test packs for the action log and tenant users | EPIC-PLT-04, EPIC-TEN-09 | Test evidence, not a feature | R75 |
| Reset to default; value per group; policy-change section in the Audit Log Viewer; check pipeline reading saved values | EPIC-TEN-06 | Out of scope in the story, or waits for the device API | R75 |
| Backlog parameters that only the platform sets | EPIC-PLT-05 | Owner decisions open | R75 |
| Owner decisions TBD-PLT02-01, 03, 05, 06, 15 | EPIC-PLT-02 | Decisions, not code | when decided |
| Real enrolment, recognition, live-person check, presence gate | EPIC-API-01 to 04 | Need ABC photos and model files; stand-ins work today | R76 onward, after the models arrive |
| REST contract details, operations and reports, privacy (delete a person's face data), NFR runs | EPIC-API-05 to 07, 09 | Mostly depend on real models and measured data | R78 onward |
| Cloud service in India, scale-out, one-command on-premise package, load run | EPIC-API-08 | Needs the hosting decision; the single-server form exists from R69 | after the hosting decision |
| Client certificate and signed request for devices | EPIC-API-10 | Later credential kinds; the device key works today | R79 |

## 4. Sequence (releases and sprints)
| Release | Sprints | Theme | Priority | Status |
|---|---|---|---|---|
| R69 | S137, S138 | Deployment readiness of the admin application | 1 | **Done** |
| (test round) | none | Acceptance on the deployed address; mail settings arrive | 1 | Next, by you |
| R70 | S139, S140 | Production hardening (TLS applied, Redis shared, production overlay); no test round yet, so no tester fixes | 1 | **Done** |
| R71 | S141, S142 | Remove a tenant Administrator; 12-month keep date | 1 | **Done** |
| R72 | S143, S144 | Keep period per tenant; capture agent for the USB camera | 1 | **Done** |
| R73 | S145, S146 | Dashboard panels (TEN-01) and the evaluation command (TEN-10-006) | 2 | **Done** |
| R74 | S147, S148 | Recovery notice (built); the test packs move to R75 | 2 | **Done** |
| R75 | S149, S150 | Policy-change section and the test packs (policy refinements deferred; platform-only parameters wait for decisions) | 2 | **Done** |
| R76 | S151, S152 | Dashboard automatic refresh | 2 | **Done** |
| R77 | S153, S154 | Device API on the real database with stand-in parts, on PC and Railway | 2 | **Done** |
| R78 | S155, S156 | The real models in the device API (PC) | 2 | **Done** |
| R79 | S157, S158 | Invitation e-mail senders and the resend button on the tenant page | 2 | **Done** (mail from Railway waits for the Resend domain) |
| R80 | S159, S160 | One-time invitation link without e-mail | 2 | **Done** |
| R81 | S161, S162 | Real models on Railway; the customer testing pack | 2 | **Done** |
| R82 | S163, S164 | Models and Parameters page for the platform | 2 | **Done** |
| R83 | S165, S166 | The standalone live-person and frame-guidance routes | 2 | **Done** |
| R84 | S167, S168 | The saved policy reaches the checks | 2 | **Done** |
| R85 | S169, S170 | The integration pack for ABC's developers | 2 | **Done** |
| R86 | S171, S172 | Readiness and stage timings | 2 | **Done** |
| R87 | S173, S174 | Models loaded at start; integrator dashboard routes | 2 | **Done** |
| R88 | S175, S176 | Pass mark connected; erase a person's data | 2 | **Done** |
| R89 | S177, S178 | Console Delete button; face data erased at offboarding | 2 | **Done** |
| R90 | S179, S180 | Privacy proofs and the privacy proof pack | 2 | **Done** |
| R91 | S181, S182 | Erase scope; metrics route | 2 | **Done** |
| R92 | S183, S184 | Terminal result block; conformance pack | 2 | **Done** |
| R93 | S185, S186 | Reports (CSV) | 2 | **Done** |
| R94 | S187, S188 | Rate-limit headers on errors; mail log line | 2 | **Done** |
| R95 | S189, S190 | Reports page in the console | 2 | **Done** |
| R96 | S191, S192 | Purge of stale held photos | 2 | **Done** |
| R97 | S193, S194 | Dashboard speed measured | 2 | **Done** |
| R98 | S195, S196 | Gate choice on Reports; held photo days as a setting | 2 | **Done** |
| R99 | S197, S198 | Purge after the keep period | 2 | **Done** |
| R100 | S199, S200 | Tenant isolation proof on every table | 2 | **Done** |
| R101 | S201, S202 | Hosting evidence script | 2 | **Done** |
| R102 | S203, S204 | Stale Playwright tests repaired | 2 | **Done** |
| R103 | S205, S206 | 3D head pose (US-API04-008) | 2 | **Done** |
| R104 | S207, S208 | Low-light relief (US-API03-017) | 2 | **Done** |
| R105 | S209, S210 | Duplicate-face guard at enrolment (US-API01-016) | 2 | **Done** |
| R106 | S211, S212 | Head-turn challenge and completion route (US-API03-018) | 2 | **Done** |
| R107 | S213, S214 | Capture agent follows the head turn (US-API03-019) | 2 | **Done** |
| R108 | S215, S216 | Ambiguous-match flag on identify (US-API02-018) | 2 | **Done** |
| R109 | S217, S218 | Richer burst signals: border movement and screen pattern (US-API03-020) | 2 | **Done** |
| R110 | S219, S220 | Genuine and attack benchmark: the trial runner (US-TEN10-015) | 2 | **Done** |
| R111 | S221, S222 | Database backup and restore test (US-API08-016) | 2 | **Done** |
| R112 | S223, S224 | Identify every face of one photo (US-API02-019) | 2 | **Done** |
| R113 | S225, S226 | Extra metrics and the one-server setup script (US-API06-012, US-API08-017) | 2 | **Done** |
| R114 | S227, S228 | Nose parallax and a real flash-colour check (US-API03-021) | 2 | **Done** |
| R115 | S229, S230 | Setup script: Docker install, swap size and tunnel on request (US-API08-017) | 2 | **Done** |
| R117 | S231, S232 | Capture agent flash-colour step; flash id `fl-` (US-API03-022) | 2 | **Done** |
| R118 | S233, S234 | Key-based accuracy routes and the test pack (US-TEN10-005, 008) | 2 | **Done** |
| R119 | S235, S236 | Allowance counts the stand-alone live-person check; on by default (US-PLT02-006) | 2 | **Done** |
| R120 | S237, S238 | Report jobs, signed download links, schedules (US-API06-013) | 2 | **Done** (PostgreSQL run still to do) |
| R121 | S239, S240 | Signed requests for paired devices (EPIC-API-10) | 2 | **Done** (11 Dec 2026, local) |
| R122 | S241, S242 | Gate limits per group with a protected change (EPIC-API-04) | 2 | **Done** (11 Dec 2026, local; migration 0037) |
| R123 | S243, S244 | Load and spike run, route inventory, scale-out and acceptance runbooks (EPIC-API-09, API-08) | 2 | **Done** (11 Dec 2026, local) |
| R124 | S245, S246 | Photos per check as a setting (EPIC-API-02) | 2 | **Done** (11 Dec 2026, local) |
| R125 | S247, S248 | Group gate limits used by the live check; console section (EPIC-API-04) | 2 | **Done** (11 Dec 2026, pushed and deployed) |
| R126 | S249, S250 | Platform dashboard: platform-wide graphs on the Platform Overview page (EPIC-PLT-03) | 2 | **Done** (11 Dec 2026, local) |
| R127 | S251, S252 | Tenant dashboard: decision mix, recent checks with person and match %, registered directory (EPIC-TEN-01) | 2 | **Done** (11 Dec 2026, local) |
| R128 | S253 | inspect-frame uses the same gate and limits as the checks (EPIC-API-04); API columns in the customer testing | 1 | **Done** (16 Dec 2026, deployed) |
| R129 | S254 | Tenant state change: short code named, reason 10 to 500 characters with a counter (EPIC-PLT-01) | 1 | **Done** (17 Dec 2026, deployed) |
| R133 | S258, S259 | Customer testing feedback: five photo-quality limits per tenant (EPIC-TEN-06, EPIC-PLT-05, EPIC-API-04), live-person floor 0.45 as a platform setting (EPIC-API-03), phone preset, customer release note (EPIC-SEC-01); CR-FDAPI-0003 | 2 | **Built and tested on the branch** `release/R133-stored-photo-tuning`; merge after the owner's review; not deployed |
| R129 onward | S255 onward | Measurement on ABC photos; real models on a server | 2 | Needs ABC photos and your hosting choice |

The order inside Priority 1 is the order of the table. If the test round shows nothing serious, R70 shrinks and R71 starts earlier. Priority 2 may be reordered at any time; it blocks nothing.

## 5. What I recommend you do now
1. Pick a server and a domain name, and tell me the hosting provider if it is decided; follow `Docs/runbook/DEPLOY-ADMIN.md`.
2. Ask Deepmindz IT for a working SMTP login (the current one is refused with 535).
3. Run the acceptance round (`RUN-LOCAL.md` steps 1 to 35) with two or three testers and send me the findings; they become R70.
4. Answer the open owner decisions in `OPEN-DECISIONS-AND-RECOMMENDATIONS-v0.1.md` when you can (none blocks R70).
