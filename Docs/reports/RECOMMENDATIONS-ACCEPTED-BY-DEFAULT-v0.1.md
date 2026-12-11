# Recommendations accepted by default (v0.1, 10 December 2026)

The owner said "I will go with your recommendations" and went away while the P2 and P3 items of the gap analysis were built. Every choice below was made on that basis. **Each one can be reversed**; the cost of reversing is in the last column of the second table. The first block was decided by the owner in so many words.

## 1. The list
| ID | Topic | Recommendation | How accepted | Built in |
|---|---|---|---|---|
| R-1 | Head-turn challenge | Treat it as a change request and record it as accepted (contract: new reply code `HEAD_TURN_CHALLENGE_REQUIRED`, new route `challenge-complete`, `details` in the error body). | Owner, 10 Dec (explicit) | R106, R107 |
| R-2 | Duplicate-face refusal | On by default for every tenant, platform-wide, threshold 0.52. A per-tenant switch later, not now. | Owner, 10 Dec (explicit) | R105 |
| R-3 | Kiosk screen (A8) | Out of Phase 1: the capture agent and the customer's own terminal cover live capture; revisit only if ABC has no terminal software of its own. | Accepted by default | Not built (A8 deferred) |
| R-4 | ABC test pictures (A5) | Use the owner's own pictures locally for a first check; keep them outside the project, never copy or publish them, record only counts and averages. Real tuning still waits for ABC's pictures. | Owner, 10 Dec (explicit) | Local check; A5 pending |
| R-5 | Platform-level face directory (A14) | No: a cross-tenant list of faces for the platform administrator is not allowed under our privacy rules (templates stay inside the tenant; the platform sees counts only). | Accepted by default | Decision only |
| R-6 | Ambiguous-match flag on identify | Flag only: `matched` is not changed by the flag (a look-alike is warned about, never silently refused) | Accepted by default (owner away) | R108 |
| R-7 | Richer burst signals: border movement and screen pattern | Build the ring and pattern signals; do not build nose parallax or the flash colour response now (no hardware to test on); leave the flash colours as they are | Accepted by default (owner away) | R109 |
| R-8 | Richer burst signals: border movement and screen pattern | New rules only refuse a burst whose score is under 0.85 (not clearly real), and reuse old reason codes, so no reply contract changes | Accepted by default (owner away) | R109 |
| R-9 | Genuine and attack benchmark: the trial runner | Do not build a second benchmark screen: the Accuracy page and its CSV export already show the figures; the missing part was the program that makes the scores | Accepted by default (owner away) | R110 |
| R-10 | Database backup and restore test | Backups stay on the India-hosted server or volume, 14 days by default, encrypted when they leave the disk; no cloud copy outside India | Accepted by default (owner away) | R111 |
| R-11 | Identify every face of one photo | Off by default and switched on by the platform owner, platform-wide; a per-tenant capability only when a customer asks for group photos | Accepted by default (owner away) | R112 |
| R-12 | Identify every face of one photo | Never ask a face in a group photo for a head turn; a refused face is simply refused | Accepted by default (owner away) | R112 |
| R-13 | Identify every face of one photo | At most 8 faces per photo, each counted as one check | Accepted by default (owner away) | R112 |
| R-14 | Extra metrics and the one-server setup script | No third-party tunnel in the setup script: data stays on the India-hosted server; a tunnel is a separate decision | Accepted by default (owner away) | R113 |
| R-15 | Extra metrics and the one-server setup script | The setup script never installs software or opens a port and never overwrites an existing settings file | Accepted by default (owner away) | R113 |
| R-16 | Nose parallax and a real flash-colour check | Flash colours are a real check now (the owner asked for the partly built items to be completed): it runs only when the terminal asked for flash colours with the challenge, so a terminal that does not flash is never judged by it. | Owner asked to complete the partly built items (11 Dec) | R114 |
| R-17 | Nose parallax and a real flash-colour check | The new rules refuse only a score under 0.85 and reuse the reason codes PLANAR_MOTION_SPOOF_DETECTED and SCREEN_GLARE_SPOOF_SUSPECTED (no contract change); both have off switches (`FDAPI_LIVENESS_PARALLAX_ENABLED`, `FDAPI_LIVENESS_FLASH_CHECK_ENABLED`). | Owner asked to complete the partly built items (11 Dec) | R114 |
| R-18 | Setup script: Docker install, swap size and tunnel on request | The tunnel is built because the owner asked for the partly built item to be completed. It is opt-in, uses the customer's own Cloudflare token file, and the script never installs cloudflared itself. This replaces R-14 (no third-party tunnel) only for customers who ask. | Owner asked to complete the partly built items (11 Dec) | R115 |
| R-19 | Setup script: Docker install, swap size and tunnel on request | Docker is installed only from the distribution's own packages (docker.io and docker-compose-v2), never from a downloaded script. | Owner asked to complete the partly built items (11 Dec) | R115 |

