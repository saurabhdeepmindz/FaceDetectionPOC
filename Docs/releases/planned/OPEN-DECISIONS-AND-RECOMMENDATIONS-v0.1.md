# Decisions taken and recommendations for every open epic

Version 0.1 - written 8 December 2026, before R61 is closed, for the owner's review. Please mark each recommendation **Agree**, **Change to ...** or **Discuss**; I will then update the epics, the code and the release notes.
"Taken" means built as a suggested default and tested; it is still the owner's to confirm. Wording marked *[S]* goes to ABC for confirmation.
Related notes: `Docs/modules/PLT/stories/EPIC-PLT-05-tenant-parameters-with-approval/STORIES-PLT-05-v0.1.md` (new stories) and `Docs/modules/API/DEVICE-ACCESS-DESIGN-v0.1.md` (device sign-in design).

## A. Answers already given by the owner (7 Dec review)
| Topic | Decision | Effect |
|---|---|---|
| Decision parameters (EPIC-PLT-05) | The Tenant Administrator edits; the Platform administrator approves; changes, who changed (id) and timestamp are audited | Stories written (15). Open points inside the stories file. |
| Device API | First device is a USB camera; other device APIs will follow | Device access design written; new epic EPIC-API-10 recommended. |

## B. Console epics

### EPIC-TEN-10 Accuracy and speed dashboard (built in R60)
| # | Decision taken | Recommendation |
|---|---|---|
| 1 | Targets: FAR below 0.1%, FRR below 3%, APCER below 1%, BPCER below 3%, average and p95 below 250 ms, throughput 15 to 25 checks/s, server errors below 0.1% | Keep, and send to ABC as the proposed acceptance targets (FR-043). |
| 2 | Status: "Close to the limit" from 80% of the limit. The mock-up shows p95 212 ms as Met, but the rule says Close | **Change the rule, not the mock-up**: "Close to the limit" only from **90%** of the limit (so 212 ms of 250 is Met, 230 ms is Close). Two lines to change. |
| 3 | Throughput is a range; outside it is "Not met" | Keep; a value **above** 25 should read "Met (above range)" - more is not a failure. |
| 4 | Live figures for the last 7 days, no filter | Keep for now; add the period and gate filter when the real traffic exists. |
| 5 | Steps panel shows only recorded stages (capture, total) | Record all seven stage times when the pipeline is wired (EPIC-API-06); no console change needed. |
| 6 | Accuracy comes only from stored evaluation runs; no command yet | Build the **evaluation command** (US-TEN10-006) as the first step when ABC photos arrive; until then show "No evaluation run yet". |
| 7 | A run before a model change is not marked | Mark it: store the model version on each run (already stored) and show "Run on an earlier model" when the live model differs. Small. |

### EPIC-PLT-05 Tenant parameters with approval (stories written, not built)
Open points are in section 5 of the stories file. Recommendations: (1) the catalogue of 9 parameters as listed; (2) Super Administrator approves, Support reads; (3) **strictness, face size, head angle and pass mark go through approval** (they change who is let in), which changes the built Match Strictness page from "Save" to "Request a change"; (4) waiting requests expire after 14 days; (5) allow a **direct platform change with a reason** (audited as "set by platform") for emergencies; (6) console notice now, e-mail later. **Build order: R62 backend (001 to 010), R63 frontend (011 to 015).**

### EPIC-TEN-01 Tenant dashboard (built in R58)
| # | Decision taken | Recommendation |
|---|---|---|
| 1 | Reads the check log directly; no hourly roll-up, no latency histogram; p95 exact | Keep until a tenant has about 5 million checks a month; then add the roll-up job. |
| 2 | Only verify and identify, matched or not matched, are counted | Keep (consistent with CD-17). |
| 3 | Three panels left out: spoofs by reason, busiest minute, server errors | Build "spoofs by reason" first (needs the real liveness reason codes); drop "busiest minute" (low value); fold "server errors" into the Accuracy page, where it already is. |
| 4 | A gate is a site or group | Keep. |
| 5 | Default window 7 days, at most 92; no auto-refresh | Keep; add a "Refresh" only (exists). Auto-refresh adds load for no gain. |
| 6 | 20 exports a minute per person, counted in one process's memory | Move the counter to Redis when more than one console instance runs (EPIC-API-08). |

### EPIC-PLT-04 Platform administrators (built in R59)
| # | Decision taken | Recommendation |
|---|---|---|
| 1 | Removal keeps the account (status `removed`); the e-mail stays taken | Keep; it protects the audit trail. Add "reuse of an address" only if ABC asks. |
| 2 | Only platform accounts can be removed, by a Super Administrator, never oneself | Keep. Removing a tenant Administrator is a **disable** today; keep that. |
| 3 | The last active Super Administrator cannot be removed | Keep. |
| 4 | Action log has a route for the Super Administrator only and **no screen** (TBD-PLT04-01) | **Build the screen in R64:** Super Administrator only, Support may read (read-only matches its role). The log has no personal data beyond shortened names. |
| 5 | View-only Support reaches the list by address; the menu item stays Super Administrator only | Show the menu item to Support too (read-only page already exists). One small change, and it removes a hidden page. |

