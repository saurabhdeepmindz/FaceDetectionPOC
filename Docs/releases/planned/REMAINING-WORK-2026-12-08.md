# What is left: admin application and device API (SDK side) - 8 December 2026

Written after R44 closed. Version 0.1, for the owner's review. Status is read from the release notes R14 to R44 and from the story lists of the 25 epics (`Docs/modules/*/stories/*/stories.json`). It is by story, not by card, so it is a guide: a story marked "partly" has some of its cards built. The card-level plans (`ROADMAP-ADMIN-R28-onward.md`, `ROADMAP-API-R14-onward.md`) are older than the real order we followed and need a re-cut; this paper does not replace them.

Legend: **Built** = in a closed release, tested; **Partly** = some cards built; **Open** = nothing built.

## A. Admin application (the console)

### EPIC-LGN-01 Administrator sign-in and recovery (23 stories) - nearly done
| Status | Stories |
|---|---|
| Built | 001 password step, 002 code step, 003 lock and unlock (also from the user lists), 004 session refresh, idle end and sign-out, 006 events and alerts, 007 links, 008 set password, 009 register the app, 010 ask for a reset, 011 approve a reset, 013 every protected request refused without a session, 014 first Super Administrator by command, 015 to 016 sign-in and code pages, 018 to 021 set password, app set-up, forgot-password and Session ended pages |
| Partly | 012 invitation and reset mail: built, but nothing is sent until Deepmindz IT gives the mail settings |
| Open | 005 platform owner changes the lock limit and idle limit without a code change (today they are fixed defaults); 017 recovery notice naming who unlocks; 022 whole-console end-to-end pack; 023 sign-in security pack (some of its checks run already in the gates) |

### EPIC-PLT-01 Tenant onboarding and lifecycle (14 stories) - nearly done
| Status | Stories |
|---|---|
| Built | 001 and 007 tenant list with search and filter, 002 and 010 create a tenant, 003 and 011 first invitation and send again, 004 suspend and reactivate (with the tenant page), 005 offboard with the short code typed again, 006 allowed steps, recorded |
| Partly | 008 reason dialog (the buttons exist; the written reason is not asked yet), 012 a suspended tenant's device calls refused (the device gate does it; sign-in of its people is refused since R44), 013 suspended tenant's administrators read but do not change |
| Open | 009 (offboard dialog wording check), 014 tenant separation pack for a new tenant |

### EPIC-PLT-04 Platform administrators (16 stories) - started
Built through the user lists: list (001, 008), unlock (004, 011), and since R44 disable and enable. **Open: add a platform administrator with an invitation (002, 009, 003, 010), change role (005, 012), remove (006, 013), action log (007), support read-only view (014), end-to-end and test packs (015, 016).** R45 builds invite and change role.

### EPIC-TEN-09 Tenant users and roles (14 stories) - started
Built: the viewer list with Unlock, Disable, Enable (001, 010 in part). **Open: invite a colleague (002, 011), send again and cancel an invitation (003, 004, 012), approve a second-factor re-registration (005, 013), invitation use and e-mail (006, 007, 008), role table and notes (014), test pack (009).** R45 builds invite and the role change.

### Not started at all (nothing built)
| Epic | Stories | What it gives |
|---|---|---|
| EPIC-PLT-02 Tenant limits and features | 12 | Limits and capability switches read by the live limiter and counter, 80 % warning, the limits page. (The values are stored and editable on the tenant page since R42; nothing reads them yet.) |
| EPIC-PLT-03 Platform overview and usage | 14 | Counts per tenant, day and month; platform overview; usage report; CSV |
| EPIC-TEN-01 Tenant dashboard | 18 | Tiles, series, panels, CSV, allowance meter |
| EPIC-TEN-02 Employee list | 12 | List, search, edit, deactivate and reactivate, start face-data deletion |
| EPIC-TEN-03 Employee photo upload | 11 | One photo, replace, bulk upload and result report |
| EPIC-TEN-04 Sites and groups | 12 | Sites and groups, rename, deactivate; a check names an active group |
| EPIC-TEN-05 API keys | 14 | List, create (secret shown once), revoke. (The device side already checks keys; the console pages and routes are not built.) |
| EPIC-TEN-06 Match strictness and policy | 14 | The tenant's own thresholds with allowed ranges and audit |
| EPIC-TEN-07 Audit log | 15 | Read, filter, export the check log; retention |
| EPIC-TEN-08 Tenant usage | 8 | Usage page, meter, CSV |
| EPIC-TEN-10 Accuracy and speed dashboard | 14 | Parameter table, speed figures, evaluation curves |
| EPIC-PLT-05 Decision parameters as settings | not yet written | Move the confirmed decision values (CD-18, CD-19 and others) into settings with audit |

Admin stories not yet built: about 140 of 207 (counted by story). At the old plan's pace this is still a long road (see section D).

## B. Device API and SDK side

The device API epics were built first on stand-ins (R14 to R27, sprints S27 to S54): no real face model, no OpenCV measuring, no ABC photos. Status below is from the release notes; the exact story ticks need a re-count against the cards.

