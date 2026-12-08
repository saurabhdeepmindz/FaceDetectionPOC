# S36 summary (R18, EPIC-API-03: stage adapter, fail-closed, log)

Written for: the project team and the owner.

**Built (7 of 7 tasks):** the rate limit on the challenge route, the weaker-tier and cache-down rule, the stage adapter that makes the liveness library serve enrol, verify and identify, and one log row for every challenge and standalone live-person call.

**Results:** back end 1989 passed, 4 xfailed, 0 failed (+13). All gates pass; PostgreSQL 16 run 8 passed; dependency audit pass.

**Open points (HLD Appendix E):** the tenant's weaker-tier permission is a constructor value until EPIC-PLT-02 gives the per-tenant switch; the pass code LIVE_CHALLENGE_FLOW_VERIFIED is not set by the stage adapter because the port's verdict carries no pass code; the challenge store in production (Redis) and the spoof-attempt alert (US-API03-008 cards BE-01/04) are later cards; rate limit is not yet on enrol, verify and identify (noted as a task for the roadmap).