### EPIC-TEN-09 Tenant users and roles
| # | Decision taken | Recommendation |
|---|---|---|
| 1 | Roles are Administrator and Viewer only; a Viewer reads Dashboard, Usage, Audit log, Accuracy and speed | Keep. |
| 2 | Roles note shown on the tenant Users page (built in R61) | Agree. |
| 3 | Second-factor reset by the named approver (rule L-D3); sessions end; link mailed; mail failure undoes it | Keep. |
| 4 | Test pack not written | Write it with the other test packs (see section D). |

### EPIC-PLT-01 Tenant onboarding and lifecycle
| # | Decision taken | Recommendation |
|---|---|---|
| 1 | Suspend, reactivate and offboard now need a **written reason** (3 to 300 characters) kept in the audit entry (built in R61) | Agree. |
| 2 | Offboard is final; the dialog says what is deleted and what is kept | Confirm the **12-month** keep period for the usage record (decision P-D5, Q-016, TBD-PLT01-01): suggested 12 months, then deletion. |
| 3 | Short code is 2 to 8 letters or digits (CD-14) | Keep. |
| 4 | Separation test pack for a new tenant not written | Write with section D. |

### EPIC-LGN-01 Sign-in and recovery
| # | Decision taken | Recommendation |
|---|---|---|
| 1 | Alert at more than 10 failed sign-ins in 5 minutes (CD-10) | Keep. |
| 2 | Invitation links are mailed through a sender port; SMTP login to Office 365 is refused (535) | **Needs Deepmindz IT** (a mailbox with SMTP AUTH enabled, or an app password). Until then links are printed on the host console (CD-12). |
| 3 | Lock threshold and idle limit are fixed in code | Make them **platform settings** read through the same parameter reader as EPIC-PLT-05, but **platform-only** (not editable by tenants): suggested lock after 5 wrong passwords for 15 minutes; idle sign-out after 30 minutes; absolute session 12 hours. |
| 4 | Recovery notice (017) not built | Build it: a plain notice after a successful reset ("your sessions on other devices were ended"). Small. |

### EPIC-PLT-02 Tenant limits and features
| # | Open point | Recommendation |
|---|---|---|
| TBD-PLT02-01 | Reply code of the request limit: `RATE_LIMIT_EXCEEDED` (FRD) or `RATE_LIMITED` (Annex D.5) | Keep `RATE_LIMITED` (the contract that integrators will read) and correct the FRD wording. |
| TBD-PLT02-03 | Stop or only warn at 100% of the allowance | **Warn at 80%, stop at 100%** for the cloud service; for an on-premise tenant, warn only. The switch exists (`ENFORCE_MONTHLY_ALLOWANCE`, off by default); under PLT-05 it stays platform-only. |
| TBD-PLT02-05 | How the Tenant Administrator is warned | Console flag now; e-mail when mail works. |
| TBD-PLT02-06 | Optional capabilities and defaults | Keep two: `standalone_liveness` and `infrared`, both **off** by default ("a tenant gets only what it bought"). |
| TBD-PLT02-15 | Time limit of "applied at once" | Keep: read on every request, so it applies from the next request; counters restart at the next minute. Add a 5 second cache only if the database read becomes a cost. |

### EPIC-TEN-06 Match strictness and policy
| # | Decision taken | Recommendation |
|---|---|---|
| 1 | Ranges: strictness 0.30 to 0.60 (page design); face size 40 to 300 px; head angle 5 to 45 degrees; pass mark 0.50 to 0.95 (suggestions) | Keep as the catalogue ranges of PLT-05; ask ABC to confirm after the first evaluation run. |
| 2 | Pixels and one angle instead of the HLD's ratio and three angles; pass mark 0.85 against 0.58 in the HLD | Keep pixels and one angle (simpler for an administrator); **make the HLD match**. For the pass mark use 0.85 until the evaluation says otherwise. |
| 3 | A Viewer sees nothing here | Give the Viewer a read-only view (the page design offers it). Small. |
| 4 | Saved at once by the Tenant Administrator | Move to request and approve under PLT-05 (see above). |
| 5 | Reset to default, per-group value, policy-change section of the Audit Log Viewer | Reset to default: yes (cheap). Per-group value: **defer** until a tenant asks. The audit section is covered by the PLT-05 history page. |
| 6 | The check pipeline reads the saved values | Done when the device API is wired; use the `ParameterReader` port. |

