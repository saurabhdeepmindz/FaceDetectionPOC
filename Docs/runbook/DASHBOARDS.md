# Dashboards runbook - platform administrator and tenant administrator

Version 0.1 - 11 December 2026. Covers releases R126 (platform dashboard) and R127 (tenant dashboard additions). Design: HLD v0.14 sections 20.7 to 20.9. Requirements: FRD addendum v0.12 (FR-052.1, FR-052.2, FR-054.1 to FR-054.4).

## Who sees what
| Person | Page | Sees |
|---|---|---|
| Platform administrator, support person | Platform Overview, section "Platform dashboard" | Numbers for all tenants or one chosen tenant: checks, verified, spoofs blocked, roaming filtered, tenants with checks, response time p95, decision mix, response-time and checks graphs, refusals by reason, busiest tenants. **Never a person, an outside ID, a name or a request ID.** |
| Tenant administrator | Dashboard | The same figures for the own tenant, plus enrolled profiles, recent checks with person and match %, and the registered directory (add, delete). |
| Tenant viewer | Dashboard | Reads everything above; has no Add or Delete. |

## Reading the figures
- Only verify and identify calls are counted; test calls never.
- **Roaming filtered** = refused for where the face stands: too far, off centre, head turned away, head tilted. **Spoof blocked** = refused as a fake. These are shown apart from other refusals.
- **Match %** is the similarity of the best candidate (identify) or of the asked person (verify), 0 to 100. A check made before release R127 shows no person and no score ("Not recognised").
- Names are read from the tenant's own directory when the page is opened. The check record keeps only the outside ID and the score.

## Erasing a person
Delete in the Registered directory asks first, then erases the person and every face for good. The person's outside ID is cleared from their earlier checks; the match score stays as a number with no link to anyone. A deletion record (outside ID, who asked, when) is kept.

## Deploying (release R127 and later)
1. Admin API first: it applies migration 0038 on start (check the log line `Running upgrade 0037 -> 0038`).
2. Recognition API next: it writes the new columns.
3. Console last.

## If a panel is empty or fails
- "No checks match": the filter or the search finds nothing; clear it.
- "Could not be loaded": try again; if it persists, check the admin API health and its log. A 401 sends the user to the Session ended page. A 403 on the platform dashboard means a tenant account was used.
- Platform dashboard empty for a tenant: that tenant made no verify or identify call in the period.
