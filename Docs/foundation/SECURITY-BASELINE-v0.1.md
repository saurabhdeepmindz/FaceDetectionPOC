# Secure coding baseline · FaceDetectAPI (FDAPI) (v0.2)

Version 0.2 · 11 Dec 2026 (section 7a added for R103 to R120; first version 05 Dec 2026) · built with the skill `create-secure-coding-baseline`. Plain words, short sentences, tables. Blue text is "Suggested - to confirm".

[TOC]

## 1. Purpose and status

This document fixes the secure coding baseline of FaceDetectAPI (FDAPI) for ABC: which of the 59 catalogue controls apply, what builds each one, how it is proved and what tool runs it. Status: **Draft for review.** Nothing in it is confirmed by the owner yet; every position marked Suggested is for the owner to confirm. Contract list used: OWASP Top 10 **2021** (A01 to A10), with the 2025 crosswalk in the catalogue. What this document decides, who confirmed it and when. (The baseline is the set of security controls built into the application during development. It is **not** an OWASP compliance claim, a certification or a penetration test.)

## 2. Scope decision

State, in one table, what the contract says about security work and what the team has decided. Name the document and clause for each line (contract, HLD, estimate, addendum). The same position must be written in the HLD, the estimate and every customer document.

| Item | Contract position | Decision for this project | Decided by and date |
|---|---|---|---|
| Role-based access testing | Proposal §6 item 1 lists tenant cross-access denial and key checks as automated tests; FRD FR-045.2 asks for "a security test" in acceptance | Included: access tests per role and tenant (SC-A01-01 to 05, SC-A04-05) | Suggested - to confirm: project owner, 5 Dec 2026 |
| Building the controls below | Proposal §2.2C lists OWASP API Top 10 mitigations as part of the design; estimate v1 prices OWASP implementation and hardening (06 Table 2, line 6.8) and security testing (line 7.4) | Included: every applicable control is built in Phase 1, inside the estimate. See gap G-1 on effort | Suggested - to confirm: project owner, 5 Dec 2026 |
| Independent verification, OWASP testing, penetration testing, certification | Proposal §6 item 4 names a "penetration test of API-key and tenant boundaries"; HLD v0.8 section 11 says a penetration test is not part of the build price; estimate v1 prices Deepmindz OWASP-based testing only | **Not included.** Deepmindz runs its own OWASP-based tests (SC controls above). An independent penetration test and any certification are not built or claimed; ABC is asked in Q-018 and a test would be priced separately. The Proposal wording is to be corrected (gap G-2) | Owner: project owner chose option 2 and Q-018 on 5 Dec 2026 |

## 3. Facts the applicability depends on

| Fact | Answer |
|---|---|
| Stack (front end, back end, data store) | Next.js admin console; Python 3.12 with FastAPI; PostgreSQL 16 with pgvector; Redis; Alembic migrations (HLD section 9) |
| Sign-in (single sign-on, local, both) | Local accounts with username, password and a second factor (authenticator app). Single sign-on is optional and not in Phase 1 (Q-IAM-01 open). Terminals use API keys |
| Roles and data scope | Platform Super Admin (all tenants), Platform View-only Support, Tenant Administrator and Tenant Viewer (one tenant), terminal or integrator API key (one tenant, one scope). The tenant comes from the credential, never from the request body |
| Sensitive data classes | Face templates (biometric, high); API keys, passwords and second-factor secrets (high); check logs and audit logs (medium, ids and scores, no images). Images are processed in memory and not stored (FR-028) |
| File upload or download | Upload of employee photos (JPEG or PNG, up to 500 in one bulk upload, T-D3); CSV export of usage and logs (P-D9); no stored files |
| Calls to or from other systems | Inbound from ABC's biometric terminal over the REST contract; outbound e-mail relay, key service; optional infrared camera hook. No callbacks and no webhooks |
| Document signing | None |
| Hosting and environments | Option A AWS (India, Mumbai); Option B on-premise bundle; local, staging, production |
| Non-functional numbers (users, load, thresholds) | Planning volume 300,000 checks a month (Q-001 open); 15 to 25 checks a second per 8-core server; p95 under 250 ms; availability 99.5 percent (Q-017 open) |

