# Contracts owned in more than one epic (found at S17, 5 Dec 2026)
SETTLED 5 Dec 2026 (user instruction): the suggested single owner owns each route; the other epic keeps a reference-only contract (marked internal, with an owned_by note). The usage route stays one route with two scopes (platform: PLT-03; tenant: TEN-08), TEN-01 reads TEN-08.

| Route | Owners now | Suggested single owner |
|---|---|---|
| DELETE /admin/v1/employees/{employee_id} | API-07 (C-API07-02), TEN-02 (C-TEN02-04) | TEN-02 (screen); API-07 keeps the rules |
| GET /admin/v1/kpis/series | TEN-01 (C-TEN01-04, -05), TEN-10 (C-TEN10-03) | TEN-01 |
| GET /admin/v1/usage | PLT-03 (platform scope), TEN-01, TEN-08 (tenant scope) | two scopes: PLT-03 and TEN-08; TEN-01 uses TEN-08 |
| GET /health/live, /health/ready, /metrics | API-06, API-08 | API-06 |
| GET /v1/telemetry/logs | API-05 (C-API05-08), TEN-07 (C-TEN07-04) | TEN-07 |
| POST /v1/api-keys | API-05 (C-API05-07), TEN-05 (C-TEN05-05) | TEN-05 |
Also: API-04 describes gate-limit fields on the site policy route owned in TEN-06; the policy scope (per tenant or per site) is an open decision.