| Epic | Stories | Status | What is left |
|---|---|---|---|
| EPIC-API-01 Enrolment | 15 | Mostly built on stand-ins (enrol route, quality gate, replay, key and tenant checks, log) | Real photo measuring and models; test key sandbox end to end; ABC picture measurement (015) |
| EPIC-API-02 Recognition | 17 | Mostly built on stand-ins (verify, identify, search inside tenant and group, deactivated never recognised) | Real models; allowance and rate limit read from tenant limits; terminal result and ABC pictures (015, 017) |
| EPIC-API-03 Live-person check | 16 | Built on stand-ins (burst, single photo, challenge, fail closed) | Real MiniFASNet model, infrared option, spoof measurement on ABC pictures (015) |
| EPIC-API-04 Presence gate | 7 | Partly (gate rules, refusal reply, inspect-frame) | Gate limits per group and their protected change (003, 004), calibration on ABC pictures (007) |
| EPIC-API-05 REST contract and terminal link | 15 | Partly (envelope, key sign-in, idempotency) | Reason code list, gzip and header rules, versioned paths and OpenAPI from code, `/docs`, **integration guide for ABC's developers (011)**, terminal result block (012), **optional signed webhook (013, owner question Q-009)**, end-to-end terminal link (014), conformance pack (015) |
| EPIC-API-06 Operations and reports | 11 | Partly (liveness, metrics, request id) | Readiness that fails closed, stage timings, reports (request, job, download, schedule), monitoring hook-up |
| EPIC-API-07 Privacy and data protection | 13 | Partly (photos handled in memory, hashed keys, template only) | Delete an employee's face data from the device call and from the console, deletion record, encryption proof, privacy demonstration pack for ABC |
| EPIC-API-08 Deployment and tenancy | 15 | Partly (container, closed production profile, tenant separation, Redis cache adapter) | Cloud service in India, scale-out, one-command on-premise package and signed update bundle, reference server load run, settings for thresholds with audit (012, 014), hosting test pack |
| EPIC-API-09 NFR and acceptance | 19 | Partly (rate and size limits, gates) | Accuracy and spoof evaluation on ABC photos, load and spike runs, throughput on 8-core and T4 servers, security run and route inventory as acceptance, acceptance reports |

**The SDK itself.** There is no separate SDK epic; the "SDK side" is EPIC-API-05 (contract, OpenAPI, integration guide, terminal link, webhook). A client library or sample code for ABC's terminal is not in any epic yet; it needs a decision (see section E).

### Real-world blockers (not code)
Real ABC photos, the AuraFace and MiniFASNet model files, OpenCV measuring, ABC's terminal make and model (OI-002), webhook decision (Q-009), photos per check (Q-002, Q-008), gate fallback (Q-017), hosting provider and region (API-08-007), the mail provider settings from Deepmindz IT.

## C. Cross-cutting work still open
Mail provider settings (`SMTP_*`, `CONSOLE_BASE_URL`); limits read into the limiter and the counter (PLT-02); which calls count for the allowance is decided (CD-17) but not switched on; Redis cache store for the console; tenant state cached on each request if load needs it; clean-up of `PasswordService.request_reset` and the unused `SignInService`; the audit written after commit; the two error shapes; customer-facing front-end application (master to-do item 8, needs an intake with the owner); housekeeping in the master to-do (release pages R14 to R27, HLD v0.10, site publish script).

## D. Size, honestly
The old card plan counted 1313 admin cards and 674 API cards. About 160 admin cards were counted as built by the security epic, and releases R28 to R44 built the sign-in, recovery, tenant creation, tenant lifecycle and user-list work. At one card a task, a release holds 15 cards, and the two plans together were 124 releases. Our actual releases hold less than 15 cards because we cut by feature, so the old release numbers no longer match. The plan needs a re-cut from the real state; a rough view is **about 55 to 65 further releases for the admin epics and about 35 for the API epics** at the present pace. Bundling small cards into tasks (the owner declined it in CD-16) would cut this roughly by a third.

## E. Suggested next releases (order to confirm)
1. **R45 (now)**: invite an account and change a role on the user lists (PLT-04, TEN-09).
2. R46: send an invitation again and cancel one; the second-factor re-registration approval (TEN-09).
3. R47 to R49: API keys console (TEN-05), since integrators need keys before anything else.
4. R50 onward: sites and groups (TEN-04), employee list (TEN-02), photo upload (TEN-03): the first customer-visible flow.
5. Then limits and counters (PLT-02), tenant dashboard and usage (TEN-01, TEN-08, PLT-03), audit log (TEN-07), policy (TEN-06), accuracy dashboard (TEN-10).
6. Device API real parts in parallel as soon as ABC photos and model files arrive (API-01 to API-04), then API-05 to API-09.

Decisions needed from the owner: order of the above; whether a client library or sample code for ABC's terminal is wanted (not in any epic); the webhook (Q-009); the first scenario and cameras for the customer-facing application.
