# Start and stop scripts (admin application)

Run from this folder. Needs Docker. Linux/macOS: `.sh`; Windows PowerShell: `.ps1`.

| Step | Linux / macOS | Windows |
|---|---|---|
| 1. Make secrets (once) | `./init-env.sh [https://console.example.org]` | `.\init-env.ps1 [-ConsoleAddress https://console.example.org]` |
| 2. Start | `./start.sh` | `.\start.ps1` |
| 3. First Super Administrator (once) | `./first-admin.sh you@company.org` | `.\first-admin.ps1 you@company.org` |
| Check | `./status.sh` | `.\status.ps1` |
| Stop (data kept) | `./stop.sh` | `.\stop.ps1` |
| Stop and delete all data | `./stop.sh --wipe` | `.\stop.ps1 -Wipe` |

- The secrets file is `~/.fdapi/.env.deploy` (Windows: `%USERPROFILE%\.fdapi\.env.deploy`), outside the repository; set `FDAPI_ENV_FILE` to use another place. Mail settings stay empty until IT supplies them.
- The first-admin command prints one set-up address; open it once to choose a password.
- TLS profile: set `FDAPI_PRODUCTION=1` (see `Docs/runbook/DEPLOY-ADMIN.md`, section 8).
- Console on `127.0.0.1:3000`, admin API on `127.0.0.1:8000`; put an HTTPS reverse proxy in front for other people.
