# S40 summary (R20, EPIC-API-04: limits and guidance call)

Written for: the project team and the owner.

**Built (9 of 9 tasks):** the gate settings, the limits policy (standard, group overrides, enrolment minimum), the adapter that reads a tenant's limits, and the guidance call's request, reply, presenter and service.

**Results:** back end 2088 passed, 4 xfailed, 0 failed (+33). All gates pass; PostgreSQL 16 run 8 passed; dependency audit pass.

**Decisions to know (HLD Appendix E):** the daily-check standard limits are centre 32 percent, yaw 22, pitch 22, roll 20 (an earlier note mixed in the enrolment values; corrected). The guidance request refuses a tenant or group name in the body (the LLD said "drop"; refusing is the project standard). The route itself (`POST /v1/faces/inspect-frame`) and the production limits source (EPIC-TEN-06) are the next cards.
