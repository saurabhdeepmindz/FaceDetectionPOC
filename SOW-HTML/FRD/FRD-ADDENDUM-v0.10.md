# FRD addendum v0.10 (10 December 2026)

Adds the requirements of change request CR-FDAPI-0002. They are Suggested (blue) until ABC confirms. Nothing earlier is changed or removed.

| FR | Requirement | Type | Epic | Story | Release |
|---|---|---|---|---|---|
| FR-015.5 | When the best match has a runner-up almost as close (within a margin, default 0.04 similarity), identify shall flag the reply ambiguous (ambiguous_match) without naming the other person to a device key; the match itself is not changed. | Blue | EPIC-API-02 | US-API02-018 | R108 |
| FR-017.9 | The burst check shall also refuse a burst whose face area moves together with the band around it (a held photo or phone) and a burst that shows a strong repeating pattern in every photo (a screen photographed again), when the score is not clearly real. | Blue | EPIC-API-03 | US-API03-020 | R109 |
| FR-043.8 | The platform shall offer a trial runner that scores a folder of genuine and attack pictures with the real models and writes only the labelled scores (kind and score) that the evaluation command stores; no picture, name or template leaves the run. | Blue | EPIC-TEN-10 | US-TEN10-015 | R110 |
| FR-040.4 | The operator shall have a database backup that is checked before it is kept, optionally encrypted, kept for a set number of days on the hosting server (in India), and a restore test that proves it can be restored. | Blue | EPIC-API-08 | US-API08-016 | R111 |
| FR-015.6 | When the platform owner has switched it on, the system shall identify every face of one photo (at most 8, biggest first), with the live-person check and the group search for each face, counted and logged per face; a refused face is an entry of the reply, never a head-turn request. | Blue | EPIC-API-02 | US-API02-019 | R112 |
| FR-025.4 | The service shall count presence-gate refusals by reason, spoof refusals by live-person tier, and head-turn challenges asked and failed. | Blue | EPIC-API-06, EPIC-API-08 | US-API06-012, US-API08-017 | R113 |
| FR-040.5 | The operator shall have a one-server setup script that makes private secrets and certificates and prints the start commands, without installing software, opening a port or starting a tunnel. | Blue | EPIC-API-06, EPIC-API-08 | US-API06-012, US-API08-017 | R113 |
| FR-017.10 | The burst check shall also measure the nose against the eyes and mouth between photos (a flat picture leaves no nose movement of its own) and, when the challenge asked for flash colours, whether the face takes on each colour shown; a burst that fails either, with a score that is not clearly real, shall be refused with the existing reason codes. | Blue | EPIC-API-03 | US-API03-021 | R114 |
| FR-040.6 | The one-server setup script shall, only when asked for with a flag, install Docker from the distribution's packages, make a swap file of a chosen size and register a Cloudflare tunnel from a token file; without a flag it shall do none of these. | Blue | EPIC-API-08 | US-API08-017 | R115 |

Not built: A8 kiosk screen (deferred), A14 platform face directory (refused). A7 and A13 were completed in R114 and R115; A9 needed no new code. See `Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md`.
