# CR-FDAPI-0001 - Strengthened live-person and enrolment checks (v0.1)

Raised 10 December 2026 by the project team after a comparison with another face-check design (`Docs/reports/GAP-ANALYSIS-vs-colleague-biometric-api.html`). Status: **Built (R103 to R106); owner accepted the contract change and kept the duplicate guard on (10 December 2026).**

## 1. What is asked
| Action | Story | Release | Change |
|---|---|---|---|
| A1 | US-API04-008 | R103 | Head angles by a 3D fit (`solvePnP`) |
| A2 | US-API03-018 | R106 | Adaptive head-turn challenge and the route `POST /v1/faces/challenge-complete` |
| A3 | US-API03-017 | R104 | Low-light relief |
| A4 | US-API01-016 | R105 | Duplicate-face guard at enrolment |
| A5 | (none) | **Pending** | Threshold tuning on ABC's own pictures: no pictures exist yet |

## 2. Impact
- **FRD:** FR-011.5, FR-017.7, FR-017.8, FR-021.6 added as Suggested (blue); FRD master v0.9 (`Docs/FRD/FRD-ADDENDUM-v0.9.md`).
- **HLD:** v0.11 (12.6, E.4, INT-01).
- **LLD:** v0.2 change lists for EPIC-API-01, EPIC-API-03 and EPIC-API-04.
- **Stories, test cases, RTM:** four stories (`STORIES-ADDENDUM-R103-R106-v0.1.md`), rows in `RTM-MASTER-v0.1.csv`.
- **Contract:** one new reply code `HEAD_TURN_CHALLENGE_REQUIRED`, one new route, new `details` field in the standard error body, new pass code `LIVE_3D_HEAD_TURN_VERIFIED`; OpenAPI files, reason codes and the integration guide regenerated. An old terminal that ignores `HEAD_TURN_CHALLENGE_REQUIRED` sees a refusal (as before), so the change does not break it.
- **Data:** no table change. One new vector query (`nearest_other`). Redis holds the challenge record for 35 seconds (no photo, no face record).
- **Privacy:** no photo or face record is stored by the challenge; the duplicate reply does not name the other person.
- **Cost and speed:** one extra search at enrolment; the challenge adds one call only for borderline bursts.

## 3. Owner decisions (10 December 2026)
1. **Accepted:** the contract change (new reply code `HEAD_TURN_CHALLENGE_REQUIRED`, new route, the terminal gets a "turn your head" step). The step is built in the capture agent (R107, US-API03-019).
2. **Decided:** the duplicate guard stays **on** by default, platform-wide, threshold 0.52 (a per-tenant switch was not asked for).
3. Kiosk screen scope (P2 of the gap analysis) is not in this change.

## 4. Pending
A5: calibrate every value above on ABC's pictures (blocked by the pictures). A flat photo turned in front of the camera could fake a yaw change; the planar-motion rule and the passive models are the defence and need that calibration.
