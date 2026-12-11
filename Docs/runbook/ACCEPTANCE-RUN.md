# Acceptance run: the commands, in order, and what to keep

Version 0.1 - written 11 December 2026 (release R123). Run these against the server that ABC will accept. Every command prints a result and exits 0 on a pass.

| Step | Command (from `source-code/backend`) | Passes when | Keep as evidence |
|---|---|---|---|
| 1 Route inventory | `PYTHONPATH=. python scripts/route_inventory_report.py --out inventory.md` | no route is OPEN | `inventory.md` |
| 2 Security suite | `make security` (or `python scripts/run_security_suite.py`) | no failed or skipped case | the security report |
| 3 Hosting evidence | `python scripts/hosting_evidence.py --help` (see `HOSTING-EVIDENCE.md`) | TLS, headers and certificate checks pass | its report |
| 4 Load and spike | `FDAPI_LOAD_KEY=<a recognise key> python scripts/load_run.py --base-url https://<api> --path /v1/telemetry/parameters --workers 8 --seconds 60 --out load.json` | all three phases PASS | `load.json` and the printed table |
| 5 Accuracy and spoof | `python scripts/evaluate.py --tenant <id> --scores scores.csv --dataset "ABC set" --model-version m1 --operator <name>` (see `EVALUATION-COMMAND.md`) on ABC pictures | targets of the acceptance table met | the stored evaluation run |

## Notes for step 4
- The key is read only from the environment and goes only in the header; it is not printed or written to `load.json`.
- Start with a read route (the example above). For a check route, send a small request body with `--method POST --body-file body.json`; each request then uses a challenge, so use a test tenant and expect the request limit (429) to appear; 429 is counted apart and does not fail the run.
- Targets (decision 1 of the open decisions): average and p95 under 250 ms, at least 15 requests a second, server errors under 0.1 per cent.
- The run is tried only against a local test server so far; **no figure from a real server exists yet**. Run it on the 8-core and the T4 server and write the numbers into the acceptance report.
- A load run adds rows to the check log of the tenant it uses; use a tenant made for the test.
