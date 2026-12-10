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

Not built (LLD EPIC-API-06 slices E2 to E4): background report jobs with a status page, stored files with signed links, schedules. They need a queue and object storage; this slice gives the answer in one request instead.
