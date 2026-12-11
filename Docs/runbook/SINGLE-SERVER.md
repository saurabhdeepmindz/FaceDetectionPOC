# Setting up one server (R113)

Version 0.1 - 10 December 2026. For an on-premise or single-VM delivery. Only needed when ABC chooses on-premise delivery; for the cloud (India) the provider's own tools are used and the same settings apply.

## What the script does
`source-code/scripts/deploy/server_setup.sh` (try it first with `--dry-run`, which changes nothing):
1. Checks that Docker 24 or newer with the Compose plugin is installed (it does **not** install Docker for you).
2. Reports memory and swap; as root it adds 2 GB of swap when there is none.
3. Writes `.env.deploy` (mode 600) from `.env.deploy.example` with the console address you give and fresh random values for the six secrets. An existing `.env.deploy` is never touched.
4. Makes the private certificates (`make_tls.sh`).
5. Prints the commands to start the stack. It starts nothing, opens no firewall port, installs no tunnel and sends nothing anywhere.

## Run it
```
cd source-code
CONSOLE_BASE_URL=https://console.example.org bash scripts/deploy/server_setup.sh --dry-run
CONSOLE_BASE_URL=https://console.example.org bash scripts/deploy/server_setup.sh
```
Then follow `DEPLOY-ADMIN.md` (start, smoke check, the first Super Administrator, the reverse proxy with HTTPS) and `BACKUP-RESTORE.md` (a daily backup and a monthly restore test).

## Rules kept
- Secrets are made on the server and never printed or committed; keep a copy of `.env.deploy` in your secret store (the audit key and the cipher key cannot be recovered).
- Only `127.0.0.1` ports are published; put a reverse proxy with HTTPS in front of the console.
- No third-party tunnel is set up by the script (data must stay on the India-hosted server; a tunnel service is a separate decision).
- Models are mounted and hash-checked (not baked into the image) so a changed model file stops the service; for a machine with no internet, copy the `models` folder over by hand (`models/README.md`).

## Not done
Run on a real server (none yet): the script was tried as a dry run and its refusals tested.

## Options added in R115
| Flag | What it does | Needs |
|---|---|---|
| `--install-docker` | Installs `docker.io` and `docker-compose-v2` from the distribution and starts Docker | Debian or Ubuntu, root |
| `--swap-gb N` | Size (1 to 64) of the swap file made when the machine has no swap; default 2 | root |
| `--tunnel` | Registers a Cloudflare tunnel with `cloudflared service install` | `cloudflared` installed; `TUNNEL_TOKEN_FILE` names a file with the token; the token is never printed |

Without a flag the script does none of these. Add `--dry-run` to see every step first. Using the tunnel sends the console's traffic through Cloudflare: write that in the privacy statement first.
