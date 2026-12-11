# Reports (CSV download)

`GET /admin/v1/reports` gives a Tenant Administrator a CSV of their own tenant's counted checks (verify and identify). It is built at once from the same data as the dashboard; nothing is stored and there is no link to share.

| Query name | Meaning |
|---|---|
| `type` | `checks_by_day`, `refusals_by_reason` or `summary` (required) |
| `from`, `to` | days in IST, `YYYY-MM-DD`; default the last 31 days; a period is at most 31 days and within the 92 days kept |
| `gate` | optional group id; must be one of the tenant's groups |

**Who:** Tenant Administrator only (Viewer, Platform people: 403; no session: 401). The tenant is always the session's.
**Limits:** 6 reports a minute for each person (429 with Retry-After).
**Content:** counts, shares and response times only. No photo, no template, no key, no person. Cells that look like formulas are made safe.
**Audit:** each download writes `report_downloaded` (type, period, gate, row count).
**Reply:** `text/csv` attachment, Cache-Control `no-store`, file name `report-<type>-<from>-<to>.csv`.

**Console page:** the tenant Administrator menu has a Reports item (`/reports`): choose a report and a period, press Download CSV. The Viewer has no Reports item and the server refuses the page (and the route) for a Viewer. The page has a Gate choice (All gates, or one of the tenant's groups, read from `GET /admin/v1/reports/gates`, Tenant Administrator only).

## Report jobs, signed links and schedules (R120)
A report can also be asked for and built later. All routes are tenant Administrator only (the download is guarded by its signed link).

| Route | What it does |
|---|---|
| `POST /admin/v1/reports/jobs` | Ask for a report (same `type`, `from`, `to`, `gate`); 201 with the queued job; 409 `TOO_MANY_REPORTS` when 3 are waiting |
| `GET /admin/v1/reports/jobs`, `GET .../jobs/{id}` | The last 20 jobs of the tenant (state queued, running, done, failed, expired) or one job |
| `POST /admin/v1/reports/jobs/{id}/link` | A download path that works 10 minutes (the issue is audited) |
| `GET /admin/v1/reports/download?token=` | The CSV; a bad, changed or old link is one 404 |
| `POST/GET/DELETE /admin/v1/reports/schedules` | Up to 5 schedules (daily, weekly or monthly, covering 1 to 31 days); each makes a job at 02:00 India time; a late worker makes one job, not a burst |

A worker in the admin API builds one job at a time. A finished report is kept in the database for 7 days, then emptied (state expired); a file is at most 1 MB. The console Reports page has a "Reports made later" section for all of this. Migration 0036 adds the tables report_jobs and report_schedules (row-level security; the tenant purge removes them).