### Smaller console epics (TEN-02 Employee list, TEN-03 Photo upload, TEN-04 Sites and groups, TEN-05 API keys, TEN-07 Audit log, TEN-08 Usage, PLT-03 Platform overview)
| Decision taken | Recommendation |
|---|---|
| Check log kept **92 days** (the screen allows 93) | Keep 92 and fix the screen to 92. |
| CSV: at most 31 days and 100,000 rows | Keep; becomes a PLT-05 parameter (`export_row_limit`). |
| Busiest list of 3 or 5 (usage) | **5**. |
| Usage report by **whole months** (24-month source is the monthly counter) | Keep whole months; say so on the page. |
| Employee photo upload limits and bulk upload as built | Keep; revisit when real photos arrive (size and format checks). |

### EPIC-SEC-01 Platform security
Decision: built as a platform with a clean-up list (`PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`). Recommendation: **remove the three unused pieces in R62**, after the owner confirms they are not planned. Two owner actions remain: hold the incident-plan walkthrough and the threat-note review (the two expected-failure tests).

## C. Device API and SDK epics (stand-ins until models and photos exist)
| Epic | Open point | Recommendation |
|---|---|---|
| All API epics | The device API is not wired to the check log; no real models | Wire the pipeline to the log and the parameter reader **before** the models arrive, so the Dashboard and Accuracy pages fill with real checks. |
| New **EPIC-API-10 Device registry and access** | Many device kinds, USB camera first | Build as in the device access design: authenticator chain, paired device key, Devices page, agent. |
| API-01, 02, 03 (enrol, recognise, live-person) | Real models; ABC pictures; photos per check (Q-002, Q-008) | Ask ABC for about 200 labelled pictures and the terminal make now; they unblock three epics and the first evaluation run. |
| API-04 Presence gate | Gate limits per group; fallback when down (Q-017) | Fallback: **deny with a clear message** (fail closed); the terminal may show "use the card". Confirm with ABC. |
| API-05 REST contract | Webhook (Q-009) | **Do not build the webhook** in Phase 1; the terminal passes the result on. Revisit if ABC's attendance system cannot. |
| API-06 Operations | Readiness that fails closed; stage timings | Build stage timings together with the wiring (feeds the Accuracy page). |
| API-07 Privacy | Delete a person's face data; deletion record | Build the delete-a-person route first (needed for offboarding proof); the record keeps ids, not faces. |
| API-08 Deployment | Hosting provider and region (API-08-007, Q-011) | AWS Mumbai as Option A, on-premise as Option B (as in the HLD); ask ABC for the data-location rule. |
| API-09 NFR and acceptance | Evaluation on ABC photos; load runs on 8-core and T4 servers | Plan the evaluation and the load run as one "acceptance week"; the evaluation command (TEN-10-006) is built first. |

## D. Test packs that are still written as stories only
EPIC-PLT-04 (015, 016), EPIC-TEN-09, EPIC-PLT-01 (014), EPIC-LGN-01 (022, 023), EPIC-SEC-01 clean-up. Recommendation: **one release of test packs (R64)** after PLT-05, so each pack runs against finished features.

## E. Recommended order after R61
| Release | Content | Why |
|---|---|---|
| R61 (this one) | Written reason for suspend, reactivate, offboard; roles note on Tenant Users | Small, no open point |
| R62 | PLT-05 backend (catalogue, requests, approval, audit, reader) + SEC clean-up | The reader is needed by everything that follows |
| R63 | PLT-05 frontend (Parameters, Approvals, History); Match Strictness through approval | Needs the owner's answer on open point 3 |
| R64 | Action log screen; Support menu; test packs of PLT-04, TEN-09, PLT-01 | Closes the console |
| R65 to R67 | EPIC-API-10 device registry, authenticator chain, Devices page | Needs the answer on the device questions |
| After | Wire the device API to the log; ABC photos; evaluation command; real models | Needs ABC inputs |

## F. Questions I need answered (short list)
1. PLT-05: agree with the catalogue and the six recommendations?
2. Accuracy page: change "Close to the limit" to start at 90%?
3. Action log: Support may read it; Support sees its menu item?
4. Device access: agree with API key plus paired device key first, and the Devices page? Is a browser capture page acceptable for the pilot?
5. LGN-01: lock after 5 wrong passwords for 15 minutes; idle 30 minutes; session 12 hours?
6. PLT-01: usage record kept 12 months after offboarding?
7. Allowance: warn at 80%, stop at 100% for cloud tenants?
8. Mail: can Deepmindz IT enable SMTP AUTH or give an app password?
9. ABC: please ask for the terminal make and the 200 labelled pictures.

## Answered by the owner on 11 December 2026
- Terminal (OI-002): a normal PC with a built-in webcam, so the capture agent is the terminal software.
- Webhook (Q-009): not built; the terminal passes the result on.
- Photos per check (Q-002, Q-008): one; kept as a setting (R124).
- Gate fallback (Q-017): deny with a clear message.
- Hosting: local and Railway for now; AWS maybe later.
