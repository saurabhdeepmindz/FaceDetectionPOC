# EPIC-PLT-05 Tenant parameters with platform approval - user stories

Version 0.1 - written 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Draft for the owner's review** (nothing is built).
Text in *[S]* is suggested and goes to the owner to confirm. Story ids are `US-PLT05-nnn`, contracts `C-PLT05-nn`. (The screen code PLT-05 in the high-fidelity pages is the Create Tenant page; this epic is a different thing with the same number.)

## 1. The rule the owner gave (7 Dec 2026 review)
1. A **Tenant Administrator** edits the parameters of their own tenant.
2. A **Platform administrator approves** the change before it takes effect.
3. Every step is audited: **who** changed it (id), **what** (old and new value) and **when** (timestamp); the approval or refusal is audited in the same way.

## 2. How it works, in plain words
- A parameter is a named setting with a **default**, an allowed **range** and a flag "tenant may ask to change". The platform owns this list (the *catalogue*); a tenant cannot add, remove or widen anything in it.
- The Tenant Administrator sends a **change request** (parameter, new value, a written reason). Nothing changes yet; the tenant keeps using its current value.
- A Platform Super Administrator sees the waiting requests of all tenants, then **approves** or **rejects** (with a reason). Approval applies the value in the same step it is recorded, so there is never an approved request that is not in force, or a value in force without an approved request.
- Every part of the system that needs a parameter reads its **effective value** through one reader: the approved tenant value, else the platform default.
- *[S]* One open request per parameter and tenant. A request nobody decides expires after 14 days and says so in the log.
- *[S]* Four eyes: the person who approves is never the person who asked (they are in different worlds anyway: a tenant person asks, a platform person approves). Support (View-only) can read the queue and the history; it cannot decide.

## 3. Suggested catalogue (first list, to confirm - this is open point 1)
| Key | Meaning | Default | Range | Tenant may ask |
|---|---|---|---|---|
| `match_threshold` | How strict a match must be (EPIC-TEN-06; today saved at once) | 0.42 | 0.30 to 0.60 | yes |
| `min_face_size_px` | Smallest face accepted | 80 | 40 to 300 | yes |
| `max_head_angle_deg` | Largest head turn accepted | 25 | 5 to 45 | yes |
| `liveness_pass_mark` | Pass mark of the live-person check | 0.85 | 0.50 to 0.95 | yes |
| `check_retention_days` | How long the check log is kept | 92 | 30 to 92 | yes (shorter only) |
| `dashboard_default_days` | Default window of the Dashboard | 7 | 1 to 92 | yes |
| `export_row_limit` | Rows in one CSV | 100,000 | 1,000 to 100,000 | yes |
| `enforce_monthly_allowance` | Stop checks at 100% of the allowance (true) or warn only (false) | false | true or false | **no** (platform only) |
| `requests_per_minute`, `monthly_allowance` | Already set by the platform (EPIC-PLT-02) | - | - | **no** |

Rule *[S]*: a tenant may only move a value **inside** the platform range; a value that makes the system less safe than the default (for example a lower pass mark) still needs approval, like every other change.

## 4. Stories

| Id | Type | Title | Size |
|---|---|---|---|
| US-PLT05-001 | BE | Platform owns the parameter catalogue | Medium |
| US-PLT05-002 | BE | Tenant Administrator sends a change request | Medium |
| US-PLT05-003 | BE | Tenant Administrator withdraws a waiting request | Low |
| US-PLT05-004 | BE | Platform Super Administrator reads the waiting requests | Low |
| US-PLT05-005 | BE | Platform Super Administrator approves a request | High |
| US-PLT05-006 | BE | Platform Super Administrator rejects a request | Low |
| US-PLT05-007 | BE | Effective value reader used by every part of the system | Medium |
| US-PLT05-008 | BE | Every step is audited and the history can be read | Medium |
| US-PLT05-009 | BE | Requests that nobody decides expire | Low |
| US-PLT05-010 | BE | Tenant is told the decision | Low |
| US-PLT05-011 | FE | Tenant Parameters page for the Tenant Administrator | Medium |
| US-PLT05-012 | FE | Viewer reads the parameters and cannot change them | Low |
| US-PLT05-013 | FE | Parameter Approvals page for the Platform Super Administrator | Medium |
| US-PLT05-014 | FE | Parameter history page with CSV export | Low |
| US-PLT05-015 | INT | Test pack: separation, approval and audit end to end | Medium |

