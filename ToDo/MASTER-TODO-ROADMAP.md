# Master to-do list - what is left to deliver (7 December 2026)

Owner: Saurabh Verma. Written by Claude Code. Status marks: [ ] open, [~] in progress, [x] done, [?] needs the owner.
The earlier file `MASTER-TODO.md` is the workflow-coverage list (gaps found: 0) and stays as it is.

## Where we are
- Device API (EPIC-API-01 enrolment, EPIC-API-02 recognition): built on stand-ins, releases R22 to R26 closed, R27 built and open (see item 1).
- Admin API: only the base (headers, errors); no routes. Admin console (front end): components and tests exist, **no pages**.
- Not real yet: database wiring in `create_app`, OpenCV, the AuraFace and MiniFASNet models, ABC photos.
- A demo runs from `StartStopScript/` (real API on stand-ins, Swagger, admin designs). Site: https://fdapi-abc-sow.vercel.app (password gate).

## 1. Close R27 (device API: live-person back-ends, test pack)  [x] closed 7 Dec 2026, Go
- [x] Search query fixed (618 ms to 3.0 ms at 100,000 faces; recall 0.993). See `Docs/releases/R27/FINDING-search-time-100k.md`.
- [x] Closing regressions, release gate, HLD rows WV-48 to WV-50, change-list item 89, `docs_new` synced.
- [ ] Carried to item 4: re-measure recall and time on real ABC photos; run locust once installed; OpenCV and model-file tests.

## 2. Working admin application (biggest gap for the customer)  [planned 2026-12-07, R28 cut]
Correction: the epics, stories, LLDs, pseudo-code and test cases for LGN-01, PLT-01 to 04 and TEN-01 to 10 already exist (15 epics, 207 stories, 1313 cards, 96 already built by EPIC-SEC-01). What was missing was the plan and the build.
- [x] Roadmap `Docs/releases/planned/ROADMAP-ADMIN-R28-onward.md` (+ `ROADMAP-ADMIN-CARDS.csv`): 1217 cards, 163 sprints, 82 releases at one card a task. Flows: sign-in R32, create tenant R37, API keys R40, employees and photos R47. **Decision A1 (bundling) pending.**
- [x] R28 cut (S55, S56): LGN01-001 and LGN01-002 server cards; pseudo-code copied into `source-code`.
- [x] S55 built (2469 passed, 3 skipped for S58, gates pass).
- [ ] Build S56 (7 cards: LGN01-002 code step, session and MFA store pieces), release gate R28, then re-cut the following releases with `admin_cut.py` as each closes.
- [ ] Admin API routes (today the route files are empty skeletons), console pages from the approved high-fidelity designs (01 Login, 02 Platform Super Admin, 03 Tenant Admin) with Vitest and Playwright screenshots.
- [ ] Employee list screen (EPIC-TEN-02), monthly allowance and usage counting (needs decision B1).
- [ ] Client UAT on the demo before each release with a screen.

## 2a. Mail service for invitation links (US-LGN01-012)  [ ] to build in S120/S121 (R60/R61); owner accepted the stand-in on 7 Dec 2026
Today the first administrator's one-time link is handed to a sender function (the host console prints it). To build: `MailSenderPort`, `HostMailAdapter` (cloud e-mail, INT-04), `InvitationMailService` (address read from the account, never from a request), `MailHeaderUtil`, `MailSettings`, and the mail test pack. Until then no administrator can be invited by e-mail. If a customer demo needs invitations earlier, pull these cards forward (decide at that sprint's planning).

## 3. Wire the real parts into `create_app`  [in progress, first part done 2026-12-07]
Done (2422 tests green, gates pass):
- [x] `PIPELINE_STAND_INS` switch and start-up profile (`apps/recognition_api/runtime/runtime_profile.py`): production refuses stand-ins and a missing `DATABASE_URL` or `REDIS_URL`, listing every reason; tests for both.
- [x] Redis `CacheStorePort` adapter (`libs/cache/.../redis_cache_store_service.py`): rate limit, failed-key guard, challenges and key cache can now use Redis.
- [x] Database tenant status reader (`libs/tenants/repositories/tenant_status/database.py`) and migration `0013` (`tenants.sandbox`); session factory in `libs/database`.
- [x] `create_app` installs the Redis rate limiter and the database tenant gate from settings (`runtime/real_wiring.py`); parts without a real version are not installed, so their routes answer 503, and they are listed in `app.state.wiring_gaps`.
- [x] Key-check guards on the real parts (`runtime/real_guards.py`): key table lookup (`DatabaseKeyLookup`), key cache and failed-key counter in Redis, refusals audited through `SessionAuditWriter`. Needs `AUDIT_HMAC_KEY` (production refuses without it).
- [x] Check log: migration `0014_check_log.py` (with row-level security) and `CheckLogDatabaseRepository` (own transaction; installed as `app.state.check_log`).
Still open (each is a task to cut):
- [x] Usage counter (`libs/usage`, migration `0015_usage_monthly_and_grants.py`) and the unit of work joining log row and usage count in one transaction (`with_session`); proven on PostgreSQL: a failing count undoes the log row.
- [x] PG gate for migrations 0013 to 0015 (up/down/up) and `tests/postgres/test_request_path_on_postgres.py` (tenant reader, key lookup, audit writer, log, usage, RLS as the application role). It found that the application role had no INSERT right on `audit_log` and no SELECT on `tenants`/`api_keys`; fixed in 0015.
- [ ] **Owner decision:** the usage count is off for every call today (`CallRecordService` passes `count=False`, Q-014 unanswered). Say which calls are chargeable (verify, identify, both) so it can be switched on.
- [ ] Pipelines must be given `app.state.check_log` once the real pipelines exist.
- [ ] Policy reader on the database (`libs/policy`, `libs/usage` are empty).
- [ ] Real pipelines (needs item 4: OpenCV, AuraFace, MiniFASNet); move the demo's stand-in wiring from `tests/` into app code so the demo stops importing tests.
- [ ] Rate limit and key limits agreed with the owner: CD-06 (see item 7).
- [x] Docker image (multi-stage, locked install, non-root, health check) and compose (PostgreSQL, Redis, migrations, API); `StartStopScript` real-database mode (`start-real.bat`, `make-test-key.bat`, `stop-real.bat`). Tried end to end: wrong key 401 and audited, real key passes to body check. Compose has no admin console or worker yet (not built).