## 4. Baseline controls (control table)

One row per catalogue control. Decide **Applies**: `Yes`, or `N/A - <reason>`. For `Yes` name the project component (class, library or setting), the criterion `AC-SEC-PLT-nn` of the Security Baseline epic, the test kind, the evidence or tool, and the scope (`In scope`, `CR-baseline` for work built ahead of a change request, or `Out`).

| Control | Code | Applies | Behaviour to prove | Project component | Criterion | Test | Evidence or tool | Scope |
|---|---|---|---|---|---|---|---|---|
| SC-A01-01 | A01 | Yes | Given a caller without the permission, when they call any protected route, then the server refuses with the standard error and writes a security-log entry. No route is open unless it is on the written public list. | `libs/access` guards on every router in `apps/recognition_api` and `apps/admin_api`; written public list in section 7 | AC-SEC-PLT-01 | API | Route inventory test: every route has a guard or is on the public list | In scope |
| SC-A01-02 | A01 | Yes | Given a signed-in user, when they change an ID in the request to another user's or another unit's record, then the record is not returned or changed. | `libs/access` tenant filter in every repository; PostgreSQL row-level security | AC-SEC-PLT-02 | API | Negative API tests per resource; repository filters reviewed | In scope |
| SC-A01-03 | A01 | Yes | Given a button hidden for a role, when the same action is called directly on the API as that role, then it is refused. | `libs/access` role check on the route itself; console hides buttons only as a convenience | AC-SEC-PLT-03 | API | One direct-call test per restricted action | In scope |
| SC-A01-04 | A01 | N/A - no item in FDAPI waits for a named holder; an invitation is held by its one-time link (see SC-A07-02) | Given an item that waits for a named holder, when someone else tries to act on it, then it is refused and logged. |  |  | API | Workflow tests for wrong actor and wrong status |  |
| SC-A01-05 | A01 | Yes | Given a role or permission change, when the user makes their next request, then the new rights apply, and the change is in the audit log with who, what and when. | `libs/accounts` role change applies on the next request; `libs/audit` writes the change | AC-SEC-PLT-04 | API | Test plus audit-log check | In scope |
| SC-A02-01 | A02 | Yes | Given any request over plain HTTP, when it reaches the entry point, then it is redirected or refused; secure transport settings are on for the database, cache and outside calls. | Edge TLS 1.2 or higher (ACM, load balancer); TLS settings for PostgreSQL, Redis and outside calls in `config/` | AC-SEC-PLT-05 | Config | Environment inspection; scan of the entry point | In scope |
| SC-A02-02 | A02 | Yes | Given stored business data, files and backups, when the storage settings are read, then encryption at rest is on and keys are held in a key service. | KMS-encrypted database and backups (Option A); disk encryption (Option B); `config/` and Terraform settings | AC-SEC-PLT-06 | Config | Infrastructure configuration evidence | In scope |
| SC-A02-03 | A02 | Yes | Given the database after a password or token is saved, when the stored value is read, then it is a salted hash, never the original. | `libs/accounts` Argon2id password hash; `libs/api_keys` SHA-256 hash of the full key | AC-SEC-PLT-07 | API | Data-store inspection test | In scope |
| SC-A02-04 | A02 | Yes | Given the repository, the build images, the test fixtures and the logs, when they are scanned, then no secret, key, token or password is found. | Pipeline secrets scan; `.env.example` holds names only; `.gitignore` and `.dockerignore` | AC-SEC-PLT-08 | Static | Secrets scan in the pipeline | In scope |
| SC-A02-05 | A02 | Yes | Given a response or a log line that carries a sensitive field, when it is produced, then the field is masked or left out. | `libs/observability` log filter; presenters in `apps/*/presenters` leave out secrets and templates | AC-SEC-PLT-09 | API | Response and log tests for each sensitive field | In scope |
| SC-A02-06 | A02 | Yes | Given a response that carries sensitive data (sign-in, personal data, documents, tokens), when it is returned, then it tells browsers and proxies not to store it. | Middleware in `apps/admin_api` sets no-store on sign-in, key and export responses | AC-SEC-PLT-10 | API | Header test on the sensitive routes | In scope |
| SC-A02-07 | A02 | Yes | Given a token, session value, reset link or one-time value, when it is created, then it comes from the platform's cryptographically secure random source and is long enough to be guessed only by chance; a non-secure random call in security code is refused by the static rule. | One helper in `libs/common` over `secrets`; static rule refuses `random` in security code | AC-SEC-PLT-11 | Static | Static rule against non-secure random calls; unit test of token length | In scope |
| SC-A03-01 | A03 | Yes | Given a request with a wrong type, length, format or range in any field, when it is sent, then the server refuses it with the standard error naming the field and nothing is saved. | Pydantic schemas in `apps/*/schemas` for every request; standard error body | AC-SEC-PLT-12 | API | One negative test per contract and field rule | In scope |
| SC-A03-02 | A03 | Yes | Given hostile strings (quote, comment, statement separator) in any field or search, when they are sent, then they are treated as plain text and no query is altered. | SQLAlchemy parameterised queries in repositories only; static rule against string-built SQL | AC-SEC-PLT-13 | API | Injection-string dataset; static rule against built queries | In scope |
| SC-A03-03 | A03 | Yes | Given text that contains markup or script, when it is shown on any screen, then it is shown as text and does not run. | Next.js console escapes output; no raw HTML rendering; content security policy header | AC-SEC-PLT-14 | Browser | Browser test with a script-string dataset | In scope |
| SC-A03-04 | A03 | Yes | Given a file with a wrong type (by content, not name), too large, an unsafe name or damaged, when it is uploaded, then it is refused; accepted files are stored outside the web path and served only after a permission check. | `libs/ml_runtime` image check by content, size and gzip caps at the edge and in `recognition_api`; images are processed in memory and not stored (FR-028) | AC-SEC-PLT-15 | API | Upload test set; storage configuration | In scope |
| SC-A03-05 | A03 | Yes | Given a sort or filter name that is not on the list, when it is sent, then it is refused. | List contracts in `admin_api` with an allowed list of sort and filter names (audit log, employee list) | AC-SEC-PLT-16 | API | Negative tests per list contract | In scope |
| SC-A03-06 | A03 | Yes | Given a value with line-break characters in any field that is written to a response header, a log line or an e-mail header, when it is used, then the line breaks are removed or encoded and no extra header, log entry or e-mail recipient appears. | `libs/observability` and the e-mail sender strip line breaks from values placed in headers, logs and e-mail | AC-SEC-PLT-17 | API | Injection-string dataset with line breaks; log and mail trap check | In scope |
| SC-A03-07 | A03 | Yes | Given the code, when it is scanned, then no operating-system command is started from input and no shell is used; where a command is unavoidable, the arguments are fixed or whitelisted. | Static rule in the pipeline: no shell and no command from input; fixed arguments for the model fetch script | AC-SEC-PLT-18 | Static | Static rule in the pipeline | In scope |
| SC-A04-01 | A04 | Yes | Given an item in any status, when a change that is not an allowed transition is requested, then it is refused and the status is unchanged. | Status tables in `libs/tenants` (active, suspended, offboarded) and `libs/api_keys` (active, revoked); transition check in the service | AC-SEC-PLT-19 | API | Transition table test (every pair) | In scope |
| SC-A04-02 | A04 | Yes | Given an action sent twice (double click, retry, replay), when the second arrives, then it has no second effect. | Idempotency key on enrol, create tenant, create key and bulk upload in the services | AC-SEC-PLT-20 | API | Idempotency tests for money, status, approval and creation actions | In scope |
| SC-A04-03 | A04 | Yes | Given a request beyond the stated size, page size or rate, when it is sent, then it is refused or limited with the standard error. | Size caps, per-key requests per minute and monthly allowance in `libs/cache` and `libs/policy`; edge firewall | AC-SEC-PLT-21 | API | Limit tests from the NFR section | In scope |
| SC-A04-04 | A04 | Yes | Given sign-in, signing, money, reassignment and similar flows, when the design is reviewed, then a short threat note exists with the abuse cases and the controls that answer them. | Threat notes: sign-in, API key, tenant switch, deletion, terminal link; kept with the LLD; Annex G threats T1 to T12 are the start | AC-SEC-PLT-22 | Process | Threat note per sensitive flow, kept with the LLD | In scope |
| SC-A04-05 | A04 | Yes | Given an error inside a security check (permission lookup, token check, outside identity service), when the request is handled, then it is refused with the standard error, never allowed. | `libs/access` returns refuse on any error in permission, key or token checks; no allow-by-default | AC-SEC-PLT-23 | API | Tests that make each check fail on purpose and expect a refusal | In scope |
| SC-A04-06 | A04 | Yes | Given an action with several writes (import, approval, role change), when a step fails, then every earlier write of that action is undone and the caller gets the standard error. | Unit of work in the services for offboarding, bulk enrolment and deletion; rollback on failure | AC-SEC-PLT-24 | API | Forced-failure test per multi-step action; transaction review | In scope |
| SC-A05-01 | A05 | Yes | Given any response, when its headers are read, then the project's header set is present (content policy, no content-type guessing, frame protection, referrer policy, transport policy). | Header middleware in `apps/admin_api`; console headers in the Next.js config | AC-SEC-PLT-25 | API | Header test on a sample of routes; scan | In scope |
| SC-A05-02 | A05 | Yes | Given a request from an origin that is not on the allow-list, when it is made, then it is refused. | CORS allow-list from `config/` (no wildcard) | AC-SEC-PLT-26 | API | Cross-origin test | In scope |
| SC-A05-03 | A05 | Yes | Given the production configuration, when it is inspected, then there are no default credentials and no debug or documentation endpoints. | `config/` production profile: no default keys outside the sandbox tenant, documentation endpoints off | AC-SEC-PLT-27 | Config | Configuration check per environment | In scope |
| SC-A05-04 | A05 | Yes | Given any failure, when the server answers, then the body is the standard failure body without stack, query, path or library names. | One exception handler in each app returns the standard failure body | AC-SEC-PLT-28 | API | Forced-error tests | In scope |
| SC-A05-05 | A05 | Yes | Given the repository, when it is searched, then no production value is stored; each environment reads its own settings. | Settings only from `config/` and the environment; secrets scan | AC-SEC-PLT-29 | Static | Configuration review; secrets scan | In scope |
| SC-A05-06 | A05 | Yes | Given a running service or container, when its settings are read, then it does not run as the administrator user and holds only the cloud permissions it needs (no wildcard permissions). | Dockerfile runs as a non-root user (`python:3.12-slim`); least-privilege roles in Terraform | AC-SEC-PLT-30 | Config | Image user setting; permission-policy review per service | In scope |
| SC-A06-01 | A06 | Yes | Given a build, when the dependency audit runs, then known critical and high findings that have a fix stop the build; findings without a fix are logged with a reason. | pip-audit and npm audit in the pipeline; critical and high with a fix stop the build | AC-SEC-PLT-31 | Static | Audit report per build | In scope |
| SC-A06-02 | A06 | Yes | Given the dependency files, when they are read, then versions are locked and updates are done on a schedule. | `uv.lock` and the front-end lock file; scheduled update job | AC-SEC-PLT-32 | Static | Lock files; update schedule | In scope |
| SC-A06-03 | A06 | Yes | Given a release, when asked, then the list of all components, direct and indirect, with versions is available for that exact release. | Software bill of materials generated per release in the pipeline | AC-SEC-PLT-33 | Static | Inventory file generated per release by the pipeline | In scope |
| SC-A06-04 | A06 | Yes | Given a build, when dependencies are installed, then they come only from the approved registry, are installed from the lock file, and a package whose hash or signature does not match stops the build. | Install from lock files with hashes from the approved registry; model files checked by hash after fetch | AC-SEC-PLT-34 | Static | Lock file with integrity hashes; install step in the pipeline | In scope |
| SC-A06-05 | A06 | Yes | Given the pipeline, when its settings are read, then the main line is protected, the person who writes a change is not the only one who can release it, build runners are isolated, and pipeline secrets are held in the secret service. | Branch protection and runner settings (Jenkins); pipeline secrets in the secret service | AC-SEC-PLT-35 | Config | Branch rules; pipeline and runner settings; access list | In scope |
| SC-A07-01 | A07 | Yes | Given the stated number of failed sign-ins, when another is tried, then the account is locked for the stated time and there is a way to unlock it. | `libs/accounts` lockout: 5 wrong attempts, until an administrator unlocks (T-D2) | AC-SEC-PLT-36 | API | Lock-out tests with the project's numbers | In scope |
| SC-A07-02 | A07 | Yes | Given a new password that breaks the policy or repeats a recent one, when it is set, then it is refused; a reset link works once and expires. | `libs/accounts` password policy (12 characters, no reuse of last 5); single-use invitation and reset links (7 days, T-D8) | AC-SEC-PLT-37 | API | Policy and reset tests | In scope |
| SC-A07-03 | A07 | Yes | Given an idle or old session, when a request arrives after the limit, then it is refused; sign-out ends the session on the server; refresh values are rotated. | `libs/accounts` sessions: 15-minute access token, rotating 8-hour refresh, 15 minutes idle end (T-D2); server-side sign-out | AC-SEC-PLT-38 | API | Session tests with the project's times | In scope |
| SC-A07-04 | A07 | Yes | Given repeated sign-in or reset requests, when the limit is passed, then they are limited; the answer does not say whether the account exists. | `libs/cache` rate limits on sign-in and reset routes; one answer for unknown or wrong account | AC-SEC-PLT-39 | API | Rate and message tests | In scope |
| SC-A07-05 | A07 | N/A - single sign-on is optional and not in Phase 1 (Q-IAM-01 open); revisit if ABC asks for it | Given a valid single sign-on identity with no application account (or the identity service down), when sign-in is tried, then the refusal or the fallback is as the design says. |  |  | API | Tests with a stubbed identity service |  |
| SC-A07-06 | A07 | Yes | Given a cookie that holds a session value, when it is set, then it is not readable by page scripts, is sent only over secure transport and is not sent on cross-site requests; and given a sign-in, when it succeeds, then a new session value is issued and the old one is no longer valid. | HTTP-only, secure, same-site cookies set by `apps/admin_api`; console reads no token in script | AC-SEC-PLT-40 | API | Cookie attribute test; session-fixation test | In scope |
| SC-A07-07 | A07 | Yes | Given a new password that is on the list of common or breached passwords, when it is set, then it is refused with the standard error and the rule is stated to the user. | `libs/accounts` common-password check on set and change; Suggested - to confirm: the list source | AC-SEC-PLT-41 | API | Policy test with a sample of listed passwords | In scope |
| SC-A07-08 | A07 | Yes | Given a role the project names as most privileged, when a person with that role signs in, then a second proof is required (or the project records why not). | `libs/accounts` TOTP required at every sign-in for both administrator roles (L-D4: authenticator app only) | AC-SEC-PLT-42 | API | Sign-in test for the named roles; or the recorded decision | In scope |
| SC-A08-01 | A08 | Yes | Given a change to the main line, when it is merged, then it was reviewed and the release image was built by the pipeline. | Branch rules (review before merge); release image built only by the pipeline | AC-SEC-PLT-43 | Process | Branch rules; pipeline settings | In scope |
| SC-A08-02 | A08 | Yes | Given a stored file, when it is read, then its checksum is checked and a changed file is refused. | Model files (ONNX) checked by hash on fetch and at start-up; the application stores no other files | AC-SEC-PLT-44 | API | Tamper test | In scope |
| SC-A08-03 | A08 | Yes | Given the audit log, when a past entry is changed or removed, then the change is detected. | `libs/audit` append-only table with a hash chain; only the retention job deletes | AC-SEC-PLT-45 | API | Chain or append-only check | In scope |
| SC-A08-04 | A08 | N/A - FDAPI signs no documents | Given a signed document, when it is changed after signing, then the signature check fails. |  |  | API | Only where the project signs documents |  |
| SC-A08-05 | A08 | N/A - the console loads no script or style from another origin; fonts and charts are self-hosted | Given a page that loads a script or style from another origin, when it is loaded, then the page names the expected hash and a changed file is refused by the browser. |  |  | Browser | Browser test; static check of the layout files |  |
| SC-A08-06 | A08 | Yes | Given input that is turned back into objects (files, messages, queue jobs), when it is read, then only plain data formats are accepted, with a schema, and no code or object type comes from the input. | Queue jobs in `libs/queues` carry plain JSON with a schema; no pickle | AC-SEC-PLT-46 | Static | Static rule; test with a crafted payload | In scope |
| SC-A08-07 | A08 | N/A - FDAPI sends and receives no callbacks or webhooks; the terminal passes the answer on itself (INT-02) | Given a call that an outside system makes to the server (callback, webhook), when it arrives, then its signature is checked and an old or repeated call is refused. |  |  | API | Only where the project accepts such calls; tests with a bad signature and a replay |  |
| SC-A09-01 | A09 | Yes | Given a sign-in (success or failure), a refusal, an administrator action or a privilege change, when it happens, then an entry with who, what, when and result is written. | `libs/audit` records sign-ins, refusals, administrator actions and role changes with who, what, when, result | AC-SEC-PLT-47 | API | Audit-log tests per event type | In scope |
| SC-A09-02 | A09 | Yes | Given the logs of a test run, when they are scanned, then no secret or unmasked sensitive value is present. | Log scan step in the pipeline; `libs/observability` never logs images, templates, passwords, keys, codes or tokens | AC-SEC-PLT-48 | Static | Log scan | In scope |
| SC-A09-03 | A09 | Yes | Given repeated failures, when the stated threshold is passed, then an alert is raised to the named owner. | Alert rules for failed sign-ins and unusual key use (Prometheus alerts, e-mail to the operations list) | AC-SEC-PLT-49 | Config | Monitoring configuration | In scope |
| SC-A09-04 | A09 | Yes | Given the logs of every service, when the settings are read, then they go to one store, cannot be changed by the services that write them, and are kept for the stated number of days. | One log store per environment, write-only for services, 3 months kept (T-D4) | AC-SEC-PLT-50 | Config | Log store settings; retention setting | In scope |
| SC-A09-05 | A09 | Yes | Given a suspected security event, when the team needs to act, then a short written plan names the owner, the steps, the contacts and the evidence to keep; it was walked through at least once. | Incident plan (Annex G section on detect, contain, recover) walked through once before go-live | AC-SEC-PLT-51 | Process | Plan document; record of the walk-through | In scope |
| SC-A10-01 | A10 | N/A - no feature fetches an address given by a user; bulk upload takes files, not links | Given a user-supplied address in any field, when the server would fetch it, then it is refused; the server calls only addresses in its configuration. |  |  | API | Test with internal and external addresses; static rule against free URL fetches |  |
| SC-A10-02 | A10 | Yes | Given a slow or failing outside system, when the server calls it, then the call times out, the failure is handled and no internal detail is returned. | Timeouts in the e-mail sender, the key service client and the infrared hook client | AC-SEC-PLT-52 | API | Tests with a stubbed slow and failing service | In scope |
| SC-A10-03 | A10 | Yes | Given an outside system that fails or is slow, when the server calls it repeatedly, then retries wait longer each time and stop after a stated number, a breaker stops further calls for a stated time, and the number of calls at once is capped. | Retry with growing wait and a limit, and a breaker, in the shared outside-call client in `libs/common` | AC-SEC-PLT-53 | API | Tests with a stubbed failing service; limits in the configuration | In scope |

