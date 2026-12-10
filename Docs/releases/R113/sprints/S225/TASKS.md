# Tasks R113 / S225

Version 0.1 - cut 10 December 2026. Status: **Done (10 December 2026)**. Cut by the owner's instruction to build the P2 and P3 gaps while away, on the recommendations accepted by default.

- [x] Task 1: Tests first: gate refusals counted by code, spoof tier label, head-turn events, other codes add nothing; script refusals, dry run changes nothing, existing settings never replaced, no install or tunnel commands in the script (P1)  [US-API06-012, US-API08-017]
  - Completed: 10 December 2026 - built

- [x] Task 2: `MetricsService`: `fdapi_roaming_refusals`, `tier` label on `fdapi_spoof_refusals`, `fdapi_head_turn_challenges`; `Docs/runbook/METRICS.md` updated (P1)  [US-API06-012, US-API08-017]
  - Completed: 10 December 2026 - built

- [x] Task 3: `scripts/deploy/server_setup.sh` with `--dry-run`; run for real in a scratch folder: the secrets file was written with a 32-byte cipher key, a 64-character audit key and no empty secret (P1)  [US-API06-012, US-API08-017]
  - Completed: 10 December 2026 - built

- [x] Task 4: Runbook `Docs/runbook/SINGLE-SERVER.md` (P1)  [US-API06-012, US-API08-017]
  - Completed: 10 December 2026 - built
