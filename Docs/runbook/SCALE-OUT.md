# Scale-out: more than one server for each API

Version 0.1 - written 11 December 2026 (release R123). Audience: whoever runs the servers. Nothing here changes the code; it says what is safe to repeat and what to watch.

## What is shared (safe to run several copies)
| Part | Where it lives | Note |
|---|---|---|
| Employees, templates, keys, devices, check log, report jobs, group limits | PostgreSQL | every statement carries the tenant; row-level security is the second lock |
| Request limits, the failed-key counter, the key cache, challenges, head-turn tokens | Redis | one Redis for all copies |
| Report jobs | PostgreSQL | several admin API copies may run the worker: a job is claimed by one atomic update, so two copies never build the same report |
| Models | each copy loads its own from `./models` | start-up time and memory grow with the copies (about 2 GB for the real models) |

## What is kept in each server's own memory
| Part | How long | Effect with several copies |
|---|---|---|
| Saved policy and group gate limits | 30 seconds | a change reaches every copy within 30 seconds |
| Device limit per minute | 60 seconds | same, within a minute |
| **Signed calls already used (R121)** | 10 minutes | a signed call copied by an attacker is refused only by the copy that saw it first. The copied call still needs a valid, unused challenge, and a challenge works once (it lives in Redis), so a copied check does not pass twice. If you want the signature itself to be single-use across copies, move this memory to Redis (small change, not made yet). |

## Steps to add a second device API copy
1. Same image, same `.env.deploy`, same `DATABASE_URL`, `REDIS_URL`, `AUDIT_HMAC_KEY` (the signing secrets are derived from it: a different key means every paired device must pair again).
2. Put a load balancer in front that spreads requests and removes a copy when `/health/ready` is not 200.
3. Keep the balancer's idle time above the 20-second timeout the capture agent uses.
4. Run `scripts/load_run.py` against the balancer address (see `ACCEPTANCE-RUN.md`) before and after.

## Not decided here
The hosting provider and region (API-08-007), the number of copies for ABC's volume and the servers for 8-core and T4 throughput are for the owner and ABC.
