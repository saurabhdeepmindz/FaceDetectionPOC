# S37 summary (R19, EPIC-API-03 close and EPIC-API-04 start)

Written for: the project team and the owner.

**Built (9 of 9 tasks):** the repeated-spoof alert, the standalone live-person route `POST /v1/faces/liveness` with its request, the contract test of both live-person routes, the cache-backed challenge store, and the first two gate value classes (limits, faces).

**Results:** back end 2019 passed, 4 xfailed, 0 failed (+30). All gates pass.

**Working values added (HLD Appendix E):** spoof alert at 5 refusals of one key in 60 seconds (settings, alert once per window, key not blocked); gate limits default to the standard daily-check values of HLD 12.3 (height 18 percent and 80 pixels, centre 32 percent, yaw 22, pitch 22, roll 20, dominance 1.8, detector confidence 0.72).
