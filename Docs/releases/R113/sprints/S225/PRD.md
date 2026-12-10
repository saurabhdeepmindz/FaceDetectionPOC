# PRD R113 / S225 - Extra metrics and the one-server setup script

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (10 December 2026)**.

## 1. Overview
4 tasks (limit 10). Story US-API06-012, US-API08-017, change request CR-FDAPI-0002, gap A12, A13.

## 2. Goals
Three new Prometheus figures help tune the limits: `fdapi_roaming_refusals_total{code}` (presence-gate refusals), the spoof counter now has a `tier` label (single, burst, infrared) and `fdapi_head_turn_challenges_total{event}` (asked, failed). `scripts/deploy/server_setup.sh` prepares a single on-premise server: checks Docker, adds swap as root, writes a private `.env.deploy` with fresh random secrets (never overwriting one), makes the certificates and prints the start commands; it starts nothing, opens no port and installs no tunnel.

## 3. Out of scope
Anything that needs ABC's pictures or a real server; console screens.