Allowance for sprints: 10 backend and 5 front-end stories fit three sprints (about two releases).

### US-PLT05-001 (BE) Platform owns the parameter catalogue
**As** the Platform Super Administrator **I want** the list of parameters, their defaults and ranges to be held by the platform **so that** no tenant can widen a range or add a parameter.
- Contract C-PLT05-01 `GET /admin/v1/parameters` (tenant person: the catalogue entries with `tenant_editable` true, with the effective value of the tenant and the pending request if any; platform person: the whole catalogue) *[S path]*.
- AC-PLT05-001.1 Given a Tenant Administrator, when the list is read, then each entry shows key, name, default, range, effective value, whether a request is waiting, and nothing of any other tenant.
- AC-PLT05-001.2 Given a parameter marked "platform only", when a Tenant Administrator reads the list, then it is not offered.
- AC-SEC-PLT05-001.3 (OWASP A01, A04) Given any route, when a tenant tries to add, change or remove a catalogue entry, then there is no such route (404/405) and the catalogue table is read-only to the application role (proved on PostgreSQL).
- AC-PLT05-001.4 The catalogue is code-defined and seeded by a migration; a range is checked when the catalogue loads (low below high, default inside the range).

### US-PLT05-002 (BE) Tenant Administrator sends a change request
- Contract C-PLT05-02 `POST /admin/v1/parameter-requests` body `{key, value, reason}` *[S path]*; reply 201 with the request (id, key, old value, new value, state `waiting`, who, when).
- AC-PLT05-002.1 Given a Tenant Administrator and a value inside the range, when the request is sent, then it is stored as `waiting`, the value in force does not change, and an audit entry is written in the same unit of work.
- AC-PLT05-002.2 Given a value outside the range, a wrong type, a key that is not in the catalogue, a platform-only key, or a reason shorter than 3 or longer than 300 characters, then 400 with the field and nothing is stored.
- AC-PLT05-002.3 Given a request already waiting for the same key, then 409 and nothing is stored. A value equal to the one in force is 400 ("no change").
- AC-SEC-PLT05-002.4 (A01) Only a Tenant Administrator of the tenant; Viewer 403; platform person 403; the tenant comes from the session and never from the body.
- AC-SEC-PLT05-002.5 (A03, A04) Values are read as typed values (no text-to-number guessing); the reason is stored as text and shown as text; one idempotency key per request makes a double click one request.
- Rate limit *[S]*: 30 requests an hour per person.

### US-PLT05-003 (BE) Tenant Administrator withdraws a waiting request
- Contract C-PLT05-03 `DELETE /admin/v1/parameter-requests/{id}`.
- AC-PLT05-003.1 A waiting request of the person's tenant becomes `withdrawn`; an audit entry names the person; it can no longer be approved.
- AC-PLT05-003.2 A request already decided is 409; another tenant's request is 404.

### US-PLT05-004 (BE) Platform Super Administrator reads the waiting requests
- Contract C-PLT05-04 `GET /admin/v1/platform/parameter-requests?state=waiting&tenant=&offset=&limit=` *[S path]*.
- AC-PLT05-004.1 The queue lists oldest first: tenant name and code, key, old value, new value, reason, who asked (id, shortened name), when asked, days waiting.
- AC-PLT05-004.2 Support may read the queue (`read_only`); a tenant person gets 403.
- AC-SEC-PLT05-004.3 (A01) Filters and paging are checked against a fixed list; names are shortened (`ab***@domain`).

### US-PLT05-005 (BE) Platform Super Administrator approves a request
- Contract C-PLT05-05 `POST /admin/v1/platform/parameter-requests/{id}/approve` body `{note?}`.
- AC-PLT05-005.1 Given a waiting request, when the Super Administrator approves, then in **one unit of work**: the request becomes `approved` with the approver (id) and time, the tenant's value is set to the requested value (a new row, the previous one is kept as history), and the audit entry is written; if any step fails nothing is kept.
- AC-PLT05-005.2 The value is checked against the **current** catalogue range at approval time (the range may have changed since the request); outside it is 409 `OUT_OF_RANGE` and the request stays waiting.
- AC-PLT05-005.3 The value in force is changed by the approval only; the request, the value row and the audit entry carry the same request id.
- AC-SEC-PLT05-005.4 (A01, A04) Super Administrator only (Support 403, tenant person 403); two approvals at the same moment give one approval and one 409 (row lock, proved on PostgreSQL); an already decided request is 409.
- AC-SEC-PLT05-005.5 (A09) The audit entry cannot be changed or deleted by any route.

