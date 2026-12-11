# PRD R115 / S229 - Setup script: Docker install, swap size and tunnel on request

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (11 December 2026)**.

## 1. Overview
3 tasks (limit 10). Story US-API08-017, change request CR-FDAPI-0002, gap A13 (completion).

## 2. Goals
The setup script from R113 only checked for Docker, made a 2 GB swap file and never touched a tunnel. It now has three opt-in flags: --install-docker (Debian or Ubuntu, root, distribution packages), --swap-gb N (1 to 64) and --tunnel (a Cloudflare tunnel; needs cloudflared installed and a token file; the token is never printed). Without a flag it does exactly what it did before. Every flag shows its step in a dry run and changes nothing there.

## 3. Out of scope
Tuning on ABC pictures; console screens.