**Update 11 Dec 2026:** the owner asked for the partly built items to be completed, so R-7 (no nose parallax or flash check), R-9 (no screen) and R-14/R-15 (no tunnel or Docker install) are changed: see R-16 to R-19. For A9 no screen was added because the Accuracy page already has the curves and CSV export.

## 2. Things to check when you are back
| What | Why it matters | Cost to change |
|---|---|---|
| R-6 The ambiguous flag does not change `matched` | A terminal that must refuse look-alikes has to act on the flag itself | Small: one setting and one rule in identify |
| R-7, R-8 New burst rules refuse only a score under 0.85, with defaults not tuned on real attacks | A false refusal of a real person is possible until A5 | Small: `FDAPI_LIVENESS_SURROUND_RULES_ENABLED=false` switches both off |
| R-11 Group-photo identify is off and platform-wide | A per-tenant switch needs a migration, the capability list and the limits screen | Medium |
| R-10 Backups stay in India, 14 days, optionally encrypted | Erased people stay in backups until they expire: write the retention in the privacy statement | Small |
| R-3 No kiosk screen | If ABC has no terminal software, a capture page is needed | Large (5 to 8 days) |

## 2b. Added in R117 to R120
| What | Why it matters | Cost to change |
|---|---|---|
| R-20 A flash challenge id starts with `fl-`; the agent's flash step is opt-in (`--flash`) | The request schema only allows letters, digits, `_` and `-` | Small |
| R-21 A read key may export an accuracy panel as CSV (audited) | Same rights as a console Viewer | Small |
| R-22 Monthly allowance enforcement is **on by default** (owner decision TBD-PLT02-03) | A tenant over 100 per cent is stopped; set ENFORCE_MONTHLY_ALLOWANCE=false to go back | Small |
| R-23 A report file stays in the database 7 days, then is emptied | Counts only, no people; no object storage needed | Small |
| R-24 Schedules run 02:00 India time and make one job when late, never a burst | Predictable load | Small |

## 2c. Added in R121 to R125
| What | Why it matters | Cost to change |
|---|---|---|
| R-25 A device signing secret is worked out from the audit key and the device key id, not stored; the signature covers time, method, path and body hash; the window is 5 minutes | Nothing new to protect in the database; a copied or changed call is refused | Small |
| R-26 A group's gate limits sit inside fixed platform ranges and only the tenant Administrator may change them; the live capture check still reads the tenant's values | A limit can never switch the gate off; the group is not yet known to the capture stage | Medium |
| R-28 Photos per check is one platform setting (default one, 1 to 5); at one a single photo is judged by the weaker single-photo live-person check and the result says so | ABC's terminal sends one photo; a stronger check needs more photos | Small |
| R-29 A group's limits are used by the live photo gate on top of the tenant's values; the guide-only limits (dominance, detection confidence) and the stand-alone live-person call are not changed | A group's limit can loosen as well as tighten what the tenant chose, within the platform range | Small |
| R-27 The client certificate credential is not built (the reverse proxy checks it, and ABC's network is unknown) | Avoids a design that may not fit the terminal | Medium |

## 3. Not built, on purpose
- **A8 Kiosk screen:** deferred (R-3).
- **A14 Platform face directory:** refused (R-5).
- **A5 tuning on ABC's pictures:** blocked; first look in `LOCAL-PICTURE-CHECK-2026-12-10.md`.