## 5. Security tooling

| Category | Tool chosen | Runs where | Owner |
|---|---|---|---|
| Static analysis | Bandit and Ruff security rules (Python); ESLint security rules (console). Suggested - to confirm | `/dev` security gate, pipeline | Team lead |
| Dependency audit | pip-audit and npm audit (named in Proposal §6) | `/dev` security gate, pipeline | Team lead |
| Secrets scan | Gitleaks. Suggested - to confirm | `/dev` security gate, pipeline | Team lead |
| Dynamic scan (optional) | OWASP ZAP baseline scan against staging. Suggested - to confirm | `run-tests` security mode | QA lead |
| Configuration check | Trivy for images and Terraform (named in Proposal §6) | pipeline, release gate | DevOps engineer |

## 6. Shared platform components

The components that every module reuses (name, library or folder, what it does, which controls it carries). The platform security LLD describes them once.

| Component | Where | Controls it carries |
|---|---|---|
| Access guards and tenant filter | `libs/access` | SC-A01-01 to 03, SC-A04-05 |
| Accounts, sessions, lockout, MFA | `libs/accounts` | SC-A01-05, SC-A02-03, SC-A07-01 to 04, 06 to 08 |
| API keys | `libs/api_keys` | SC-A02-03, SC-A04-01 |
| Audit writer (append-only, hash chain) | `libs/audit` | SC-A01-05, SC-A08-03, SC-A09-01 |
| Rate and size limits | `libs/cache`, `libs/policy`, edge | SC-A04-03, SC-A07-04 |
| Logging with masking | `libs/observability` | SC-A02-05, SC-A03-06, SC-A09-02 to 04 |
| Request schemas and standard error body | `apps/*/schemas`, exception handler | SC-A03-01, SC-A05-04 |
| Header and CORS middleware | `apps/admin_api`, console config | SC-A02-06, SC-A05-01, 02, SC-A07-06 |
| Image check and model integrity | `libs/ml_runtime`, model fetch script | SC-A03-04, SC-A06-04, SC-A08-02 |
| Outside-call client (timeout, retry, breaker) | `libs/common` | SC-A10-02, 03 |
| Queue jobs with schema | `libs/queues` | SC-A08-06 |
| Pipeline gates | Jenkins pipeline | SC-A02-04, SC-A06-01 to 05, SC-A08-01 |

