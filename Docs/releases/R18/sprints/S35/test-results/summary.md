# S35 summary (R18, EPIC-API-03: infrared and challenge)

Written for: the project team and the owner.

**Built (8 of 8 tasks):** the infrared check, the challenge exception, store port, service, reply and the route `POST /v1/sessions/challenge`.

**Results:** back end 1976 passed, 4 xfailed, 0 failed (+22). All gates pass.

**Not yet:** the Redis store is a later card; the rate limit and log rows of the challenge route are in S36; until then the route needs a store on app.state.
