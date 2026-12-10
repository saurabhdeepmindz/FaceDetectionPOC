# Stories addendum R108 to R113 (v0.1, 10 December 2026)

Change request CR-FDAPI-0002. Story ids follow the existing epics. A8 (kiosk screen) is deferred and A14 (platform face directory) is refused: no stories written.

## US-API02-018 - Ambiguous-match flag on identify  (R108, EPIC-API-02)
A match whose second-best face is almost as close is now flagged `ambiguous_match: true`, so the terminal can ask for a second look. The flag names nobody; the runner-up is shown only to an administrator-scope key, as before.

Test cases: TC-API02-018-J01 to J06, TC-API02-018-P01, P02, TC-API02-018-S01

Known limits:
- The 0.04 margin is a default until tuned on real pictures
- The flag does not change `matched`: what the terminal does with it (for example a second check) is the terminal's choice

## US-API03-020 - Richer burst signals: border movement and screen pattern  (R109, EPIC-API-03)
Two new signals join the burst check. The ring ratio compares the movement inside the face area with the band just outside it: a held photo or phone moves with its border, a real head moves against a still background. The pattern strength measures a repeating pattern in the face area (the pixel grid of a screen photographed again). New rules 6 and 7 use them, only on a burst whose score is not clearly real, and reuse the existing reason codes.

Test cases: TC-API03-020-J01 to J07, TC-API03-020-P01 to P07, TC-API03-020-S01, S02

Known limits:
- Nose parallax and the chromatic flash response of the colleague's design were not built: they need landmarks per photo or a lit screen that the capture agent does not have (see the recommendations)
- The limits (ring ratio 0.9, rigidity 0.80, pattern 30) are defaults from synthetic cases and four real still pictures; nothing was run on real spoof attacks (no attack material): calibrate on ABC pictures (A5)
- Flash colours stay as they are (issued, not a decision input)

## US-TEN10-015 - Genuine and attack benchmark: the trial runner  (R110, EPIC-TEN-10)
`scripts/benchmark_pictures.py` runs the real models over a folder of test pictures and writes the two-column scores file that the evaluation command already stores, so the Accuracy page and its CSV export can show FAR, FRR, APCER and BPCER for ABC's pictures the day they arrive. Tried on four real pictures of the owner (two passed the gate).

Test cases: TC-TEN10-015-P01 to P05, TC-TEN10-015-S01 to S03

Known limits:
- One person only is available, so no impostor pairs and no attack pictures were scored: FAR, FRR, APCER and BPCER cannot yet be stated
- A screen photographed again and printed photos of a face must be collected to score attacks

## US-API08-016 - Database backup and restore test  (R111, EPIC-API-08)
`scripts/deploy/backup_db.sh` makes a checked, optionally encrypted dump with a row-count manifest and removes copies older than the set days; `restore_test.sh` restores it into a throwaway PostgreSQL 16 and compares the counts. The runbook `BACKUP-RESTORE.md` has the rules (India-hosted, outside the project, encryption, deletion when retention ends) and the real restore steps.

Test cases: TC-API08-016-P01 to P05, TC-API08-016-S01 to S04

Known limits:
- Not run on a production server (none yet); a backup older than the last enrolments loses those enrolments
- Erased people stay in older backups until they expire: the retention must be written in the signed privacy statement

## US-API02-019 - Identify every face of one photo  (R112, EPIC-API-02)
`POST /v1/faces/identify-multi` takes one photo and a group, cuts out every usable face and puts each through the normal single identify check (live person, gate, search), so a doorway or group photo gives one answer per face. A refused face is an entry with its reason code, not an error. It is off unless the platform owner switches it on (a group photo is a different use of the service), never asks a face for a head turn, shows no candidate list and counts and logs every checked face as one check.

Test cases: TC-API02-019-J01 to J06, TC-API02-019-P01 to P09, TC-API02-019-S01 to S03

Known limits:
- Switched on by the platform owner for the whole platform, not per tenant: a per-tenant capability needs a change to the capability list, the tenant limits screen and a migration (see the recommendations)
- Faces in a group photo must be large enough to read: a small or blurred face is refused by the gate or the live-person check, so a wide photo of a crowd will check only its clear faces
- Each face is judged on one photo (the single-photo tier), which is weaker than a burst; the reply says so (`liveness.tier`)
- Not tried on a real group photo (only two real photos placed side by side)

## US-API06-012, US-API08-017 - Extra metrics and the one-server setup script  (R113, EPIC-API-06, EPIC-API-08)
Three new Prometheus figures help tune the limits: `fdapi_roaming_refusals_total{code}` (presence-gate refusals), the spoof counter now has a `tier` label (single, burst, infrared) and `fdapi_head_turn_challenges_total{event}` (asked, failed). `scripts/deploy/server_setup.sh` prepares a single on-premise server: checks Docker, adds swap as root, writes a private `.env.deploy` with fresh random secrets (never overwriting one), makes the certificates and prints the start commands; it starts nothing, opens no port and installs no tunnel.

Test cases: TC-API06-012-J01 to J03, TC-API06-012-S01, TC-API08-017-P01 to P04, TC-API08-017-S01, S02

Known limits:
- The tier label of a spoof refusal is derived from its reason code (the call record does not carry the tier)
- The setup script was not run on a real server (none yet) and does not install Docker or a reverse proxy