## 7. Public routes, sensitive data and numbers

**Public routes (the only routes without a guard).** Health check and the sign-in, set-password, forgot-password and second-factor routes of the console. Everything else needs a key or a session. Sandbox keys are ordinary keys of the sandbox tenant.

**Sensitive fields.** Face template, API key secret, password hash, second-factor secret, session and refresh tokens, employee ID with name (personal data).

**Numbers used by the tests.** Suggested - to confirm unless a decision id is named.

| Number | Value | Source |
|---|---|---|
| Wrong attempts before lock | 5, unlocked by an administrator | T-D2, CQ-02 |
| Idle end of a session | 15 minutes | T-D2 |
| Access token / refresh token | 15 minutes / 8 hours, rotating | HLD section 11 |
| Password | 12 characters minimum, Argon2id, no reuse of the last 5, common passwords refused | HLD section 11, Q-IAM-02 |
| Invitation link | 7 days, one time, resend cancels the earlier link | T-D8 |
| Second factor | authenticator app only, no text message, no recovery codes in Phase 1 | L-D4 |
| Photos | JPEG and PNG, up to 500 in one bulk upload | T-D3 |
| Log retention | 3 months, cloud and on-premise | T-D4 |
| Revoked key refused within | 60 seconds, at once on revoke | HLD section 11 |

