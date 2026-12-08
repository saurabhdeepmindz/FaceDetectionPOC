# S28 summary (R14, EPIC-API-01: capture stage and release gate)

Written for: the project team and the owner.

**Built (10 of 10 tasks):** `PresenceGatePort` (+ `GateProfile`, `GateVerdict`), `GateProfilePolicy`, `LivePersonPort`, `CaptureStageService`, `PolicyReaderPort`, `EnrolRequirementPolicy`, `FaceEmbedderPort`, `PhotoRejectedException`, and the `libs.pipeline` door.

**Also done on your go-ahead:** `template_version` added to a small allow-list in `SensitiveFieldPolicy`; the presenter workaround from S27 was removed.

**Results:** back end 1833 passed, 3 xfailed, 0 failed. Gates: static rules, secrets, structure, bandit and dependency audit pass (the S27 audit failure was a network error; re-run passes). PostgreSQL 16 gate passes (alembic up/down/up, 8 database tests). Vitest and Playwright were not re-run: the front end has not changed since S26 (their last results are copied, with the 3 known Playwright failures).

**Working values to confirm (not in the LLD text):** centre offset 25 %, head angles yaw 25 / pitch 20 / roll 20 degrees in `GateProfilePolicy`; EPIC-API-04 settings will replace them.

**R14 decision: Go.** What is still not built for EPIC-API-01: the real decoder and embedder, the fake gate and live person, the pipeline service, enrolment storage, the route and idempotency (EPIC-API-01 continues in R15).