### US-PLT05-006 (BE) Platform Super Administrator rejects a request
- Contract C-PLT05-06 `POST /admin/v1/platform/parameter-requests/{id}/reject` body `{reason}` (required, 3 to 300 characters).
- AC-PLT05-006.1 The request becomes `rejected` with approver, time and reason; the value in force is unchanged; an audit entry is written.
- AC-PLT05-006.2 Same role, race and already-decided rules as approve.

### US-PLT05-007 (BE) Effective value reader
**As** any service **I want** one reader that returns the value in force for a tenant **so that** no code decides it a second way.
- Port `ParameterReader.value_for(tenant, key)`: the approved tenant value, else the catalogue default. Read on every call (no cache) *[S: a short cache can be added later]*.
- AC-PLT05-007.1 With no approved row the default is returned; after an approval the new value is returned from the next call; a rejected or waiting request never changes it.
- AC-PLT05-007.2 The existing consumers (match strictness, retention, dashboard window, export limit) read through this port; nothing reads the old settings table directly. *(Moving EPIC-TEN-06 from "saved at once" to "request and approve" is a consequence: see the open point 3.)*
- AC-SEC-PLT05-007.3 (A01) The tenant is the one of the call; a row of another tenant is never visible (row-level security).

### US-PLT05-008 (BE) Every step is audited and the history can be read
- Contract C-PLT05-07 `GET /admin/v1/parameter-history?key=&from=&to=&offset=&limit=` (tenant: own tenant; platform: all, filter by tenant) and `/export` for CSV.
- AC-PLT05-008.1 The log has one entry for each step: **requested**, **withdrawn**, **approved**, **rejected**, **expired**. Each shows the parameter, old value, new value, who (id and shortened name), role, request id, **timestamp (IST)** and, for a decision, the approver (id and name) and their time and reason.
- AC-PLT05-008.2 Entries are written in the same unit of work as the change, so a change without an entry is impossible.
- AC-SEC-PLT05-008.3 (A09) There is no route that changes or deletes an entry; the application role has insert and read only (proved on PostgreSQL).
- AC-SEC-PLT05-008.4 CSV text is protected against spreadsheet formulas; 20 exports a minute per person.

### US-PLT05-009 (BE) Requests that nobody decides expire
- A scheduled step marks a request waiting more than 14 days *[S]* as `expired` with an audit entry "expired"; it never changes a value.
- AC-PLT05-009.1 Run twice, it gives the same result (no second entry). AC-PLT05-009.2 The queue and the tenant page show the request as expired.

### US-PLT05-010 (BE) Tenant is told the decision
- Same pattern as TBD-PLT02-05: a console notice for the Tenant Administrator (a flag on the Parameters page) behind a notifier port; e-mail can be added behind the same port when the mail settings exist.
- AC-PLT05-010.1 After an approval or a rejection the tenant page shows the decision, who decided and when, until the person has seen it.

### US-PLT05-011 (FE) Tenant Parameters page for the Tenant Administrator
- Uses C-PLT05-01, 02, 03. HF page to be drawn (the Parameters page is new); the layout follows the Match Strictness page.
- AC-PLT05-011.1 A table: parameter, value in force, allowed range, state (Nothing waiting, Waiting for approval, Approved on, Rejected on). A status is a word and a shape.
- AC-PLT05-011.2 "Request a change" opens a dialog: the value (checked against the range before sending), the reason (required), and a line "A platform administrator must approve this before it takes effect." Send and Cancel; Cancel sends nothing.
- AC-PLT05-011.3 A waiting row shows the requested value, who and when, and "Withdraw".
- AC-PLT05-011.4 A refusal (range, already waiting, role) is shown in words; an ended session opens Session ended with this page to return to.

### US-PLT05-012 (FE) Viewer reads the parameters and cannot change them
- AC-PLT05-012.1 A Viewer sees the table and the read-only line "You are signed in as a Viewer. You can read this page and export it; you cannot change anything (T-D9)." with no "Request a change" and no "Withdraw".
- AC-SEC-PLT05-012.2 The hidden button is a comfort; the server refuses every call (AC-SEC-PLT05-002.4).