## 7a. Who may use which route (added 11 Dec 2026, R103 to R120)

The rule is unchanged: every route has a guard except the public list above, the tenant comes from the credential and never from the request, and a failure of a check refuses. The table lists what the newer epics added. Each row is covered by a test.

| Route | Credential and role | Refused when | Limits and audit |
|---|---|---|---|
| `POST /v1/faces/challenge`, `/v1/faces/challenge-complete` (head-turn and flash challenges, R106, R114) | API key with the recognition scope; the tenant from the key | no key 401; wrong scope 403 | The challenge id is random and used once; it carries no personal data; a flash id starts with `fl-` |
| `POST /v1/faces/liveness` (stand-alone live-person check) | API key with the recognition scope **and** the tenant capability `standalone_liveness` | no capability 403 `FEATURE_NOT_ENABLED`; allowance used up 429 | Counts against the monthly allowance since R119 |
| `POST /v1/faces/identify-multi` (several faces in one photo, R112) | API key with the recognition scope **and** the platform switch on | switch off: refused | One count and one log line per face; off by default |
| `POST /v1/faces/enroll` duplicate-face guard (R105) | API key with the enrolment scope | the same face is on file for another id: 422 `DUPLICATE_FACE_DETECTED`, nothing saved | On for all tenants; the other person is never named to the caller |
| Monthly allowance (R119) | Every check that uses the live-person model | at 100 per cent: refused; warning at 80 per cent | On by default (`ENFORCE_MONTHLY_ALLOWANCE`); owner decision TBD-PLT02-03 |
| `GET /v1/telemetry/parameters`, `/evaluations`, `/steps`, `/export?panel=` (R118) | API key with the recognition scope; read as a Viewer of the key's tenant | no key 401; wrong scope 403; unknown panel 400 | Only the names `run` and `panel` are read from the request; each export writes an audit entry; no photo, name or key in any panel |
| `POST/GET /admin/v1/reports/jobs`, `GET .../jobs/{id}`, `POST .../jobs/{id}/link`, `POST/GET/DELETE .../schedules` (R120) | Console session, **tenant Administrator only** | Viewer or platform role 403; no session 401; another tenant's job or schedule 404 | At most 3 waiting jobs and 5 schedules per tenant (409); a period of at most 31 days; a finished report kept 7 days; every link issue and download is audited |
| `GET /admin/v1/reports/download?token=` (R120) | **The signed link is the credential** (no session): HMAC-signed, tenant and job inside, valid 10 minutes, key derived from the audit key and never the audit key itself | a bad, changed, old or expired link, or an expired report: one answer, 404 | `no-store`; the download is audited; it is the only route outside the session or key rule besides the public list, and it is guarded by the link check |

