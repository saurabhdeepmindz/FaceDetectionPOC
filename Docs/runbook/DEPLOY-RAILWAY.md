# Deploy the admin application on Railway

Version 0.1 - 9 December 2026. For: the person who runs the Railway project. Done once on 9 December 2026 for the project `fdapi-admin`.

## What runs there
| Railway service | What it is | How it is built |
|---|---|---|
| `postgres` | PostgreSQL 16 with pgvector and the three application roles, volume `postgres-volume` | `source-code/deploy/railway/postgres/Dockerfile` |
| `Redis` | Railway's Redis | the Railway database template |
| `admin-api` | The admin API. On every start it runs the migrations, then starts the server | `source-code/backend/Dockerfile.railway` (variable `RAILWAY_DOCKERFILE_PATH`) |
| `console` | The console; the only public address. It passes `/admin/v1/*` to the admin API over Railway's private network | `source-code/frontend/Dockerfile`, build variable `ADMIN_API_ORIGIN=http://admin-api.railway.internal:8000` |

The console address is the one Railway gave the `console` service (`https://console-production-57a0ab39.up.railway.app`); it is also `CONSOLE_BASE_URL` and `CORS_ALLOWED_ORIGINS` on `admin-api`. The admin API has no public address.

## Deploy or update (from `source-code`, with the Railway CLI linked to the project)
```
railway up backend  --path-as-root --service admin-api --detach
railway up frontend --path-as-root --service console   --detach
railway up deploy/railway/postgres --path-as-root --service postgres --detach   # only when the role script changes
```
Then watch `railway deployment list --service <name>` until SUCCESS. On Git Bash set `MSYS_NO_PATHCONV=1` before commands with a leading `/`.

## Secrets and settings
All are Railway service variables, never in the repository. The random secrets were generated on this PC and kept in `~/.fdapi/railway.secrets` (outside the repository). The mail settings (SMTP) are copied from `source-code/.env`. Change a value with `railway variable set NAME=value --service admin-api`.

Optional (R133): `FDAPI_POLICY_LIVENESS_FLOOR_PCT` (default 45, allowed 30 to 58) is the lowest live-person pass mark a tenant may hold; set it to the same value on `admin-api` and the recognition service and restart them. See `TENANT-PHOTO-LIMITS.md`.

## First Super Administrator
Set the variable `FIRST_ADMIN_EMAIL` on `admin-api`; on the next start the seed prints one set-up link in the service log (`railway logs --service admin-api`), once. Open it, choose a password, register the authenticator app. Then **delete the variable**.

## Profile and limits
- `admin-api` runs in the **development profile** (`ENVIRONMENT=development`), as on the local deployment: the private-network link to PostgreSQL and Redis has no TLS, and the production profile refuses that. The public side is HTTPS (Railway's edge) and only the console is public.
- Hardening for production (TLS to PostgreSQL and Redis, `ENVIRONMENT=production`, trusted proxy list) is the next step; see `DEPLOY-ADMIN.md` section 8.
- The recognition (device) API is not deployed: it waits for the real models.
- It costs money on the owner's Railway account (four services and a volume).
