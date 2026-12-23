# Tenant photo limits and the live-person floor

Version 0.1 - written 23 December 2026 (release R133, change request CR-FDAPI-0003). Audience: the platform administrator and the tenant Administrator, and the person who supports them.

A tenant holds nine values that decide which photos are refused and how strict the match is. Each is optional: a value that is not saved uses the platform standard. Release R133 added five photo limits and lowered the floor of the live-person pass mark. Tenants that save nothing behave as before R133.

## The nine values
| Name on the console | Key in the parameter pages | Standard | Allowed range | What it does |
|---|---|---|---|---|
| Match strictness | `match_threshold_pct` (hundredths) | 0.42 (42) | 0.30 to 0.60 (30 to 60) | Two faces are the same person at or above this similarity. Higher is stricter. |
| Minimum face size (pixels) | `min_face_px` | 80 | 40 to 300 | A face with fewer pixels in height is refused as too small or too far. |
| Largest head angle (degrees) | `max_head_angle_deg` | 25 | 5 to 45 | One head angle for turn, nod and roll; a per-axis value below overrides it for that axis. |
| Live-person pass mark | `liveness_threshold_pct` (hundredths) | 0.58 (58) | floor to 0.95 (floor to 95); floor 0.45 (45) unless the platform setting below is changed | The live-person check must be at least this sure before a face counts. A lower value passes more real faces and can also pass more fakes. |
| Smallest face height (percent of the picture) | `min_face_height_percent` | 20 | 5 to 60 | A face that fills less of the picture height is refused as too far. |
| Largest distance from the centre (percent) | `max_centre_offset_percent` | 25 | 10 to 50 | A face further from the middle of the picture is refused. |
| Largest head turn left or right (degrees) | `max_yaw_deg` | 25 | 5 to 45 | A head turned further to a side is refused. |
| Largest head nod up or down (degrees) | `max_pitch_deg` | 20 | 5 to 45 | A head tilted further up or down is refused. |
| Largest head roll (degrees) | `max_roll_deg` | 20 | 5 to 45 | A head tilted towards a shoulder is refused. |

Rules: all values are whole numbers (the two ending in `_pct` are in hundredths, so 50 means 0.50). A value outside its range is refused and nothing is saved. A group's own limits (card "Gate limits for each group", `GATE-LIMITS.md`) are applied after the tenant's values. The photo checks of enrol, verify and identify and the frame guide (`inspect-frame`) all use these values.

## Values prepared for the December 2026 customer tenant (phone preset)
Match strictness 0.50, minimum face size 60, largest head angle 35, live-person pass mark 0.50, smallest face height 15, distance from the centre 35, head turn 35, head nod 35, head roll 25. The customer's tenant gets them after their test with strangers and fake photos (`Docs/customer-testing/TESTING-STEPS.md` section 9). The standard values of other tenants do not change.

## Platform administrator: set or approve the values
All steps need the Super Administrator role. A Support person can read only.

1. **Approve a request.** Console page **Parameter Approvals** (`/platform/parameter-approvals`). Each request names the tenant, the key, the value, the reason and the old value. Approve, or reject with a reason. API: `GET /admin/v1/platform/parameter-requests`, then `POST .../{request_id}/approve` or `.../reject`. An approved value is in use within about 30 seconds. A value that no longer fits its range gives 409.
2. **Set directly.** Console page **Change a Parameter Directly** (`/platform/parameter-direct`): choose the tenant and the key, enter the value and a reason. API: `PUT /admin/v1/platform/tenants/{tenant_id}/parameters/{key}`. It records a request that is approved at once, so it appears in **Parameter History**. Use it when the customer asks for the preset by e-mail or the Administrator cannot reach the page.
3. **Look at what a tenant has.** `GET /admin/v1/platform/tenants/{tenant_id}/parameters` returns each key with its range, default and the value in force. **Parameter History** (`/platform/parameter-history`) lists who asked, who decided, when, the old and the new value.

Every step is audited and listed in Parameter History (the "Policy changes" table in the Audit Log Viewer does not show changes made through approval). The five photo keys are saved in the tenant's policy row (migration 0039) and read by the device API within about 30 seconds; no restart is needed.

## Tenant Administrator: the policy page
Console page **Match Strictness and Policy** (`/policy`; only the tenant Administrator, a Viewer and a platform person get 403).

1. The page shows the nine values in two groups, "Matching and the live-person check" and "Photo quality limits", each with its standard value and range.
2. The button **Fill in the values for photos from phones** fills the form with the preset above. It sends nothing. The Administrator can change any value first.
3. The Administrator writes a reason (3 to 300 characters) and asks for approval. The request waits for the platform administrator (section above).
4. After approval the page shows the new values and "Last changed on ... (IST)".

## Check what a tenant really uses
- Tenant side: `GET /admin/v1/policy` (tenant Administrator session) returns `policy` (the nine values in force), `defaults` (nine) and `ranges` (nine) and the last change. Before R133 it returned four values; clients that read four keep working.
- Platform side: `GET /admin/v1/platform/tenants/{tenant_id}/parameters`.
- If a value was changed less than 30 seconds ago, wait and read it again.

## The floor of the live-person pass mark (platform setting)
The lowest pass mark a tenant may hold is a platform setting, not a console value.

| Setting | Default | Allowed | Read |
|---|---|---|---|
| `FDAPI_POLICY_LIVENESS_FLOOR_PCT` | 45 (0.45) | 30 to 58 | Once at start; a restart is needed after a change. A value outside 30 to 58 stops the start. |

The standard pass mark stays 0.58. The floor only widens what a tenant may ask for.

Set it on **both** apps that read the catalogue, `admin-api` and `recognition-api`, to the same value:
- **Railway:** service variable `FDAPI_POLICY_LIVENESS_FLOOR_PCT` on each service (for example `railway variable set FDAPI_POLICY_LIVENESS_FLOOR_PCT=45 --service admin-api`), then redeploy or restart the service so it is read.
- **Docker compose (single server or production):** add `FDAPI_POLICY_LIVENESS_FLOOR_PCT: "45"` under `environment` of `admin-api` and `recognition-api` (a commented example is in `source-code/docker-compose.production.yml`), then `docker compose up -d admin-api recognition-api`.
- **Local run:** set it in the shell before the start script.

Before raising the floor, check which tenants hold a live-person pass mark below the new floor (step "Look at what a tenant has"); a value must lie inside the allowed range.

## Roll back
- **One tenant:** set the standard values with **Change a Parameter Directly** (or ask for them on the policy page and approve). In use within about 30 seconds. People already enrolled stay enrolled.
- **The floor:** set `FDAPI_POLICY_LIVENESS_FLOOR_PCT` back to 58 and restart the two apps. No tenant can then hold a pass mark below 0.58.
- **The release:** the migration 0039 down step drops the five columns; the previous release (tag R132) does not read them.

## Safety notes
- Only the live-person pass mark below 0.58 can raise false accepts; set it per tenant and only after the stranger and fake-photo test.
- A tenant Viewer, a platform person without the approval right and a device key cannot change a tenant's values; the tenant always comes from the session or key.
