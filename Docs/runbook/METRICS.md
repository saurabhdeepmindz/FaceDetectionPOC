# Metrics and monitoring hook-up

Version 0.1 - 10 December 2026 (R91). For the person who runs FaceDetectAPI and the monitoring system.

## What it is
Both services (the device API and the admin API) answer `GET /metrics` in the Prometheus text format. It holds counters and timings only. It never holds a tenant, a key, a person's name or ID, a photo or a template: route names are the route **templates** (`/v1/faces/{external_user_id}`), never the real path.

## Who may read it
Closed by default. Set one or both of these (see `.env.example`):

| Setting | Meaning |
|---|---|
| `METRICS_ALLOWED_NETWORKS` | Comma-separated networks of the monitoring system, for example `10.20.0.0/16`. The address is the one the service sees (behind a load balancer, list the balancer's network and keep the token on too). |
| `METRICS_TOKEN` | A long random value. The monitoring system sends `Authorization: Bearer <value>`. Keep it in the host's secret store, never in the repository. |

With neither set, `/metrics` answers 403 to everyone. From outside, the answer is 403 (a normal refusal), not the figures. Do not publish `/metrics` on the public address; let the load balancer route only the monitoring network to it.

## What you get
| Figure | Labels | Use |
|---|---|---|
| `fdapi_requests_total` | `route`, `method`, `status_class` | traffic and error rate (5xx share) |
| `fdapi_request_seconds` (histogram) | `route` | slow routes |
| `fdapi_calls_total` | `call`, `outcome` | checks by outcome (matched, not_matched, refused, failed ...) |
| `fdapi_stage_seconds` (histogram) | `stage` | where time goes: capture, detect, quality, live, embed, match, total |
| `fdapi_spoof_refusals_total` | `code`, `tier` | spoof refusals by reason code and live-person tier (`single`, `burst`, `infrared`) |
| `fdapi_roaming_refusals_total` | `code` | presence-gate refusals (face too far, several foreground faces, off centre, head turned or tilted) |
| `fdapi_head_turn_challenges_total` | `event` | head-turn challenges `asked` and `failed` (a high failed share says the challenge or its limits need tuning) |
| `fdapi_failed_sign_in_total`, `fdapi_key_rejected_total`, `fdapi_refusal_total`, `fdapi_audit_chain_broken_total` | role scope, reason, route | the security alerts (R-series alert rules) |

The figures start at zero when a service starts and are per service instance; the monitoring system adds them up.

## A scrape job (example)
```
scrape_configs:
  - job_name: fdapi-device
    metrics_path: /metrics
    scheme: https
    authorization: { type: Bearer, credentials_file: /etc/prometheus/fdapi.token }
    static_configs: [ { targets: ["<device api host>"] } ]
```

## Alerts to start with
- 5xx share above 2 percent for 5 minutes: `sum(rate(fdapi_requests_total{status_class="5xx"}[5m])) / sum(rate(fdapi_requests_total[5m])) > 0.02`
- Slow checks: `histogram_quantile(0.95, sum(rate(fdapi_stage_seconds_bucket{stage="total"}[5m])) by (le)) > 2`
- Spoof refusals suddenly high: `increase(fdapi_spoof_refusals_total[10m]) > 20` (tune to the site)

## Not covered yet
The dashboard's hourly roll-up and its own latency histogram (EPIC-TEN-01) are not built; the dashboard reads the call log directly. Reports (EPIC-API-06 slice E) are not built.