Report files hold counts and times only. A file is built by the worker as the person who asked, with the same role check, and is readable only through a link for the same tenant.

## 8. Gaps and open points

Controls that the existing design documents do not yet cover, each with a suggested answer. The owner decides.

| # | Gap or point | Suggested answer | Decision |
|---|---|---|---|
| G-1 | Estimate v1 prices 72 hours of OWASP implementation and hardening and 52 hours of security testing. Building all 53 applicable controls as platform libraries and tests may need more | Check the effort when the Security Baseline epic is written; raise a change request for any excess (scope column then reads CR-baseline) | Open |
| G-2 | Proposal §6 item 4 says the verification includes a penetration test; the decision of 5 Dec 2026 is that it is not included | Correct the Proposal wording, or add a note that Q-018 decides it. The project owner decides which | Open |
| G-3 | HLD v0.8 section 11 says "backup codes for recovery"; decision L-D4 says no recovery codes in Phase 1 | Correct the HLD sentence in the next HLD version | Open |
| G-4 | HLD v0.8 says the penetration test is asked in Q-SEC-01 (Appendix C). The query that goes to ABC is Q-018 in the FRD query pack | Point the HLD sentence at Q-018 in the next HLD version | Open |
| G-5 | A template is stored as a plain vector so the index can search it (HLD decision G.1-03). Protection is encryption at rest, row-level security, least-privilege roles and audit | Keep; ABC security reviews it (Annex G open point 4) | Open - ABC |
| G-6 | Catalogue controls on single sign-on (SC-A07-05) are N/A today and become Yes if ABC chooses single sign-on (Q-IAM-01) | Revisit when Q-IAM-01 is answered | Open - ABC |

## 9. How this baseline reaches the build

The Security Baseline epic (`create-epics`), its stories (`create-user-stories`, `platform: true`), its LLD with section 7a (`create-epic-lld`), its sub-tasks (`create-subtasks`), then `/prd` and `/dev`. Modules reuse the components and write only their own security criteria.

## 10. Version history

| Version | Date | Change |
|---|---|---|
| 0.1 | 05 Dec 2026 | First version from the catalogue |
| 0.2 | 11 Dec 2026 | Section 7a: who may use which route for the head-turn and flash challenges, the stand-alone live-person check, identify-multi, the duplicate guard, the allowance, the key-based accuracy routes, report jobs and the signed download link |
