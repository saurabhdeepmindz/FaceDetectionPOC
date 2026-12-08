# S34 summary (R17, EPIC-API-03: live-person decision)

Written for: the project team and the owner.

**Built (10 of 10 tasks):** refusal texts for every Annex D.5 code, the spoof refusal (422), the five burst rules in order, the burst and single-photo services, the infrared stats port and the infrared switch.

**Results:** back end 1954 passed, 4 xfailed, 0 failed (+24). All gates pass; PostgreSQL 16 run 8 passed; dependency audit pass.

**Behaviour to know (HLD Appendix E):** a refusal text never carries a number, model or rule; with the infrared switch off an infrared image is ignored and flagged; with it on and no infrared hook the call fails closed (503).
