# FRD addendum v0.9 - four suggested requirements

Written 10 December 2026, change request CR-FDAPI-0001. The master file `FDAPI_FRD.master.json` is at v0.9 with these requirements marked Suggested (blue, session 09). The v8 HTML and Word files were **not** re-rendered (the full rebuild needs the FRD toolchain); read this addendum with them.

| ID | Section | Requirement |
|---|---|---|
| FR-011.5 | Face Enrollment with Quality Check | Before storing a new face, refuse it (`DUPLICATE_FACE_DETECTED`) if it already belongs to a different active employee of the same tenant in any group; never name the other person; a new photo of the same employee is not a duplicate. |
| FR-017.7 | Multi-Photo Live-Person Check | In poor light, brighten the face crop before judging it; do not refuse a real person only because the picture is dark; a dark picture never raises a pass. |
| FR-017.8 | Multi-Photo Live-Person Check | When a burst is not clear enough but plainly a face, ask for a head turn (`HEAD_TURN_CHALLENGE_REQUIRED`, one-time token, direction, time limit); the new burst goes to `POST /v1/faces/challenge-complete` and is judged alone; no photo or face record is kept; the token works once and only for its tenant. |
| FR-021.6 | Presence Gate (Anti-Roaming) | Measure the head angle as a true 3D pose, so a tilted or turned head is judged on all three angles. |
