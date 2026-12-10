# Start and stop the admin application

Version 0.1 - 9 December 2026. For: the person who runs the server (no programming needed).
The scripts are in `source-code/start-stop-scripts/` (Linux or macOS: `.sh`; Windows PowerShell: `.ps1`). They need Docker. The full deployment guide is `DEPLOY-ADMIN.md`.

## Run it the first time
| Step | Linux / macOS | Windows PowerShell |
|---|---|---|
| 1. Make the secrets file (once) | `./init-env.sh https://console.your-company.org` | `.\init-env.ps1 -ConsoleAddress https://console.your-company.org` |
| 2. Start | `./start.sh` | `.\start.ps1` |
| 3. Make the first Super Administrator (once) | `./first-admin.sh you@your-company.org` | `.\first-admin.ps1 you@your-company.org` |

Step 1 writes the secrets file `~/.fdapi/.env.deploy` (Windows: `%USERPROFILE%\.fdapi\.env.deploy`), outside the repository, with new random secrets; set `FDAPI_ENV_FILE` to keep it elsewhere. It never replaces an existing file and is never committed. Without an address the console address is `http://localhost:3000`. If port 3000 or 8000 is taken by another program, set `FDAPI_CONSOLE_PORT` and `FDAPI_API_PORT` in that file (and use the same port in the console address).
Step 3 prints one set-up address. Open it once, choose a password and sign in. Until mail works (settings from IT) this first account is the only one that can sign in.

## Every day
| What | Linux / macOS | Windows PowerShell |
|---|---|---|
| Start | `./start.sh` | `.\start.ps1` |
| Stop (data is kept) | `./stop.sh` | `.\stop.ps1` |
| See the state | `./status.sh` | `.\status.ps1` |
| Stop and delete all data (asks you to type YES) | `./stop.sh --wipe` | `.\stop.ps1 -Wipe` |

After a new release: pull the new code, then run `start` again; it rebuilds the images and runs the database migrations first.
The TLS profile of `DEPLOY-ADMIN.md` section 8: set `FDAPI_PRODUCTION=1` before `start` (Linux: `FDAPI_PRODUCTION=1 ./start.sh`; PowerShell: `$env:FDAPI_PRODUCTION='1'; .\start.ps1`).

## What is published
The console on `127.0.0.1:3000` and the admin API on `127.0.0.1:8000`, on the server itself only. Put an HTTPS reverse proxy in front for other people; it must send `X-Forwarded-Proto: https` to the console.

## Back up
The data lives in two Docker volumes (`fdapi-admin_pgdata`, `fdapi-admin_redisdata`). Back up the database before an upgrade: `docker compose -f docker-compose.deploy.yml --env-file .env.deploy exec postgres pg_dump -U fdapi fdapi > backup.sql`.