### US-PLT05-013 (FE) Parameter Approvals page for the Platform Super Administrator
- Uses C-PLT05-04, 05, 06. Menu item for the Super Administrator.
- AC-PLT05-013.1 A queue table oldest first with tenant, parameter, old to new value, reason, who and when, days waiting; filter by tenant.
- AC-PLT05-013.2 Approve asks a question that names the tenant, the parameter and both values; Reject asks for a reason (required). Cancel sends nothing; one call at a time.
- AC-PLT05-013.3 Support sees the queue with a View-only note and no buttons.
- AC-PLT05-013.4 A request decided by someone else meanwhile shows "already decided" and the row goes.

### US-PLT05-014 (FE) Parameter history page with CSV export
- Uses C-PLT05-07. Tenant Administrator and Viewer see their tenant; the Super Administrator and Support see all tenants with a tenant filter.
- AC-PLT05-014.1 A table of entries with who, role, timestamp, old and new value, request id and decision; period filter (default 30 days, at most 365); Export CSV.
- AC-PLT05-014.2 Empty state "No parameter change yet".

### US-PLT05-015 (INT) Test pack
- AC-PLT05-015.1 End to end: request, approve, the effective value changes for the next call, history shows three entries with the right people and times.
- AC-PLT05-015.2 Separation: tenant A cannot read, withdraw or see requests of tenant B; a Tenant Administrator cannot approve; Support cannot decide; no route edits the audit.
- AC-PLT05-015.3 Concurrency: two approvals at once give exactly one.

## 5. Open points for the owner (Appendix B of this epic)
1. **Which parameters a tenant may ask to change** (section 3 table is a suggestion).
2. **Who may approve:** Super Administrator only (suggested), or also Support.
3. **Match strictness today is saved at once by the Tenant Administrator (EPIC-TEN-06, built in R57).** If it should now need approval, R-PLT05 changes that screen: the Save button becomes "Request a change". Suggested: yes, strictness, face size, head angle and pass mark all go through approval, because they change who is let in.
4. **Time limit of a waiting request** (suggested 14 days, then expired).
5. **Emergency path:** may a Super Administrator change a tenant's parameter directly (audited as "set by platform")? Suggested: yes, with a reason, because a tenant may be locked out of its own gate.
6. **Notification channel:** console flag first (suggested), e-mail once Deepmindz IT gives the mail settings.

## Built in R62 and R63 (what differs from the draft above)
- One history route serves a tenant (own rows) and the platform (all rows, `tenant` filter); the platform pages have their own addresses (`/platform/parameter-approvals`, `/platform/parameter-history`).
- A direct platform change is `PUT /admin/v1/platform/tenants/{tenant_id}/parameters/{key}`; it has no screen yet.
- The decision is shown on the parameter's entry (last decision and note); there is no "seen" flag.
- The audit entry is written after the unit of work commits; the request table is the single record written in the same unit as the value, so the value in force and the approved request cannot differ.
- The catalogue holds three tenant settings and the four strictness values (US-PLT05-020). The two thresholds are kept in hundredths. The platform-only settings of the backlog are not in the catalogue yet.
- The expiry after 14 days is a service method; nothing calls it on a schedule yet.

## Added in R133 (CR-FDAPI-0003)

### US-PLT05-030 (BE, FE) Five photo-quality limits in the parameter catalogue
- FRD: FR-009.5. Sub-tasks: ST-PLT05-030-BE-01, ST-PLT05-030-FE-01.
- Keys: `min_face_height_percent` 20 (5 to 60), `max_centre_offset_percent` 25 (10 to 50), `max_yaw_deg` 25 (5 to 45), `max_pitch_deg` 20 (5 to 45), `max_roll_deg` 20 (5 to 45). The ranges equal the group-limit ranges. The catalogue has twelve entries.
- AC-PLT05-030.1 Given the catalogue, when it is read, then it holds the five keys with the platform standard as default, none of the keys ends in `_pct`, and the catalogue has twelve entries.
- AC-PLT05-030.2 Given a value for one of the five keys, when it is checked, then a whole number inside the range (equal to the group-limit range) is accepted either way and a value outside or of the wrong kind is refused.
- AC-PLT05-030.3 Given the platform parameter pages, when they list names, then the five keys have their names and show as whole numbers.
- Test cases: TC-PLT05-030-P01, TC-PLT05-030-P02, TC-PLT05-030-P03, TC-PLT05-030-P04, TC-PLT05-030-P05, TC-PLT05-030-C01.
- The live-person pass mark may now go down to the platform floor (0.45, US-API03-030); the default stays 0.58.
