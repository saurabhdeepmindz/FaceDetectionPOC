# Deploying the admin application (R69)

Version 0.1 - written 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Audience: the person who installs and runs the server (Deepmindz engineer).

This brings up the **admin application** only: PostgreSQL 16 (pgvector), Redis, the database migrations, the admin API and the console. The device (recognition) API is not part of it; it waits for the real models.

## 1. What you need
- One Linux (or Windows) server with Docker 24 or newer and the Compose plugin; 4 GB of memory is enough for the admin application.
- A name for the console, for example `console.<your-domain>`, and an HTTPS certificate for it (a reverse proxy such as nginx, Caddy or the cloud load balancer terminates HTTPS).
- The folder `source-code` of the release on the server.

## 2. Make the settings file
1. In `source-code` copy `.env.deploy.example` to `.env.deploy` (it is ignored by version control and by the image build; never commit it).
2. Fill each name. Use long random values for the six secrets (for example `openssl rand -base64 36`). `AUDIT_HMAC_KEY` needs 32 characters or more. **`SECRET_CIPHER_KEY` must be exactly 32 random bytes written as base64 text**: `openssl rand -base64 32`.
3. `CONSOLE_BASE_URL` is the public HTTPS address of the console, with no trailing slash. It is put in mailed links and is the only browser origin the admin API accepts.
4. Leave the mail names empty until Deepmindz IT gives the mail settings (the login is still refused with 535). Without mail no invitation or reset link is sent (see section 5).

## 3. Start
```
cd source-code
docker compose -f docker-compose.deploy.yml --env-file .env.deploy up -d --build
docker compose -f docker-compose.deploy.yml --env-file .env.deploy ps
```
The migrations run once and exit; the admin API starts after them; the console starts after the admin API answers its health check. All four long-running services show `healthy` within about a minute. The first build takes several minutes.

Only two ports are published, both on `127.0.0.1`: the console on 3000 and the admin API on 8000. Point the reverse proxy at **3000** only. The console sends every `/admin/v1/...` call to the admin API inside the Docker network, so the browser needs one address.

## 4. Smoke check (5 minutes)
| Check | Expect |
|---|---|
| `curl http://127.0.0.1:8000/health/live` | `{"status":"live"}` |
| `curl -I http://127.0.0.1:3000/login` | 200, with `Strict-Transport-Security`, `X-Frame-Options: DENY`, `Cache-Control: no-store` |
| `curl http://127.0.0.1:8000/docs` | 404 (documentation pages are closed) |
| Open the console address in a browser | the sign-in page, over HTTPS |

## 5. The first Super Administrator
The account is made once from the command line and printed as a one-time address (nothing is mailed, so this works before mail is set up):
```
docker compose -f docker-compose.deploy.yml --env-file .env.deploy run --rm --no-deps admin-api python scripts/seed_platform_admin.py you@your-company.org
```
Open the printed address once, set the password and register the authenticator app. The address is shown only on this screen; treat it as a secret.

**Until mail works** only this first Super Administrator can sign in. Tenants, Administrators and Viewers are invited and reset by mailed links, so they wait for the mail settings. When mail works, fill the `SMTP_` names in `.env.deploy` and run the start command again (`up -d` restarts only what changed).

## 6. Acceptance after deployment
Follow `RUN-LOCAL.md` steps 1 to 35 against the deployed address (they were written against the local address). Step 35 is the deployment smoke list.

## 7. Everyday operation
| Task | Command |
|---|---|
| Logs | `docker compose -f docker-compose.deploy.yml --env-file .env.deploy logs -f admin-api` |
| Stop (data kept) | `docker compose -f docker-compose.deploy.yml --env-file .env.deploy down` |
| Update to a new release | copy the new `source-code`, run the start command again; the migrations run first |
| Back up the database | `docker compose ... exec postgres pg_dump -U fdapi -Fc fdapi > fdapi-<date>.dump` and keep the file off the server |
| Remove everything including data | `down -v` (asks nothing; destroys the database) |

## 8. Production profile (TLS to PostgreSQL and Redis) - R70
The base file starts in the development profile because PostgreSQL and Redis talk on the private Docker network without TLS. That is acceptable for the first internal test only. For real customer data use the production overlay:
1. Make the certificates once: `bash scripts/deploy/make_tls.sh` (a private authority and one certificate each for `postgres` and `redis` in `./certs`, valid 825 days). With a company authority or a managed database, put your own `ca.pem`, `postgres.pem/.key` and `redis.pem/.key` in `./certs` instead. Keep `ca.key` off the server after use and renew before the end date.
2. Start with both files:
```
docker compose -f docker-compose.deploy.yml -f docker-compose.production.yml --env-file .env.deploy up -d --build
```
3. What the overlay changes: `ENVIRONMENT=production`; the admin API connects to PostgreSQL with `verify-full` (chain and host name checked against `ca.pem`); Redis accepts only TLS connections; the migrations also check the server certificate. In the production profile the admin API **refuses to start** while any setting is open (debug on, documentation on, example secret, wildcard origin, plain database or Redis link, HSTS off); the error names the setting, never the value.
4. **HTTPS is checked by the admin API itself.** A call that does not arrive over HTTPS is refused (403) or redirected. Your reverse proxy must send `X-Forwarded-Proto: https` to the console (port 3000). The compose file fixes the console at 172.28.0.10 on the network 172.28.0.0/24; the admin API trusts that address (and its own health check) to say "https". Change both together if that range is taken.
5. The admin API now keeps its sign-in limits and revoked-key marks in **Redis** when `REDIS_URL` is set (the overlay sets it), so a restart forgets nothing and the device API sees a revoked key. Without a Redis link they stay in memory, which is fine for one test server only.
6. Still to do by you: decide the hosting provider and region (API-08-007); pin the image tags by release (`RELEASE=` in `.env.deploy`) and keep the previous image for rollback; back up the database and the `certs` folder.

## 9. Known limits of this release
- One server, one copy of each service; no automatic failover. Redis has no password (it is reachable only on the private network and only over TLS).
- No mail until the mail settings arrive.
- The device API is separate (`docker-compose.yml`, the recognition service) and has no real models yet.
- The hosting provider, region and certificate owner are not decided.
