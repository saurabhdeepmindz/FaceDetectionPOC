# S32 summary (R16, EPIC-API-02: identify; release gate)

Written for: the project team and the owner.

**Built (8 of 8 tasks):** `IdentifyService`, `POST /v1/faces/identify`, `IdentifyRequest` (pulled forward), `IdentifyResponse`, `CheckPipelineService.identify` (the verify and identify flows now share one code path), the identify slot of `PipelineDependency`, and `LivenessOnlyPipelineService` (wiring of the capture stage for the standalone live-person call).

**Results:** back end 1917 passed, 4 xfailed, 0 failed (+14). All gates pass; PostgreSQL 16 gate passes; dependency audit passes.

**R16 decision: Go.** With R16, `POST /v1/faces/verify` and `/identify` work end to end **with stand-ins** (in-memory stores and fake gate / live person / embedder in tests). They are not usable against a real database yet: the biometrics migration, the employee and template tables and the real classes come in later releases (the vector queries assume table names from the enrolment LLD).
