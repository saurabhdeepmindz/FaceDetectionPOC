# StartStopScript - run the demo on this laptop

| Script | What it does |
|---|---|
| `start.bat` | Starts the recognition API (port 8000) and the portal (port 8080); waits until both answer |
| `stop.bat` | Stops both (by saved process number, then by port) |
| `status.bat` | Shows what is running |

After `start.bat`, open **http://localhost:8080/** - it links to everything and lists the demo keys.

| Address | What |
|---|---|
| http://localhost:8080/ | Start page: links, demo keys, first calls |
| http://localhost:8000/docs | Live Swagger: press **Authorize**, enter `key-a`, try the calls |
| http://localhost:8080/openapi/ | Offline Swagger page of both APIs (recognition and admin) |
| http://localhost:8080/admin/ | Admin console **designs** (clickable high-fidelity screens) |

## What this really is (say so to the customer)
- The recognition API is the real application, with its real checks (key, scope, tenant, limits, headers, error bodies).
- Behind it are **stand-ins**: faces live in memory only (lost on stop); the face model is a stand-in, so the *same picture file* matches and a different photo of the same person does not; the quality gate and live-person check always pass.
- The **admin console is not built yet** (no pages, and the admin API has no routes). What is shown are the approved designs, not a working application.
- Real recognition needs OpenCV, the AuraFace model, the database wiring and real photos from ABC.

## Files
`demo_server.py` (API with stand-ins), `portal_server.py` (start page, designs, Swagger), `portal/index.html`, `start.ps1`, `stop.ps1`, `status.ps1`, logs and process numbers in `run/`.
Needs the backend environment: `cd source-code\backend` then `uv sync` once. Only for a laptop: the demo refuses nothing about the network, it listens on 127.0.0.1 only.

## Real-database mode (Docker)
| Script | What it does |
|---|---|
| `start-real.bat` | Builds and starts PostgreSQL (pgvector), Redis, the migrations and the recognition API in Docker; API on http://localhost:18000/docs |
| `make-test-key.bat` | Creates a tenant and an API key in the real database and prints the key once |
| `stop-real.bat` | Stops it (data is kept); `stop-real.bat -Wipe` also deletes the database |

What is real: key check against the key table (with a Redis cache and failed-key counter), tenant status, rate limit in Redis, call log, audit log, usage table. What is not: the face pipelines (OpenCV, AuraFace, MiniFASNet are not installed), so enrol, verify and identify answer 503 once the key check passes. The stand-in demo above (`start.bat`) is the one that shows faces. Passwords are made on the first start and kept in `run\real.env` on this laptop only.