## 4. Real models and real photos  [ ]
- [ ] Install OpenCV; build the real image measuring (`ImageFiguresPort`): face count, size, position, head angles, blur, light.
- [ ] AuraFace and MiniFASNet model files: fetch, record checksums in the manifest, load on start (integrity check already built).
- [ ] [?] Real photos from ABC (open item): quality set, FAR/FRR, APCER/BPCER on real faces, replacing the stand-in curves.
- [ ] Timing on the reference server (3 photos, p95 under 250 ms), CPU and GPU; load run with locust at 15 to 25 checks a second; hand figures to EPIC-API-09.

## 5. Release roadmap R28 onward (`Docs/releases/planned/ROADMAP-API-R14-onward.md`)  [ ]
- [ ] R28 and R29: live-person check epic (API-03) completed; API-04 started.
- [ ] Then API-04, API-05 to API-09 (epics to write first): error and reply lists, terminal link and webhook decision (Q-009), acceptance of speed, accuracy and capacity (API-09).
- [ ] Every release: max 10 tasks a sprint, 2 sprints, baseline and closing regression, release gate with PostgreSQL run, HLD rows, change list, `docs_new` sync.

## 6. Housekeeping  [ ]
- [ ] Render the release pages R14 to R27 and HLD v0.10 (Word and HTML) and publish to the review site; the publish script for releases is missing and must be rebuilt.
- [ ] Update SKILL.md to v1.1 and the MASTER-INDEX; rebuild and deploy the releases site.
- [ ] Parameterisation of confirmed decisions (EPIC-PLT-05, backlog file `Docs/releases/planned/BACKLOG-EPIC-PLT-05-decision-parameters.md`): move the values into admin settings with audit.
- [ ] Known defects to turn into tasks: a blocked wrong-key source cannot use even a good key until the window ends; rate limit is on enrol, verify, identify but not yet on challenge, liveness and inspect-frame in every case; test-key creation belongs to TEN-05.
- [ ] Clean up: delete `D:\tmp_findings.txt` and the temp files at `D:\` (tmp-start.bat, tmp_*.png, tmp_rv.log) once you confirm.

## 7. Owner items  [?]  (full list with defaults: `ToDo/DECISIONS-PENDING.md`)
- [?] CD-06: enrol limits versus the standard gate limits.
- [?] `git init` for the project (no version control yet).
- [?] ABC open issues (list in the open-points papers); ABC terminal make and model (OI-002), photos per check (Q-002, Q-008), webhook (Q-009), gate fallback (Q-017).
- [?] ESLint versus the lint script; incident-plan walk-through; threat-note review (the 3 expected test failures); LLD v0.2 review.
- [?] Whether to bundle small cards into fewer tasks; 3 Playwright tests need a running console (arrive with item 2).

## 8. NEW WORK AREA - customer-facing front-end application (after items 2 and 3)  [ ]
Goal: a complete, resellable solution. The API and admin console are the back office; this is the application used at the site, built by the **same process** as the rest: FRD, workflows, epics, user stories, wireframes, high-fidelity designs, LLD, tests, releases.
Requirements stated by the owner:
- Responsive: works on mobile, tablet, laptop and desktop screens of many sizes.
- Integrates with an external camera (USB or network camera, and the device camera).
- Built so that "a complete solution" can be offered to any future customer (configurable, not tied to ABC).
Steps:
- [ ] Intake with the owner: who uses it (guard at the gate, employee self-service, HR, visitor desk?), which flows (attendance by face, enrolment desk, visitor check-in, kiosk mode), offline behaviour, languages, branding per customer.
- [ ] FRD with workflows and statecharts; information architecture; epics and stories with acceptance criteria and test cases.
- [ ] Wireframes and high-fidelity designs for four screen classes (phone, tablet, laptop, desktop) and kiosk mode; design system tokens reused from the console.
- [ ] Camera integration design: browser camera API (WebRTC), choice of camera, frame rate, burst of 3 photos, framing guide using the inspect-frame call, permission and error screens, network cameras (RTSP through a small bridge), tested on real cameras.
- [ ] HLD addition and LLD; accessibility and security review (camera permission, no photo kept in the browser, kiosk lock-down).
- [ ] Build in releases; responsive tests (Playwright on several screen sizes), device lab check, load and latency at the gate.
- [ ] Estimate (Deepmindz estimation toolkit) and a budgetary note once the FRD is agreed.
Decision needed from the owner before the FRD starts: the first customer scenario to design for, and the list of cameras to support.

## Order proposed
1 (close R27) -> 3 (real wiring) -> 2 (admin application, with its epics) -> 4 (real models and ABC photos, as soon as photos arrive) -> 5 (roadmap releases, interleaved) -> 8 (front end) ; 6 and 7 run alongside.
