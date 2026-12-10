# Health checks and stage timings (R86)

Both APIs (the device API and the admin API) answer two public routes. They need no key and show no detail.

| Route | Meaning | Answer |
|---|---|---|
| `GET /health/live` | The process runs. Reads nothing. | 200 `{"status":"live"}` |
| `GET /health/ready` | The service can do its work now. | 200 `{"status":"ready","checks":{...}}` or 503 `{"status":"not_ready","checks":{...}}` |

**What "ready" checks.** `database` (one `SELECT 1`), `cache` (one read from Redis), and for the device API with the real models `models` (the four model files and `models.manifest.json` are in the model folder; the checksum check runs at start-up). A check that fails, raises or takes more than 2 seconds counts as failed. The answer is kept 5 seconds, so a monitor cannot load the database. If nothing is wired the answer is 503 (it fails closed). A failed check shows only its name and `failed`, never a reason.

**Which one to use.**
- The container health checks (`Dockerfile`, compose files, Railway) stay on **`/health/live`**: a database blip must not make the platform restart a healthy process.
- A load balancer or a gate program uses **`/health/ready`** to decide whether to send calls. A monitor can alert on 503.

**Stage timings.** Every verify and identify answer carries `timings_ms` with `capture` (decode, gate, live-person check), `embed` (the face model), `match` (the database search) and `total`; an enrolment shows `capture`, `embed`, `store` and `total`. The same figures are in the call log row and on the Audit Log page.

**First call after a start (changed in R87).** The face models are big, so the service now loads and runs each once in the background right after it starts (about 10 to 15 seconds on a PC). `/health/live` answers at once; `/health/ready` answers 503 with `models` failed until the loading is done, then 200. Route traffic only when ready. Before R87 the first check after a start took about 8 seconds (`embed` 7000 ms). If the loading fails, the service stays not ready and the log names the model that failed (never a path).
